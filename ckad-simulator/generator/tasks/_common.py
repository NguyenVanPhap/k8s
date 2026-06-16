"""Shared helpers for task templates.

Provides deterministic name pools, a YAML dedent/join helper, and small Bash
check-body builders so individual topic modules stay concise and consistent.
"""

from __future__ import annotations

import random
import textwrap
from typing import List

# DNS-1123 safe application names used to vary generated exams.
APP_NAMES: List[str] = [
    "billing",
    "catalog",
    "payments",
    "orders",
    "inventory",
    "gateway",
    "notifier",
    "reporting",
    "auth",
    "search",
    "ledger",
    "shipping",
    "checkout",
    "profile",
]

# Stable, widely-available images so labs work offline-ish and predictably.
WEB_IMAGES = ["nginx:1.27", "httpd:2.4"]
CACHE_IMAGE = "redis:7"
BUSYBOX = "busybox:1.36"


def pick_name(rng: random.Random) -> str:
    return rng.choice(APP_NAMES)


def pick_web_image(rng: random.Random) -> str:
    return rng.choice(WEB_IMAGES)


def dedent(text: str) -> str:
    """Strip common leading whitespace and surrounding blank lines."""

    return textwrap.dedent(text).strip("\n")


def yaml_join(*docs: str) -> str:
    """Join multiple YAML documents with ``---`` separators."""

    cleaned = [dedent(d) for d in docs if d and d.strip()]
    return "\n---\n".join(cleaned) + "\n"


# ---------------------------------------------------------------------------
# Bash check-body builders. Each returns the body of a function that runs in
# the grader with $NS set to the task namespace and grader_lib.sh sourced.
# Bodies must `return` 0 on pass, non-zero on fail.
# ---------------------------------------------------------------------------


def chk_resource_exists(kind: str, name: str) -> str:
    return dedent(
        f"""
        res_exists {kind} {name}
        """
    )


def chk_field_eq(kind: str, name: str, jsonpath: str, expected: str) -> str:
    return dedent(
        f"""
        field_eq {kind} {name} '{jsonpath}' '{expected}'
        """
    )


def chk_field_contains(kind: str, name: str, jsonpath: str, needle: str) -> str:
    return dedent(
        f"""
        field_contains {kind} {name} '{jsonpath}' '{needle}'
        """
    )


def chk_deploy_available(name: str) -> str:
    return dedent(
        f"""
        deploy_available {name}
        """
    )


def chk_pods_ready(selector: str) -> str:
    return dedent(
        f"""
        pods_ready_by_label '{selector}'
        """
    )
