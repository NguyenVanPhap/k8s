#!/usr/bin/env python3
"""One-time authoring/scaffolding tool for the CKAD Skill Labs.

This script materialises the *static* lab catalog. The curated content for
every lab lives in ``labdefs/`` as explicit data (no randomisation); running
this writes self-contained lab folders under ``ckad-labs/labs/`` and
``ckad-labs/troubleshooting/``. The labs are the product - this tool just
stamps them out consistently.

Usage:
    python tools/build_labs.py            # write all labs
    python tools/build_labs.py --clean    # remove generated lab folders
"""

from __future__ import annotations

import argparse
import shutil
import stat
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(_ROOT / "tools"))

from labdefs import all_labs  # noqa: E402
from labdefs.model import Lab  # noqa: E402

_LABS_DIR = _ROOT / "labs"
_TS_DIR = _ROOT / "troubleshooting"
_LIB = _ROOT / "lib" / "grader_lib.sh"


def _lab_dir(lab: Lab) -> Path:
    if lab.track == "troubleshooting":
        return _TS_DIR / lab.slug
    return _LABS_DIR / lab.topic_dir / lab.level


def _bash_dq(text: str) -> str:
    """Escape a string for safe interpolation inside a bash double-quoted literal.

    Backticks and $ would otherwise trigger command/variable substitution, and
    backticks are common in our requirement text (markdown code spans).
    """

    return (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("`", "\\`")
        .replace("$", "\\$")
    )


def _make_executable(path: Path) -> None:
    mode = path.stat().st_mode
    path.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def _write(path: Path, content: str, executable: bool = False) -> None:
    content = content.replace("\r\n", "\n")
    if not content.endswith("\n"):
        content += "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    if executable:
        _make_executable(path)


def render_task_md(lab: Lab) -> str:
    lines = []
    lines.append(f"# {lab.title}")
    lines.append("")
    lines.append("| Field | Value |")
    lines.append("|-------|-------|")
    lines.append(f"| Topic | {lab.topic_label} |")
    lines.append(f"| Track | {'Troubleshooting' if lab.track == 'troubleshooting' else 'Concept'} |")
    if lab.level:
        lines.append(f"| Level | {lab.level.capitalize()} |")
    lines.append(f"| Est. time | {lab.est_minutes} min |")
    lines.append(f"| Namespace | `{lab.namespace}` |")
    lines.append("")
    lines.append("## Scenario")
    lines.append("")
    lines.append(lab.scenario.strip())
    lines.append("")
    lines.append("## Setup")
    lines.append("")
    lines.append("```bash")
    lines.append("bash setup.sh")
    lines.append("```")
    lines.append("")
    lines.append("## Your tasks")
    lines.append("")
    for i, req in enumerate(lab.requirements, 1):
        lines.append(f"{i}. {req.text}")
    lines.append("")
    lines.append("## Grading")
    lines.append("")
    lines.append("```bash")
    lines.append("bash grader.sh")
    lines.append("```")
    lines.append("")
    lines.append(
        "The grader prints `[PASS]`/`[FAIL]` per requirement and a final "
        "`LAB RESULT`. All requirements must pass."
    )
    lines.append("")
    lines.append("When finished:")
    lines.append("")
    lines.append("```bash")
    lines.append("bash setup.sh --clean")
    lines.append("```")
    lines.append("")
    lines.append("Stuck? See [hints.md](./hints.md). Reference: [solution.yaml](./solution.yaml).")
    return "\n".join(lines)


def render_setup_sh(lab: Lab) -> str:
    lines = []
    lines.append("#!/usr/bin/env bash")
    lines.append(f"# setup.sh - {lab.title}")
    lines.append("# Auto-stamped from labdefs. Prepares the lab namespace.")
    lines.append("#   bash setup.sh           prepare the lab")
    lines.append("#   bash setup.sh --clean   remove the lab namespace")
    lines.append("set -euo pipefail")
    lines.append("")
    lines.append('if ! command -v kubectl >/dev/null 2>&1; then')
    lines.append('  echo "ERROR: kubectl not found in PATH" >&2; exit 2')
    lines.append("fi")
    lines.append('if ! kubectl cluster-info >/dev/null 2>&1; then')
    lines.append('  echo "ERROR: cannot reach a Kubernetes cluster" >&2; exit 2')
    lines.append("fi")
    lines.append("")
    lines.append(f'NS="{lab.namespace}"')
    lines.append("")
    lines.append('if [ "${1:-}" = "--clean" ]; then')
    lines.append('  echo "Cleaning up namespace $NS ..."')
    lines.append('  kubectl delete namespace "$NS" --ignore-not-found --wait=false')
    lines.append("  exit 0")
    lines.append("fi")
    lines.append("")
    lines.append(f'echo "Preparing lab: {lab.title}"')
    lines.append('kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"')
    if lab.setup_yaml:
        lines.append("")
        lines.append('echo ">> applying lab resources to $NS"')
        lines.append("kubectl apply -f - <<'CKAD_LAB_SETUP'")
        lines.append(lab.setup_yaml.strip())
        lines.append("CKAD_LAB_SETUP")
    for cmd in lab.setup_commands:
        lines.append(cmd)
    lines.append("")
    lines.append('echo')
    lines.append(f'echo "Ready. Read task.md, then solve in namespace: $NS"')
    if lab.track == "troubleshooting":
        lines.append('echo "Something here is broken on purpose - diagnose and fix it."')
    return "\n".join(lines)


