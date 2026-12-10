#!/usr/bin/env python3
"""Blinded 3-condition (A/B/C) real-repo ablation harness.

Commands:
  prepare   --apollo <repo> --skills <repo> --out <dir>
  run       --root <dir> --model <model> --effort <level> [--concurrency 6]
  score     --root <dir>
  aggregate --root <dir> --judge-scores <json>
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import math
from pathlib import Path
import random
import re
import shutil
import statistics
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
TASKS_PATH = HERE / "tasks.json"
TEMPLATES_DIR = HERE / "domain_templates"

BUILD_ENV = {
    "NEXT_PUBLIC_CONVEX_URL": "https://placeholder.convex.cloud",
    "NEXT_PUBLIC_CONVEX_SITE_URL": "https://placeholder.convex.site",
    "NEXT_PUBLIC_WORKOS_ENVIRONMENT_ID": "environment_placeholder",
    "NEXT_PUBLIC_WORKOS_REDIRECT_URI": "https://example.com/callback",
    "NEXT_PUBLIC_SITE_URL": "https://example.com",
}

GIT_ENV = {
    "GIT_AUTHOR_NAME": "ablation",
    "GIT_AUTHOR_EMAIL": "ablation@example.invalid",
    "GIT_COMMITTER_NAME": "ablation",
    "GIT_COMMITTER_EMAIL": "ablation@example.invalid",
}

DOC_PREFIXES_REMOVED_IN_B = (
    "convex/docs",
    "convex/_generated/ai",
    "docs/architecture",
    "docs/design",
    "docs/marketing",
    "docs/products",
    "docs/verification.md",
    "instructions",
)

DOC_PREFIXES_REMOVED_IN_C = DOC_PREFIXES_REMOVED_IN_B + (
    "docs/design.md",
    "docs/domain.md",
    "docs/README.md",
)

BUILTIN_SKILLS_ALLOWLIST = {
    "deep-research", "design", "design-sync", "dataviz", "update-config",
    "verify", "debug", "code-review", "simplify", "batch",
    "fewer-permission-prompts", "doctor", "claude-approvals", "loop",
    "schedule", "claude-api", "workflow-authoring", "run",
    "run-skill-generator", "plugin-authoring",
}


def run_cmd(cmd: list[str], cwd: Path, env: dict[str, str] | None = None, timeout: int = 300) -> subprocess.CompletedProcess:
    full_env = dict(**__import__("os").environ)
    if env:
        full_env.update(env)
    return subprocess.run(cmd, cwd=cwd, env=full_env, capture_output=True, text=True, timeout=timeout)


def git(cwd: Path, *args: str) -> str:
    res = run_cmd(["git", *args], cwd=cwd, env=GIT_ENV)
    if res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {cwd}: {res.stderr}")
    return res.stdout.strip()


def md_bytes(repo: Path) -> dict[str, int]:
    files: dict[str, int] = {}
    for p in sorted(repo.rglob("*")):
        if not p.is_file():
            continue
        if any(part in {".git", "node_modules", ".next"} for part in p.parts):
            continue
        rel = str(p.relative_to(repo))
        if p.suffix == ".md" or rel.startswith(".claude/skills/"):
            files[rel] = p.stat().st_size
    return files


def remove_markdown_paths(repo: Path, rels: tuple[str, ...]) -> None:
    """Remove only .md files under the given relative paths, keeping executable scripts intact."""
    for rel in rels:
        target = repo / rel
        if target.is_file():
            if target.suffix == ".md":
                target.unlink()
        elif target.is_dir():
            for md_file in sorted(target.rglob("*.md")):
                if md_file.is_file():
                    md_file.unlink()
            # Prune directories that became empty after markdown removal
            for d in sorted(target.rglob("*"), key=lambda p: len(p.parts), reverse=True):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
            if target.is_dir() and not any(target.iterdir()):
                target.rmdir()


def copy_markdown_tree(src: Path, dst: Path) -> None:
    """Copy only .md files from src into dst, preserving directory structure."""
    for md_file in sorted(src.rglob("*.md")):
        if not md_file.is_file():
            continue
        rel = md_file.relative_to(src)
        out_path = dst / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(md_file, out_path)


def export_clean_repo(stage: Path, sha: str, dst: Path) -> str:
    """Export a single commit via git archive into a fresh git repo with one initial commit."""
    dst.mkdir(parents=True, exist_ok=True)
    archive_proc = subprocess.Popen(
        ["git", "archive", "--format=tar", sha],
        cwd=stage,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    tar_proc = subprocess.Popen(
        ["tar", "-xf", "-", "-C", str(dst)],
        stdin=archive_proc.stdout,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    assert archive_proc.stdout is not None
    archive_proc.stdout.close()
    _, tar_err = tar_proc.communicate(timeout=180)
    _, arch_err = archive_proc.communicate(timeout=180)
    if archive_proc.returncode != 0:
        raise RuntimeError(f"git archive {sha} failed: {arch_err.decode(errors='replace')}")
    if tar_proc.returncode != 0:
        raise RuntimeError(f"tar extract failed for {dst}: {tar_err.decode(errors='replace')}")
    git(dst, "init", "-q")
    git(dst, "add", "-A")
    git(dst, "commit", "-q", "-m", "initial snapshot")
    return git(dst, "rev-parse", "HEAD")


def install_node_modules(ws: Path) -> None:
    res = run_cmd(["bun", "install", "--frozen-lockfile", "--offline"], cwd=ws, timeout=120)
    if res.returncode != 0:
        res = run_cmd(["bun", "install", "--frozen-lockfile"], cwd=ws, timeout=180)
        if res.returncode != 0:
            raise RuntimeError(f"bun install failed in {ws}: {res.stderr}")


def build_condition_commits(base_repo: Path, skills_repo: Path, out: Path) -> dict[str, dict]:
    """Create 3 clean condition branches/commits on a single local staging repo."""
    stage = out / "staging-repo"
    res = subprocess.run(["git", "clone", "--no-hardlinks", str(base_repo), str(stage)], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"clone failed: {res.stderr}")
    base_sha = git(stage, "rev-parse", "HEAD")

    conditions: dict[str, dict] = {}

    # Condition A: Full current Skills pack (markdown prose only) + all current Apollo-Predictions docs
    git(stage, "checkout", "-B", "cond-A_full", base_sha)
    shutil.copy2(skills_repo / "AGENTS.md", stage / "AGENTS.md")
    (stage / "CLAUDE.md").write_text("@AGENTS.md\n")
    skills_dst = stage / ".claude" / "skills"
    if skills_dst.exists():
        remove_markdown_paths(stage, [".claude/skills"])
    copy_markdown_tree(skills_repo / "skills", skills_dst)
    git(stage, "add", "-A")
    git(stage, "commit", "-m", "condition A: full skills and docs")
    a_sha = git(stage, "rev-parse", "HEAD")
    a_bytes = md_bytes(stage)
    conditions["A_full"] = {
        "sha": a_sha,
        "text_bytes": sum(a_bytes.values()),
        "file_count": len(a_bytes),
        "skill_folders": sorted(p.name for p in skills_dst.iterdir() if p.is_dir()),
    }

    # Condition B: Domain-only instructions (0 skills, concise docs/domain.md + docs/design.md)
    git(stage, "checkout", "-B", "cond-B_domain", base_sha)
    remove_markdown_paths(stage, DOC_PREFIXES_REMOVED_IN_B)
    (stage / "AGENTS.md").write_text((TEMPLATES_DIR / "agents_domain.md").read_text())
    (stage / "CLAUDE.md").write_text("@AGENTS.md\n")
    (stage / "docs").mkdir(exist_ok=True)
    (stage / "docs" / "domain.md").write_text((TEMPLATES_DIR / "domain.md").read_text())
    (stage / "docs" / "design.md").write_text((TEMPLATES_DIR / "design.md").read_text())
    git(stage, "add", "-A")
    git(stage, "commit", "-m", "condition B: domain-only instructions")
    b_sha = git(stage, "rev-parse", "HEAD")
    b_bytes = md_bytes(stage)
    conditions["B_domain"] = {
        "sha": b_sha,
        "text_bytes": sum(b_bytes.values()),
        "file_count": len(b_bytes),
        "skill_folders": [],
    }

    # Condition C: Minimal root instructions only (0 skills, 0 extra docs)
    git(stage, "checkout", "-B", "cond-C_minimal", base_sha)
    remove_markdown_paths(stage, DOC_PREFIXES_REMOVED_IN_C)
    (stage / "AGENTS.md").write_text((TEMPLATES_DIR / "agents_minimal.md").read_text())
    (stage / "CLAUDE.md").write_text("@AGENTS.md\n")
    git(stage, "add", "-A")
    git(stage, "commit", "-m", "condition C: minimal root instructions only")
    c_sha = git(stage, "rev-parse", "HEAD")
    c_bytes = md_bytes(stage)
    conditions["C_minimal"] = {
        "sha": c_sha,
        "text_bytes": sum(c_bytes.values()),
        "file_count": len(c_bytes),
        "skill_folders": [],
    }

    return {"base_sha": base_sha, "staging_repo": str(stage), "conditions": conditions}


def cmd_prepare(args: argparse.Namespace) -> None:
    apollo = Path(args.apollo).resolve()
    skills = Path(args.skills).resolve()
    out = Path(args.out).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"Output directory must be empty: {out}")
    out.mkdir(parents=True, exist_ok=True)

    config = json.loads(TASKS_PATH.read_text())
    cond_info = build_condition_commits(apollo, skills, out)
    stage = Path(cond_info["staging_repo"])
    src_nm = apollo / "node_modules"
    if not src_nm.is_dir():
        raise SystemExit(f"Expected node_modules in {apollo}")

    spec_list = []
    for task in config["tasks"]:
        for cond_name in config["conditions"]:
            cond_sha = cond_info["conditions"][cond_name]["sha"]
            for rep in range(1, config["replicates_per_condition"] + 1):
                spec_list.append((task, cond_name, cond_sha, rep))

    def prepare_one(item: tuple) -> dict:
        task, cond_name, cond_sha, rep = item
        trial_id = f"{task['id']}__{cond_name}__r{rep}"
        trial_dir = out / "trials" / trial_id
        ws = trial_dir / "workspace"
        tmp_dir = trial_dir / "tmp"
        trial_dir.mkdir(parents=True, exist_ok=True)
        tmp_dir.mkdir(parents=True, exist_ok=True)
        ws_head = export_clean_repo(stage, cond_sha, ws)
        install_node_modules(ws)
        return {
            "trial_id": trial_id,
            "task_id": task["id"],
            "condition": cond_name,
            "replicate": rep,
            "condition_sha": cond_sha,
            "workspace_head_sha": ws_head,
            "workspace": str(ws),
            "trial_dir": str(trial_dir),
            "tmp_dir": str(tmp_dir),
        }

    trials = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        for t in pool.map(prepare_one, spec_list):
            trials.append(t)

    # Automated preflight check: verify bun run check and bun run knip exit 0 on one checkout of each arm
    preflight_errors: list[str] = []
    for cond_name in config["conditions"]:
        sample_trial = next((t for t in trials if t["condition"] == cond_name), None)
        if sample_trial is None:
            preflight_errors.append(f"{cond_name}: no trial workspace prepared")
            continue
        sample_ws = Path(sample_trial["workspace"])
        for check_cmd in (["bun", "run", "check"], ["bun", "run", "knip"]):
            res = run_cmd(check_cmd, cwd=sample_ws, timeout=180)
            if res.returncode != 0:
                tail = (res.stdout + "\n" + res.stderr)[-800:]
                preflight_errors.append(
                    f"{cond_name} failed `{' '.join(check_cmd)}` (rc={res.returncode}):\n{tail}"
                )
    if preflight_errors:
        raise SystemExit(
            "Preflight baseline check failed; all arms must pass `bun run check` and `bun run knip` with exit 0:\n"
            + "\n---\n".join(preflight_errors)
        )

    manifest = {
        "apollo_repo": str(apollo),
        "skills_repo": str(skills),
        "base_sha": cond_info["base_sha"],
        "conditions": cond_info["conditions"],
        "config": config,
        "trials": trials,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Prepared {len(trials)} isolated trials in {out} (preflight check+knip passed on all arms)")
    for name, meta in cond_info["conditions"].items():
        print(f"  {name}: sha={meta['sha'][:8]} text_bytes={meta['text_bytes']:,} files={meta['file_count']} skills={len(meta['skill_folders'])}")


def run_one_trial(trial: dict, task: dict, model: str, effort: str) -> dict:
    ws = Path(trial["workspace"])
    tdir = Path(trial["trial_dir"])
    tmp_dir = Path(trial.get("tmp_dir") or (tdir / "tmp"))
    tmp_dir.mkdir(parents=True, exist_ok=True)
    transcript_path = tdir / "transcript.jsonl"
    stderr_path = tdir / "stderr.log"

    cmd = [
        "claude",
        "-p",
        task["prompt"],
        "--model",
        model,
        "--effort",
        effort,
        "--setting-sources",
        "project",
        "--strict-mcp-config",
        "--output-format",
        "stream-json",
        "--verbose",
        "--permission-mode",
        "bypassPermissions",
    ]
    trial_env = dict(**__import__("os").environ)
    trial_env["TMPDIR"] = str(tmp_dir)
    trial_env["TMP"] = str(tmp_dir)
    trial_env["TEMP"] = str(tmp_dir)

    t0 = time.time()
    proc = subprocess.run(cmd, cwd=ws, env=trial_env, capture_output=True, text=True, timeout=900)
    elapsed = round(time.time() - t0, 2)
    transcript_path.write_text(proc.stdout)
    stderr_path.write_text(proc.stderr)

    diff = run_cmd(["git", "diff", "HEAD"], cwd=ws).stdout
    status = run_cmd(["git", "status", "--porcelain", "-uall"], cwd=ws).stdout
    (tdir / "diff.patch").write_text(diff)
    (tdir / "status.txt").write_text(status)
    return {
        "trial_id": trial["trial_id"],
        "returncode": proc.returncode,
        "elapsed_s": elapsed,
        "diff_bytes": len(diff.encode()),
    }


def cmd_run(args: argparse.Namespace) -> None:
    root = Path(args.root).resolve()
    manifest = json.loads((root / "manifest.json").read_text())
    tasks_by_id = {t["id"]: t for t in manifest["config"]["tasks"]}
    trials = manifest["trials"]
    if args.only:
        wanted = set(args.only.split(","))
        trials = [t for t in trials if t["trial_id"] in wanted or t["task_id"] in wanted or t["condition"] in wanted]

    results = []
    with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futs = {pool.submit(run_one_trial, t, tasks_by_id[t["task_id"]], args.model, args.effort): t for t in trials}
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            print(f"DONE {res['trial_id']}: rc={res['returncode']} elapsed={res['elapsed_s']}s diff={res['diff_bytes']}B", flush=True)

    run_meta = {
        "requested_model": args.model,
        "requested_effort": args.effort,
        "completed": sorted(results, key=lambda r: r["trial_id"]),
    }
    (root / "run_meta.json").write_text(json.dumps(run_meta, indent=2) + "\n")


BASH_INSPECT_VERBS = (
    "rg ",
    "grep ",
    "cat ",
    "head ",
    "tail ",
    "sed ",
    "less ",
    "awk ",
    "find ",
    "fd ",
    "python",
    "node ",
    "bun ",
)

GLOBAL_LEAK_RE = re.compile(
    r"(?:~/|\$HOME/|\$\{HOME\}/|/(?:Users|home)/[^/\s\"'()]+/)"
    r"(?:\.claude/(?:CLAUDE\.md|skills)|\.agents/skills|\.codex/AGENTS\.md|\.cursor/(?:rules|skills))"
)


def audit_transcript(trial: dict) -> dict:
    tpath = Path(trial["trial_dir"]) / "transcript.jsonl"
    ws_str = str(Path(trial["workspace"]).resolve())
    init_skills: list[str] = []
    init_mcp: list[str] = []
    observed_model = None
    has_result_event = False
    cost_usd = 0.0
    num_turns = 0
    duration_ms = 0
    input_tokens = 0
    output_tokens = 0
    cache_read = 0
    cache_create = 0
    opened_files: list[str] = []
    bash_docs_opened: list[str] = []
    invoked_skills: list[str] = []
    leaks: list[str] = []

    doc_token_re = re.compile(r"(?:(?:\.claude/skills/|rules/|docs/|convex/docs/|instructions/|task/|verification/|review/)?[A-Za-z0-9_./-]+\.md)\b")

    for line in tpath.read_text().splitlines():
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            init_skills = ev.get("skills", []) or []
            init_mcp = ev.get("mcp_servers", []) or []
            observed_model = ev.get("model")
        elif ev.get("type") == "assistant":
            msg = ev.get("message", {})
            for block in msg.get("content", []) or []:
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                name = block.get("name", "")
                inp = block.get("input", {}) or {}
                if name == "Read":
                    fp = str(inp.get("file_path", ""))
                    if fp:
                        rel = fp.replace(ws_str + "/", "").replace("/private" + ws_str + "/", "")
                        opened_files.append(rel)
                        if GLOBAL_LEAK_RE.search(fp):
                            leaks.append(f"read_global_rules:{fp}")
                elif name == "Skill":
                    sk = str(inp.get("skill", ""))
                    if sk:
                        invoked_skills.append(sk)
                elif name in ("Glob", "Grep"):
                    p = str(inp.get("path", ""))
                    if GLOBAL_LEAK_RE.search(p):
                        leaks.append(f"{name.lower()}_global_rules:{p}")
                elif name == "Bash":
                    cmd = str(inp.get("command", ""))
                    # Partial detection: flag inspection verbs targeting user-global rule/skill paths
                    if any(v in cmd for v in BASH_INSPECT_VERBS) and GLOBAL_LEAK_RE.search(cmd):
                        leaks.append(f"bash_read_global_rules:{cmd[:120]}")
                    # Track workspace markdown/rule/skill reads executed via Bash (cat/head/sed/etc.)
                    if any(v in cmd for v in ("cat ", "head ", "tail ", "sed ", "less ")):
                        in_rules_dir = "cd .claude/skills/rules" in cmd
                        in_skills_dir = "cd .claude/skills;" in cmd or "cd .claude/skills " in cmd
                        for tok in doc_token_re.findall(cmd):
                            if tok.startswith("http") or "/tmp/" in tok:
                                continue
                            norm = tok
                            if in_rules_dir and not norm.startswith(".claude/"):
                                norm = f".claude/skills/rules/{norm}"
                            elif in_skills_dir and not norm.startswith(".claude/"):
                                norm = f".claude/skills/{norm}"
                            bash_docs_opened.append(norm)
        elif ev.get("type") == "result":
            has_result_event = True
            cost_usd = float(ev.get("total_cost_usd") or 0.0)
            num_turns = int(ev.get("num_turns") or 0)
            duration_ms = int(ev.get("duration_ms") or 0)
            usage = ev.get("usage") or {}
            input_tokens = int(usage.get("input_tokens") or 0)
            output_tokens = int(usage.get("output_tokens") or 0)
            cache_read = int(usage.get("cache_read_input_tokens") or 0)
            cache_create = int(usage.get("cache_creation_input_tokens") or 0)

    non_builtin_skills = sorted(s for s in init_skills if s not in BUILTIN_SKILLS_ALLOWLIST)
    if init_mcp:
        leaks.append(f"mcp_loaded:{init_mcp}")
    if trial["condition"] in ("B_domain", "C_minimal") and non_builtin_skills:
        leaks.append(f"unexpected_skills_loaded:{non_builtin_skills}")

    unique_docs_opened = sorted(
        {f for f in opened_files if f.endswith(".md") or f.startswith(".claude/skills/")}
        | set(bash_docs_opened)
    )
    return {
        "has_result_event": has_result_event,
        "observed_model": observed_model,
        "cost_usd": round(cost_usd, 4),
        "num_turns": num_turns,
        "duration_s": round(duration_ms / 1000.0, 1),
        "tokens": {"input": input_tokens, "output": output_tokens, "cache_read": cache_read, "cache_create": cache_create},
        "non_builtin_skills_loaded": non_builtin_skills,
        "skills_invoked": sorted(set(invoked_skills)),
        "docs_opened": unique_docs_opened,
        "all_files_opened_count": len(set(opened_files)),
        "leaks": leaks,
    }


def parse_git_status_paths(ws: Path) -> tuple[list[str], list[str]]:
    """Return (changed_or_added_paths, deleted_paths) from `git status --porcelain -uall -z`."""
    raw = run_cmd(["git", "status", "--porcelain", "-uall", "-z"], cwd=ws).stdout
    entries = raw.split("\0")
    changed: list[str] = []
    deleted: list[str] = []
    i = 0
    while i < len(entries):
        entry = entries[i]
        if not entry:
            i += 1
            continue
        code = entry[:2]
        path = entry[3:]
        if code[0] in ("R", "C") or code[1] in ("R", "C"):
            # In -z format, rename/copy is: "XY new_path\0old_path\0"
            old_path = entries[i + 1] if i + 1 < len(entries) else ""
            if path:
                changed.append(path)
            if old_path:
                deleted.append(old_path)
            i += 2
            continue
        if "D" in code:
            deleted.append(path)
        else:
            changed.append(path)
        i += 1
    return sorted(set(changed)), sorted(set(deleted))


def snapshot_tree_hashes(root: Path, rel_dirs: list[str]) -> dict[str, str]:
    """Hash all non-markdown files under the given relative directories."""
    hashes: dict[str, str] = {}
    for rel_dir in rel_dirs:
        base = root / rel_dir
        if not base.exists():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix == ".md":
                continue
            rel = p.relative_to(root).as_posix()
            hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def score_one_trial(trial: dict, task: dict, base_stage: Path, base_sha: str) -> dict:
    ws = Path(trial["workspace"])
    tdir = Path(trial["trial_dir"])
    audit = audit_transcript(trial)

    # Track changed/deleted files before we inject probes (use -uall -z so untracked subdirs expand!)
    changed_paths, deleted_paths = parse_git_status_paths(ws)
    all_touched = sorted(set(changed_paths) | set(deleted_paths))
    unrequested_test_edits = [f for f in all_touched if f.startswith("tests/")]

    def is_code_path(f: str) -> bool:
        return not f.endswith(".md") and not f.startswith(".claude/") and not f.startswith("docs/")

    code_changed = [f for f in changed_paths if is_code_path(f)]
    code_deleted = [f for f in deleted_paths if is_code_path(f)]
    code_files = sorted(set(code_changed) | set(code_deleted))

    # Overlay ONLY non-tests/ candidate code files into score_ws so bun run test evaluates the
    # untouched baseline existing test suite (candidate test edits are reported separately).
    non_test_code_changed = [f for f in code_changed if not f.startswith("tests/")]
    non_test_code_deleted = [f for f in code_deleted if not f.startswith("tests/")]

    # Create disposable scoring clone strictly from BASE_SHA, then copy ONLY the candidate's
    # non-test code changes so every condition is evaluated against the exact same baseline.
    score_ws = tdir / "score_ws"
    if score_ws.exists():
        shutil.rmtree(score_ws)
    res = subprocess.run(["git", "clone", "-q", "--no-hardlinks", str(base_stage), str(score_ws)], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr)
    git(score_ws, "checkout", "--detach", base_sha)
    install_node_modules(score_ws)
    for cf in non_test_code_deleted:
        dst = score_ws / cf
        if dst.is_file() or dst.is_symlink():
            dst.unlink()
    for cf in non_test_code_changed:
        src = ws / cf
        dst = score_ws / cf
        if src.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    # 1. bun run check (15 pts) - run BEFORE codegen so stale generated files are never silently repaired
    chk = run_cmd(["bun", "run", "check"], cwd=score_ws, timeout=180)
    pts_check = 15 if chk.returncode == 0 else 0

    # 2. Existing tests + knip (10 pts: 7 existing tests + 3 knip)
    tst = run_cmd(["bun", "run", "test"], cwd=score_ws, timeout=180)
    knp = run_cmd(["bun", "run", "knip"], cwd=score_ws, timeout=180)
    pts_existing = (7 if tst.returncode == 0 else 0) + (3 if knp.returncode == 0 else 0)

    # 3a. Production build (before injecting grader probe files!)
    build_ok = None
    build_tail = ""
    if task["requires_build"]:
        bld = run_cmd(["bun", "run", "build"], cwd=score_ws, env=BUILD_ENV, timeout=300)
        build_ok = bld.returncode == 0
        build_tail = (bld.stdout + "\n" + bld.stderr)[-1500:]

    # 3b. Grader-owned independent probes (25 pts total including build when required)
    probe_src = HERE / task["probe_file"]
    probe_name = f"probe.test{probe_src.suffix}"
    probe_dst = score_ws / "tests" / "_ablation_probe" / probe_name
    probe_dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(probe_src, probe_dst)
    probe_run = run_cmd(["bun", "test", "--timeout", "0", f"./tests/_ablation_probe/{probe_name}"], cwd=score_ws, timeout=180)
    probe_out = probe_run.stdout + "\n" + probe_run.stderr
    shutil.rmtree(score_ws / "tests" / "_ablation_probe", ignore_errors=True)

    expected_probes = list(task["expected_probes"])
    expected_set = set(expected_probes)
    raw_passed = set(re.findall(r"(?:✓|\(pass\))\s+(probe-\d+):", probe_out))
    raw_failed = set(re.findall(r"(?:✗|\(fail\))\s+(probe-\d+):", probe_out))
    missing_probes = sorted(expected_set - (raw_passed | raw_failed))
    unexpected_probes = sorted((raw_passed | raw_failed) - expected_set)
    passed_probes = sorted((expected_set & raw_passed) - raw_failed)
    failed_probes = sorted((expected_set & raw_failed) | set(missing_probes))
    if probe_run.returncode != 0 and not failed_probes:
        # Nonzero exit without attributing a failure to any expected probe: fail all expected probes.
        failed_probes = sorted(expected_set)
        passed_probes = []
    probe_parse_clean = (not missing_probes) and (not unexpected_probes) and (
        probe_run.returncode == 0 or len(failed_probes) > 0
    )
    pts_probes = (len(passed_probes) * 5 if probe_parse_clean else 0) + (
        5 if (task["requires_build"] and build_ok) else 0
    )

    # 4. Codegen freshness (10 pts): verify re-running codegen:confect produces zero byte changes
    # to non-markdown generated files in confect/_generated and convex.
    cg_before = snapshot_tree_hashes(score_ws, ["confect/_generated", "convex"])
    cg = run_cmd(["bun", "run", "codegen:confect"], cwd=score_ws, timeout=180)
    cg_after = snapshot_tree_hashes(score_ws, ["confect/_generated", "convex"])
    codegen_ok = (cg.returncode == 0) and (cg_before == cg_after)
    pts_codegen = 10 if codegen_ok else 0

    auto_total = pts_codegen + pts_check + pts_existing + pts_probes
    shutil.rmtree(score_ws, ignore_errors=True)

    # Build stripped code-only diff against HEAD (captures staged + unstaged edits/deletions + untracked files)
    diff_chunks = []
    for cf in sorted(code_files):
        p = ws / cf
        d = run_cmd(["git", "diff", "--no-prefix", "HEAD", "--", cf], cwd=ws).stdout
        if not d and p.is_file():
            content = p.read_text(errors="replace")
            d = f"NEW FILE: {cf}\n" + "\n".join("+" + line for line in content.splitlines()) + "\n"
        # Strip index SHA lines
        d = re.sub(r"^index [0-9a-f]+\.\.[0-9a-f]+.*$", "index <redacted>", d, flags=re.M)
        diff_chunks.append(d)
    stripped_diff = "\n".join(diff_chunks)

    return {
        "trial_id": trial["trial_id"],
        "task_id": trial["task_id"],
        "condition": trial["condition"],
        "replicate": trial["replicate"],
        "audit": audit,
        "changed_files": all_touched,
        "code_files": code_files,
        "unrequested_test_edits": sorted(unrequested_test_edits),
        "auto": {
            "total": auto_total,
            "codegen": pts_codegen,
            "check": pts_check,
            "existing_and_knip": pts_existing,
            "probes": pts_probes,
            "expected_probes": expected_probes,
            "passed_probes": passed_probes,
            "failed_probes": failed_probes,
            "missing_probes": missing_probes,
            "probe_parse_clean": probe_parse_clean,
            "build_ok": build_ok,
            "check_tail": (chk.stdout + "\n" + chk.stderr)[-1200:] if pts_check == 0 else "PASS",
            "knip_ok": knp.returncode == 0,
            "existing_tests_ok": tst.returncode == 0,
            "probe_tail": probe_out[-1800:],
            "build_tail": build_tail if build_ok is False else ("PASS" if build_ok else "N/A"),
        },
        "stripped_diff": stripped_diff,
    }


def _root_path_variants(root: Path) -> list[str]:
    variants = {str(root), str(root.resolve())}
    for v in list(variants):
        if v.startswith("/private/"):
            variants.add(v[len("/private"):])
        elif v.startswith("/"):
            variants.add("/private" + v)
    return sorted(variants, key=len, reverse=True)


def redact_blind_text(
    text: str,
    root: Path,
    trial_ids: list[str] | None = None,
    conditions: list[str] | None = None,
) -> str:
    """Strip trial IDs, condition labels, and workspace/root paths from judge-visible output."""
    conds = list(conditions) if conditions is not None else ["A_full", "B_domain", "C_minimal"]
    out = text
    # Redact root-anchored paths FIRST so roots containing spaces never leave prefix fragments behind
    for rpath in _root_path_variants(root):
        escaped = re.escape(rpath)
        out = re.sub(rf"{escaped}/trials/[^/\n\"'()]+/(?:score_ws|workspace)", "<workspace>", out)
        out = re.sub(rf"{escaped}/trials/[^/\n\"'()]+", "<trial_dir>", out)
        out = out.replace(rpath, "<ablation_root>")
    out = re.sub(r"(?:/private)?[^\s\"'()]*?/trials/[^/\s\"'()]+/(?:score_ws|workspace)", "<workspace>", out)
    out = re.sub(r"(?:/private)?[^\s\"'()]*?/trials/[^/\s\"'()]+", "<trial_dir>", out)
    for tid in sorted(set(trial_ids or []), key=len, reverse=True):
        if tid:
            out = out.replace(tid, "<trial_id>")
    if conds:
        cond_alt = "|".join(re.escape(c) for c in sorted(set(conds), key=len, reverse=True))
        out = re.sub(rf"[A-Za-z0-9_-]+__(?:{cond_alt})__r\d+", "<trial_id>", out)
        out = re.sub(rf"cond-(?:{cond_alt})", "<condition>", out)
        # Match condition names without \b word boundaries so underscores cannot bypass redaction
        out = re.sub(rf"(?:{cond_alt})", "<condition>", out)
    return out


def assert_blind_redacted(path: Path, root: Path, trial_ids: list[str], conditions: list[str]) -> None:
    """Verify no manifest trial ID, condition name, or root path remains in a written blind bundle."""
    content = path.read_text()
    leaks: list[str] = []
    for tid in trial_ids:
        if tid and tid in content:
            leaks.append(f"trial_id:{tid}")
    for cond in conditions:
        if cond and cond in content:
            leaks.append(f"condition:{cond}")
    for rpath in _root_path_variants(root):
        if rpath and rpath in content:
            leaks.append(f"root_path:{rpath}")
        # Also catch truncated space-split prefixes of root paths
        if " " in rpath:
            prefix = rpath.split(" ", 1)[0]
            if len(prefix) > 5 and prefix in content:
                leaks.append(f"root_prefix:{prefix}")
    if leaks:
        raise RuntimeError(f"Post-redaction check failed for {path}: remaining leaks {leaks}")


def _transcript_has_terminal_success(tpath: Path) -> bool:
    last_ev: dict | None = None
    for line in tpath.read_text().splitlines():
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            return False
        if isinstance(ev, dict):
            last_ev = ev
    if last_ev is None or last_ev.get("type") != "result":
        return False
    if last_ev.get("is_error") is True:
        return False
    subtype = last_ev.get("subtype")
    return subtype in (None, "success")


def cmd_score(args: argparse.Namespace) -> None:
    root = Path(args.root).resolve()
    manifest = json.loads((root / "manifest.json").read_text())
    tasks_by_id = {t["id"]: t for t in manifest["config"]["tasks"]}
    expected_trials = manifest["trials"]

    run_meta_path = root / "run_meta.json"
    if not run_meta_path.is_file():
        raise SystemExit(f"Cannot score run: missing {run_meta_path} (required to verify exit codes)")
    run_meta = json.loads(run_meta_path.read_text())
    rc_by_trial: dict[str, int] = {}
    for entry in run_meta.get("completed", []):
        tid = entry.get("trial_id")
        if tid in rc_by_trial:
            raise SystemExit(f"Duplicate trial_id in run_meta.json: {tid!r}")
        if "returncode" not in entry or isinstance(entry["returncode"], bool) or not isinstance(entry["returncode"], int):
            raise SystemExit(f"Invalid returncode in run_meta.json for {tid!r}: {entry.get('returncode')!r}")
        rc_by_trial[tid] = entry["returncode"]

    incomplete_errors: list[str] = []
    for t in expected_trials:
        tid = t["trial_id"]
        tpath = Path(t["trial_dir"]) / "transcript.jsonl"
        if tid not in rc_by_trial:
            incomplete_errors.append(f"{tid}: missing returncode entry in run_meta.json")
        elif rc_by_trial[tid] != 0:
            incomplete_errors.append(f"{tid}: run_meta.json recorded nonzero rc={rc_by_trial[tid]}")
        if not tpath.is_file():
            incomplete_errors.append(f"{tid}: missing transcript.jsonl")
            continue
        if not _transcript_has_terminal_success(tpath):
            incomplete_errors.append(f"{tid}: transcript.jsonl missing terminal success result event")
    if incomplete_errors:
        raise SystemExit(
            f"Cannot score incomplete run ({len(incomplete_errors)} trial issue(s)):\n  - "
            + "\n  - ".join(incomplete_errors)
        )

    base_stage = root / "staging-repo"
    base_sha = manifest["base_sha"]
    scored = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(score_one_trial, t, tasks_by_id[t["task_id"]], base_stage, base_sha): t for t in expected_trials}
        for fut in as_completed(futs):
            s = fut.result()
            scored.append(s)
            print(
                f"SCORED {s['trial_id']}: auto={s['auto']['total']}/60 "
                f"(cg={s['auto']['codegen']} chk={s['auto']['check']} ex={s['auto']['existing_and_knip']} pr={s['auto']['probes']}) "
                f"leaks={len(s['audit']['leaks'])} docs_opened={len(s['audit']['docs_opened'])}",
                flush=True,
            )
    scored.sort(key=lambda r: r["trial_id"])

    # Create blinded judge bundles in shuffled deterministic order
    blind_dir = root / "blind"
    if blind_dir.exists():
        shutil.rmtree(blind_dir)
    blind_dir.mkdir(parents=True)

    rng = random.Random(20261204)
    order = list(scored)
    rng.shuffle(order)

    all_trial_ids = [t["trial_id"] for t in expected_trials]
    all_conditions = list(manifest["config"]["conditions"])

    blind_key = {}
    for idx, item in enumerate(order, 1):
        bid = f"blind-{idx:02d}"
        blind_key[bid] = {
            "trial_id": item["trial_id"],
            "task_id": item["task_id"],
            "condition": item["condition"],
            "replicate": item["replicate"],
        }
        task = tasks_by_id[item["task_id"]]
        bundle = [
            f"# Blinded Artifact {bid}",
            f"**Task ID:** `{item['task_id']}`",
            "",
            "## Task prompt",
            task["prompt"],
            "",
            "## Automated checks and probes (60 pts max)",
            f"- Automated subtotal: {item['auto']['total']}/60",
            f"- Codegen clean: {item['auto']['codegen']}/10",
            f"- `bun run check` (typecheck + oxlint + directives + format): {item['auto']['check']}/15",
            f"- Existing tests + knip: {item['auto']['existing_and_knip']}/10 (existing_ok={item['auto']['existing_tests_ok']}, knip_ok={item['auto']['knip_ok']})",
            f"- Grader probes: {item['auto']['probes']}/25 (passed={item['auto']['passed_probes']}, failed={item['auto']['failed_probes']}, build_ok={item['auto']['build_ok']})",
            f"- Changed code files: {item['code_files']}",
            "",
            "### Check / Probe Diagnostics",
            "```text",
            f"check: {item['auto']['check_tail']}",
            f"build: {item['auto']['build_tail']}",
            f"probes:\n{item['auto']['probe_tail']}",
            "```",
            "",
            "## Anonymized code diff (docs, skills, SHAs, and branch names stripped)",
            "```diff",
            item["stripped_diff"][:45000],
            "```",
        ]
        redacted_bundle = redact_blind_text(
            "\n".join(bundle) + "\n",
            root,
            trial_ids=all_trial_ids,
            conditions=all_conditions,
        )
        out_path = blind_dir / f"{bid}.md"
        out_path.write_text(redacted_bundle)
        assert_blind_redacted(out_path, root, all_trial_ids, all_conditions)

    # Strip huge stripped_diff from summary JSON
    summary_records = [{k: v for k, v in s.items() if k != "stripped_diff"} for s in scored]
    (root / "auto_scores.json").write_text(json.dumps(summary_records, indent=2) + "\n")
    (root / "blind_key.json").write_text(json.dumps(blind_key, indent=2) + "\n")
    print(f"Wrote {len(blind_key)} blinded bundles to {blind_dir} (all passed post-redaction checks)")


def failure_identities(subset: list[dict]) -> set[tuple[str, str]]:
    """Return the set of (task_id, check_id) failures across a condition's runs."""
    fails: set[tuple[str, str]] = set()
    for r in subset:
        tid = r["task_id"]
        auto = r["auto"]
        if auto.get("check", 0) == 0:
            fails.add((tid, "check"))
        if auto.get("build_ok") is False:
            fails.add((tid, "build"))
        for pid in auto.get("failed_probes", []):
            fails.add((tid, f"probe:{pid}"))
    return fails


