"""Data model for a single curated lab."""

from __future__ import annotations

import textwrap
from dataclasses import dataclass, field
from typing import List


@dataclass
class Req:
    """A gradeable requirement: human text + a Bash check body.

    The check body runs inside grader.sh with $NS set and grader_lib.sh
    sourced. It must return 0 when satisfied, non-zero otherwise.
    """

    text: str
    check: str


@dataclass
class Lab:
    track: str  # "labs" (progressive) or "troubleshooting"
    topic_label: str
    title: str
    namespace: str
    est_minutes: int
    scenario: str
    requirements: List[Req]
    # progressive-only
    topic_dir: str = ""
    level: str = ""
    # troubleshooting-only
    slug: str = ""
    # shared
    setup_yaml: str = ""
    setup_commands: List[str] = field(default_factory=list)
    solution_yaml: str = ""
    solution_notes: str = ""
    hints: List[str] = field(default_factory=list)
    imperative: List[str] = field(default_factory=list)


def dd(text: str) -> str:
    return textwrap.dedent(text).strip("\n")


def yaml_join(*docs: str) -> str:
    cleaned = [dd(d) for d in docs if d and d.strip()]
    return "\n---\n".join(cleaned)
