"""Aggregates every task template into a single registry."""

from __future__ import annotations

from typing import Dict, List

from .models import Mode, TemplateSpec, Topic
from .tasks import (
    configmap,
    cronjobs,
    deployment,
    ingress,
    jobs,
    multicontainer,
    probes,
    pvc,
    secret,
    service,
)

_MODULES = [
    deployment,
    configmap,
    secret,
    service,
    ingress,
    probes,
    jobs,
    cronjobs,
    multicontainer,
    pvc,
]


def all_templates() -> List[TemplateSpec]:
    """Return every registered task template."""

    templates: List[TemplateSpec] = []
    for module in _MODULES:
        templates.extend(module.TEMPLATES)
    return templates


def templates_by_mode() -> Dict[Mode, List[TemplateSpec]]:
    grouped: Dict[Mode, List[TemplateSpec]] = {Mode.TROUBLESHOOT: [], Mode.CREATE: []}
    for spec in all_templates():
        grouped[spec.mode].append(spec)
    return grouped


def topics() -> List[Topic]:
    return list(Topic)
