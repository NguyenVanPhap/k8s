"""Curated lab definitions for the CKAD Skill Labs catalog."""

from __future__ import annotations

import importlib
from typing import List

from .model import Lab

# Progressive concept modules (each exposes LABS: list[Lab]).
_PROGRESSIVE_MODULES = [
    "pod",
    "deployment",
    "configmap",
    "secret",
    "service",
    "ingress",
    "readiness",
    "liveness",
    "startup",
    "multicontainer",
    "initcontainers",
    "jobs",
    "cronjobs",
    "pvc",
]

_TROUBLESHOOTING_MODULES = [
    "troubleshooting",
]


def all_labs() -> List[Lab]:
    labs: List[Lab] = []
    for name in _PROGRESSIVE_MODULES + _TROUBLESHOOTING_MODULES:
        module = importlib.import_module(f"labdefs.{name}")
        labs.extend(module.LABS)
    return labs
