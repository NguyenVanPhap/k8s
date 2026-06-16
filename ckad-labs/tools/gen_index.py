#!/usr/bin/env python3
"""Generate the lab index table and inject it into README.md."""

from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(_ROOT / "tools"))

from labdefs import all_labs  # noqa: E402

MARKER = "<!-- LAB_INDEX -->"


def build_index() -> str:
    labs = all_labs()
    prog = [l for l in labs if l.track == "labs"]
    ts = [l for l in labs if l.track == "troubleshooting"]

    lines = ["## Lab index", ""]
    lines.append(f"Total: {len(labs)} labs ({len(prog)} progressive, {len(ts)} troubleshooting).")
    lines.append("")
    lines.append("### Progressive concept labs")
    lines.append("")
    lines.append("| Path | Topic | Level | Est. | Namespace |")
    lines.append("|------|-------|-------|------|-----------|")
    order = {"beginner": 0, "intermediate": 1, "advanced": 2}
    for lab in sorted(prog, key=lambda l: (l.topic_dir, order.get(l.level, 9))):
        path = f"labs/{lab.topic_dir}/{lab.level}/"
        lines.append(
            f"| [{path}]({path}) | {lab.topic_label} | {lab.level.capitalize()} | {lab.est_minutes}m | `{lab.namespace}` |"
        )
    lines.append("")
    lines.append("### Troubleshooting labs")
    lines.append("")
    lines.append("| Path | Focus | Est. | Namespace |")
    lines.append("|------|-------|------|-----------|")
    for lab in sorted(ts, key=lambda l: l.slug):
        path = f"troubleshooting/{lab.slug}/"
        lines.append(
            f"| [{path}]({path}) | {lab.topic_label} | {lab.est_minutes}m | `{lab.namespace}` |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    readme = _ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if MARKER not in text:
        print("Marker not found in README; appending.")
        text = text.rstrip() + "\n\n" + MARKER + "\n"
    head = text.split(MARKER)[0].rstrip()
    new = head + "\n\n" + build_index() + "\n" + MARKER + "\n"
    readme.write_text(new, encoding="utf-8", newline="\n")
    print("README index updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
