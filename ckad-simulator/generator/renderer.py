"""Renders an assembled exam into a self-contained folder of files."""

from __future__ import annotations

import os
import shutil
import stat
from pathlib import Path
from typing import Dict

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from .models import Exam

_TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

# Output file name -> template name.
_FILE_TEMPLATES: Dict[str, str] = {
    "task.md": "task.md.j2",
    "setup.sh": "setup.sh.j2",
    "grader.sh": "grader.sh.j2",
    "solution.yaml": "solution.yaml.j2",
    "metadata.yaml": "metadata.yaml.j2",
}

_EXECUTABLE = {"setup.sh", "grader.sh"}


def _environment() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(_TEMPLATES_DIR)),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        trim_blocks=False,
        lstrip_blocks=False,
        # Use non-default comment delimiters so Bash parameter expansion such
        # as ${#ARR[@]} is not mistaken for a Jinja comment.
        comment_start_string="<%#",
        comment_end_string="#%>",
    )
    return env


def _make_executable(path: Path) -> None:
    mode = path.stat().st_mode
    path.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def render_exam(exam: Exam, out_dir: Path) -> Path:
    """Render every file for ``exam`` into ``out_dir/<exam_id>/``.

    Returns the path to the created exam directory.
    """

    env = _environment()
    exam_dir = Path(out_dir) / exam.exam_id
    exam_dir.mkdir(parents=True, exist_ok=True)

    for filename, template_name in _FILE_TEMPLATES.items():
        template = env.get_template(template_name)
        content = template.render(exam=exam)
        # Normalise to LF so the Bash scripts run cleanly under WSL/Git Bash.
        content = content.replace("\r\n", "\n")
        target = exam_dir / filename
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        if filename in _EXECUTABLE:
            _make_executable(target)

    # Each exam ships its own copy of the grader helpers so it is portable.
    lib_src = _TEMPLATES_DIR / "grader_lib.sh"
    lib_dst = exam_dir / "grader_lib.sh"
    shutil.copyfile(lib_src, lib_dst)
    with open(lib_dst, "r", encoding="utf-8") as fh:
        lib_content = fh.read().replace("\r\n", "\n")
    with open(lib_dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(lib_content)
    _make_executable(lib_dst)

    return exam_dir