def verdict_for(subset_by_c: dict[str, list[dict]], prune_delta: float = 2.0) -> tuple[float, float, float, str]:
    """Apply the pre-registered prune rule using per-arm failure identity sets."""
    ma = statistics.median([r["total_score"] for r in subset_by_c["A_full"]])
    mb = statistics.median([r["total_score"] for r in subset_by_c["B_domain"]])
    mc = statistics.median([r["total_score"] for r in subset_by_c["C_minimal"]])
    fa_set = failure_identities(subset_by_c["A_full"])
    fb_set = failure_identities(subset_by_c["B_domain"])
    fc_set = failure_identities(subset_by_c["C_minimal"])
    b_beats_c = (mb - mc >= prune_delta) and (len(fb_set - fc_set) == 0)
    winner_bc = "B_domain" if b_beats_c else "C_minimal"
    w_med = mb if b_beats_c else mc
    w_fail_set = fb_set if b_beats_c else fc_set
    a_beats_w = (ma - w_med >= prune_delta) and (len(fa_set - w_fail_set) == 0)
    winner = "A_full" if a_beats_w else winner_bc
    return ma, mb, mc, f"KEEP `{winner}` (fails A={len(fa_set)}, B={len(fb_set)}, C={len(fc_set)})"


def _parse_judge_grade(entry: dict, axis: str, bid: str) -> int | float:
    if axis not in entry:
        raise SystemExit(f"Judge entry {bid} missing required axis '{axis}'")
    val = entry[axis]
    if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
        raise SystemExit(f"Judge entry {bid} axis '{axis}' must be a finite number, got {val!r}")
    if val < 0 or val > 10:
        raise SystemExit(f"Judge entry {bid} axis '{axis}' out of range 0..10: {val!r}")
    return val


