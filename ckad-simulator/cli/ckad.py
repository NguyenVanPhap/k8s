#!/usr/bin/env python3
"""CKAD Simulator command-line interface.

Examples:
    python cli/ckad.py generate --size full --count 3 --seed 1
    python cli/ckad.py list
    python cli/ckad.py clean --all
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

# Allow running both as a module and as a bare script.
_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from generator import builder, renderer  # noqa: E402
from generator.models import SIZE_PRESETS, ExamConfig  # noqa: E402

_DEFAULT_EXAMS_DIR = _REPO_ROOT / "exams"


def _cmd_generate(args: argparse.Namespace) -> int:
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    created = []
    for i in range(args.count):
        seed = args.seed + i
        config = ExamConfig(
            size=args.size,
            seed=seed,
            troubleshoot_ratio=args.ratio,
        )
        exam = builder.build_exam(config)
        exam_dir = renderer.render_exam(exam, out_dir)
        created.append((exam, exam_dir))
        print(
            f"Generated {exam.exam_id}: {len(exam.tasks)} tasks, "
            f"{exam.total_points} pts, ~{exam.total_minutes} min "
            f"({exam.troubleshoot_count} troubleshoot / {exam.create_count} create)"
            f"  -> {exam_dir}"
        )

    if not created:
        print("Nothing generated (count was 0).")
        return 0

    print(f"\nDone. {len(created)} exam(s) written under {out_dir}")
    print("Next: cd into an exam folder, then `bash setup.sh` and `bash grader.sh`.")
    return 0


def _cmd_list(args: argparse.Namespace) -> int:
    out_dir = Path(args.out).resolve()
    if not out_dir.exists():
        print(f"No exams directory at {out_dir}")
        return 0

    exams = sorted(p for p in out_dir.iterdir() if p.is_dir())
    if not exams:
        print(f"No exams found in {out_dir}")
        return 0

    print(f"Exams in {out_dir}:\n")
    for exam_path in exams:
        meta = exam_path / "metadata.yaml"
        marker = "ok" if (exam_path / "grader.sh").exists() else "incomplete"
        line = f"  - {exam_path.name}  [{marker}]"
        if meta.exists():
            time_line = next(
                (
                    ln.strip()
                    for ln in meta.read_text(encoding="utf-8").splitlines()
                    if ln.startswith("timeLimitMinutes:")
                ),
                "",
            )
            if time_line:
                line += f"  ({time_line})"
        print(line)
    return 0


def _cmd_clean(args: argparse.Namespace) -> int:
    out_dir = Path(args.out).resolve()
    if not out_dir.exists():
        print(f"Nothing to clean: {out_dir} does not exist")
        return 0

    if args.exam_id:
        targets = [out_dir / args.exam_id]
    elif args.all:
        targets = [p for p in out_dir.iterdir() if p.is_dir()]
    else:
        print("Specify --all or --exam-id <id> to choose what to remove.")
        return 1

    removed = 0
    for target in targets:
        if target.is_dir():
            shutil.rmtree(target)
            print(f"Removed {target}")
            removed += 1
        else:
            print(f"Skipped {target} (not found)")
    print(f"Removed {removed} exam folder(s).")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ckad",
        description="CKAD Simulator - generate and manage local CKAD practice exams.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    gen = sub.add_parser("generate", help="generate one or more exams")
    gen.add_argument(
        "--size",
        choices=sorted(SIZE_PRESETS.keys()),
        default="full",
        help="exam size preset (default: full)",
    )
    gen.add_argument(
        "--count", type=int, default=1, help="how many exams to generate (default: 1)"
    )
    gen.add_argument(
        "--seed",
        type=int,
        default=1,
        help="base RNG seed; exam N uses seed+N (default: 1)",
    )
    gen.add_argument(
        "--ratio",
        type=float,
        default=0.70,
        help="target troubleshooting ratio 0..1 (default: 0.70)",
    )
    gen.add_argument(
        "--out",
        default=str(_DEFAULT_EXAMS_DIR),
        help="output directory (default: ./exams)",
    )
    gen.set_defaults(func=_cmd_generate)

    lst = sub.add_parser("list", help="list generated exams")
    lst.add_argument("--out", default=str(_DEFAULT_EXAMS_DIR), help="exams directory")
    lst.set_defaults(func=_cmd_list)

    cln = sub.add_parser("clean", help="remove generated exams")
    cln.add_argument("--all", action="store_true", help="remove every generated exam")
    cln.add_argument("--exam-id", help="remove a single exam by id")
    cln.add_argument("--out", default=str(_DEFAULT_EXAMS_DIR), help="exams directory")
    cln.set_defaults(func=_cmd_clean)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
