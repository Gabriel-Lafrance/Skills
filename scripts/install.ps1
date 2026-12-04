# Install every Gabriel skill. With -WithAddons, also install the curated
# skills from other packs listed in addons.txt (from upstream, never vendored).
# This script copies skill folders only. Run /setup-gabriel-skills in your
# agent chat to place AGENTS.md where your harness reads it.
param(
    [switch]$WithAddons,
    [switch]$Project,
    [switch]$DryRun
)

$ScopeFlag = @()
$ScopeName = "this repo"
if (-not $Project) {
    $ScopeFlag = @("-g")
    $ScopeName = "user level"
}

function Invoke-Step {
    param([string[]]$Command)
    if ($DryRun) {
        Write-Host ("+ " + ($Command -join " "))
        return $true
    }
    $exe = $Command[0]
    $rest = @($Command[1..($Command.Count - 1)])
    & $exe @rest | Out-Host
    $code = $LASTEXITCODE
    return ($code -eq 0)
}

Write-Output "Installing Gabriel skills ($ScopeName)..."
$packCommand = @("npx", "--yes", "skills@latest", "add", "gabriel-lafrance/skills", "--all") + $ScopeFlag
if (-not (Invoke-Step -Command $packCommand)) {
    Write-Error "Pack install failed. Add-ons not attempted."
    exit 1
}

if ($WithAddons) {
    $addonsFile = Join-Path $PSScriptRoot "addons.txt"
    if (-not (Test-Path $addonsFile)) {
        Write-Error "Missing $addonsFile"
        exit 1
    }
    $failures = 0
    foreach ($line in Get-Content -LiteralPath $addonsFile) {
        $trimmed = $line.Trim()
        if ($trimmed -eq "" -or $trimmed.StartsWith("#")) { continue }
        $parts = @($trimmed -split '\s+')
        if ($parts.Count -ne 2) {
            Write-Warning "Skipping malformed addons.txt line: $line"
            $failures++
            continue
        }
        $skill = $parts[0]
        $repo = $parts[1]
        if ($Project) {
            $installedDir = Join-Path ".agents\skills" $skill
        } else {
            $installedDir = Join-Path (Join-Path $HOME ".agents\skills") $skill
        }
        if (Test-Path $installedDir) {
            Write-Output "Note: $skill already exists at $installedDir; the skills CLI overwrites by folder name."
        }
        Write-Output "Installing add-on $skill from $repo ($ScopeName)..."
        $addonCommand = @("npx", "--yes", "skills@latest", "add", $repo, "--skill", $skill) + $ScopeFlag + @("-y")
        if (-not (Invoke-Step -Command $addonCommand)) {
            Write-Warning "Add-on failed: $skill ($repo)"
            $failures++
        }
    }
    if ($failures -gt 0) {
        Write-Error "$failures add-on(s) failed. See lines above."
        exit 1
    }
}

Write-Output "Done. Run /setup-gabriel-skills in your agent chat to place AGENTS.md."
Write-Output "Refresh later with: npx skills@latest update $($ScopeFlag -join ' ') -y"