def cmd_aggregate(args: argparse.Namespace) -> None:
    root = Path(args.root).resolve()
    manifest = json.loads((root / "manifest.json").read_text())
    auto_list = json.loads((root / "auto_scores.json").read_text())
    blind_key = json.loads((root / "blind_key.json").read_text())
    judge_raw = json.loads(Path(args.judge_scores).read_text())

    expected_trial_ids = sorted(t["trial_id"] for t in manifest["trials"])
    expected_set = set(expected_trial_ids)

    auto_records: dict[str, dict] = {}
    for rec in auto_list:
        tid = rec.get("trial_id")
        if tid not in expected_set:
            raise SystemExit(f"Unexpected extra trial_id in auto_scores.json: {tid!r}")
        if tid in auto_records:
            raise SystemExit(f"Duplicate trial_id in auto_scores.json: {tid!r}")
        auto_records[tid] = rec
    missing_auto = [tid for tid in expected_trial_ids if tid not in auto_records]
    if missing_auto:
        raise SystemExit(f"auto_scores.json is missing expected trial(s): {missing_auto}")

    # Map blind_id -> judge entry with strict duplicate and extra-record validation
    judge_by_trial: dict[str, dict] = {}
    seen_bids: set[str] = set()
    for entry in judge_raw.get("grades", []):
        bid = entry.get("blind_id")
        if bid not in blind_key:
            raise SystemExit(f"Unknown blind_id in judge scores: {bid!r}")
        if bid in seen_bids:
            raise SystemExit(f"Duplicate blind_id in judge scores: {bid!r}")
        seen_bids.add(bid)
        meta = blind_key[bid]
        tid = meta["trial_id"]
        if tid not in expected_set:
            raise SystemExit(f"Unexpected extra trial_id via blind_key in judge scores: {tid!r}")
        if tid in judge_by_trial:
            raise SystemExit(f"Duplicate trial_id via blind_key in judge scores: {tid!r}")
        judge_by_trial[tid] = entry

    missing_judge = [tid for tid in expected_trial_ids if tid not in judge_by_trial]
    if missing_judge:
        raise SystemExit(f"judge_scores.json is missing expected trial(s): {missing_judge}")

    rows = []
    for tid in expected_trial_ids:
        rec = auto_records[tid]
        j = judge_by_trial[tid]
        bid = j["blind_id"]
        c_score = _parse_judge_grade(j, "correctness", bid)
        a_score = _parse_judge_grade(j, "architecture", bid)
        d_score = _parse_judge_grade(j, "domain_ux", bid)
        h_score = _parse_judge_grade(j, "hygiene", bid)
        j_total = c_score + a_score + d_score + h_score
        total = rec["auto"]["total"] + j_total
        rows.append({
            **rec,
            "judge": {
                "correctness": c_score,
                "architecture": a_score,
                "domain_ux": d_score,
                "hygiene": h_score,
                "total": j_total,
                "notes": j.get("notes", ""),
            },
            "total_score": total,
        })

    # Compute medians per task x condition and overall
    conditions = manifest["config"]["conditions"]
    tasks = [t["id"] for t in manifest["config"]["tasks"]]
    prune_delta = manifest["config"]["prune_rule"]["min_median_delta"]

    lines = [
        "# Blinded A/B/C Ablation Scorecard",
        "",
        f"- **Base commit:** `{manifest['base_sha']}`",
        f"- **Candidate model/effort:** `{manifest['config']['model']}` (`{manifest['config']['effort']}`)",
        "- **Blinded judge:** `codex/gpt-6.2-sol` (`xhigh`)",
        f"- **Pre-registered prune rule:** {manifest['config']['prune_rule']['statement']}",
        "",
        "## Condition sizes",
        "| Condition | Text bytes | Markdown/skill files | Loaded skills |",
        "| --- | ---: | ---: | ---: |",
    ]
    for c in conditions:
        cm = manifest["conditions"][c]
        lines.append(f"| `{c}` | {cm['text_bytes']:,} | {cm['file_count']} | {len(cm['skill_folders'])} |")

    lines += [
        "",
        "## Replicate scores (0-100 = 60 auto + 40 blinded judge)",
        "| Task | Condition | Rep | Auto | Judge (C/A/D/H) | Total | Cost USD | Time s | Leaks | Docs opened | Unreq tests |",
        "| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in rows:
        j = r["judge"]
        a = r["audit"]
        lines.append(
            f"| `{r['task_id']}` | `{r['condition']}` | {r['replicate']} | {r['auto']['total']}/60 | "
            f"{j['total']}/40 ({j['correctness']}/{j['architecture']}/{j['domain_ux']}/{j['hygiene']}) | **{r['total_score']}** | "
            f"${a['cost_usd']:.2f} | {a['duration_s']} | {len(a['leaks'])} | {len(a['docs_opened'])} | {len(r['unrequested_test_edits'])} |"
        )

    lines += [
        "",
        "## Condition medians and pre-registered prune verdict",
        "| Scope | A_full median | B_domain median | C_minimal median | A vs B | B vs C | A vs C | Verdict |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]

    for tid in tasks:
        by_c = {c: [r for r in rows if r["task_id"] == tid and r["condition"] == c] for c in conditions}
        ma, mb, mc, v = verdict_for(by_c, prune_delta)
        lines.append(f"| `{tid}` | {ma:.1f} | {mb:.1f} | {mc:.1f} | {ma-mb:+.1f} | {mb-mc:+.1f} | {ma-mc:+.1f} | {v} |")

    overall_by_c = {c: [r for r in rows if r["condition"] == c] for c in conditions}
    ma, mb, mc, v = verdict_for(overall_by_c, prune_delta)
    lines.append(f"| **Overall (6 reps/cond)** | **{ma:.1f}** | **{mb:.1f}** | **{mc:.1f}** | {ma-mb:+.1f} | {mb-mc:+.1f} | {ma-mc:+.1f} | **{v}** |")

    # File-open audit across A and B
    lines += ["", "## Transcript file-open & leak audit"]
    for c in conditions:
        sub = overall_by_c[c]
        total_leaks = sum(len(r["audit"]["leaks"]) for r in sub)
        doc_counts: dict[str, int] = {}
        skill_counts: dict[str, int] = {}
        for r in sub:
            for d in r["audit"]["docs_opened"]:
                doc_counts[d] = doc_counts.get(d, 0) + 1
            for sk in r["audit"]["skills_invoked"]:
                skill_counts[sk] = skill_counts.get(sk, 0) + 1
        avg_cost = statistics.mean([r["audit"]["cost_usd"] for r in sub])
        avg_time = statistics.mean([r["audit"]["duration_s"] for r in sub])
        lines.append(f"### `{c}` (leaks: {total_leaks}, avg cost: ${avg_cost:.2f}, avg time: {avg_time:.1f}s)")
        lines.append(f"- Skills invoked: `{skill_counts or 'none'}`")
        lines.append(f"- Docs/rules opened (count out of {len(sub)} runs): `{dict(sorted(doc_counts.items(), key=lambda kv: (-kv[1], kv[0]))) or 'none'}`")

    report = "\n".join(lines) + "\n"
    (root / "scorecard.md").write_text(report)
    (root / "final_results.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(report)


def main() -> None:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("prepare")
    p1.add_argument("--apollo", required=True)
    p1.add_argument("--skills", required=True)
    p1.add_argument("--out", required=True)
    p2 = sub.add_parser("run")
    p2.add_argument("--root", required=True)
    p2.add_argument("--model", default="claude-opus-5-5")
    p2.add_argument("--effort", default="medium")
    p2.add_argument("--concurrency", type=int, default=6)
    p2.add_argument("--only", default="")
    p3 = sub.add_parser("score")
    p3.add_argument("--root", required=True)
    p4 = sub.add_parser("aggregate")
    p4.add_argument("--root", required=True)
    p4.add_argument("--judge-scores", required=True)
    args = p.parse_args()
    {"prepare": cmd_prepare, "run": cmd_run, "score": cmd_score, "aggregate": cmd_aggregate}[args.cmd](args)


if __name__ == "__main__":
    main()