def render_grader_sh(lab: Lab) -> str:
    lines = []
    lines.append("#!/usr/bin/env bash")
    lines.append(f"# grader.sh - {lab.title}")
    lines.append("# Auto-stamped from labdefs. Scores the lab PASS/FAIL.")
    lines.append("set -u")
    lines.append("")
    lines.append('SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"')
    lines.append("# shellcheck source=grader_lib.sh")
    lines.append('source "$SCRIPT_DIR/grader_lib.sh"')
    lines.append("")
    lines.append("require_kubectl")
    lines.append(f'NS="{lab.namespace}"')
    lines.append("")
    lines.append(f'printf "${{C_BOLD}}Grading: {lab.title}${{C_RST}}\\n"')
    lines.append(f'section "{lab.topic_label} [ns: {lab.namespace}]"')
    lines.append("")
    for i, req in enumerate(lab.requirements, 1):
        fn = f"check_r{i}"
        lines.append(f"{fn}() {{")
        for body_line in req.check.strip("\n").split("\n"):
            lines.append(f"  {body_line}")
        lines.append("}")
        label = _bash_dq(req.text)
        lines.append(f'grade "{label}" {fn}')
    lines.append("")
    lines.append("lab_summary")
    return "\n".join(lines)


def render_solution_yaml(lab: Lab) -> str:
    lines = []
    lines.append(f"# Reference solution - {lab.title}")
    lines.append(f"# Namespace: {lab.namespace}")
    if lab.solution_notes:
        lines.append(f"# Note: {lab.solution_notes}")
    lines.append("# Apply with: kubectl apply -f solution.yaml")
    if lab.imperative:
        lines.append("#")
        lines.append("# Imperative alternative(s):")
        for cmd in lab.imperative:
            lines.append(f"#   {cmd}")
    lines.append("---")
    lines.append(f"apiVersion: v1")
    lines.append("kind: Namespace")
    lines.append("metadata:")
    lines.append(f"  name: {lab.namespace}")
    if lab.solution_yaml:
        lines.append("---")
        lines.append(lab.solution_yaml.strip())
    return "\n".join(lines)


def render_hints_md(lab: Lab) -> str:
    lines = []
    lines.append(f"# Hints - {lab.title}")
    lines.append("")
    lines.append("Reveal hints one at a time. Try the previous hint before the next.")
    lines.append("")
    for i, hint in enumerate(lab.hints, 1):
        lines.append(f"<details><summary>Hint {i}</summary>")
        lines.append("")
        lines.append(hint.strip())
        lines.append("")
        lines.append("</details>")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("Full reference: [solution.yaml](./solution.yaml)")
    return "\n".join(lines)


def write_lab(lab: Lab) -> Path:
    d = _lab_dir(lab)
    d.mkdir(parents=True, exist_ok=True)
    _write(d / "task.md", render_task_md(lab))
    _write(d / "setup.sh", render_setup_sh(lab), executable=True)
    _write(d / "grader.sh", render_grader_sh(lab), executable=True)
    _write(d / "solution.yaml", render_solution_yaml(lab))
    _write(d / "hints.md", render_hints_md(lab))
    # Self-contained: copy the shared grader library into the lab folder.
    lib_text = _LIB.read_text(encoding="utf-8")
    _write(d / "grader_lib.sh", lib_text, executable=True)
    return d


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build the CKAD Skill Labs catalog.")
    parser.add_argument("--clean", action="store_true", help="remove generated lab folders")
    args = parser.parse_args(argv)

    if args.clean:
        for d in (_LABS_DIR, _TS_DIR):
            if d.exists():
                shutil.rmtree(d)
                print(f"Removed {d}")
        return 0

    labs = all_labs()
    # Validate uniqueness of namespaces and paths.
    seen_ns = {}
    for lab in labs:
        if lab.namespace in seen_ns:
            raise SystemExit(
                f"Duplicate namespace {lab.namespace}: {lab.title} vs {seen_ns[lab.namespace]}"
            )
        seen_ns[lab.namespace] = lab.title

    prog = sum(1 for l in labs if l.track == "labs")
    ts = sum(1 for l in labs if l.track == "troubleshooting")
    for lab in labs:
        write_lab(lab)
    print(f"Wrote {len(labs)} labs ({prog} progressive, {ts} troubleshooting).")
    print(f"  -> {_LABS_DIR}")
    print(f"  -> {_TS_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
