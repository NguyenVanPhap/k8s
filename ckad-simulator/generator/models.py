"""Core data models for the CKAD Simulator generator.

These dataclasses describe everything needed to render a self-contained exam:
the tasks, their broken/reference manifests, and the gradeable requirements.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Dict, List, Optional


class Mode(str, Enum):
    """Whether a task asks the candidate to fix or to create resources."""

    TROUBLESHOOT = "troubleshoot"
    CREATE = "create"


class Topic(str, Enum):
    """CKAD object families covered by the simulator."""

    DEPLOYMENT = "Deployment"
    CONFIGMAP = "ConfigMap"
    SECRET = "Secret"
    SERVICE = "Service"
    INGRESS = "Ingress"
    PROBES = "Probes"
    JOBS = "Jobs"
    CRONJOBS = "CronJobs"
    MULTICONTAINER = "Multi-container Pods"
    PVC = "PVC"


@dataclass
class Requirement:
    """A single gradeable requirement within a task.

    ``weight`` is a relative importance used by the builder to distribute the
    exam's 100 points. ``points`` is the integer value assigned once the whole
    exam is known. ``check`` is the body of a Bash function: it must ``return``
    0 when the requirement is satisfied and non-zero otherwise. The grader
    template wraps it and the ``$NS`` variable plus the ``grader_lib.sh``
    helpers are available inside.
    """

    id: str
    text: str
    check: str
    weight: float = 1.0
    points: int = 0


@dataclass
class Task:
    """A fully-resolved exam task, ready to be rendered."""

    id: str
    topic: Topic
    mode: Mode
    title: str
    namespace: str
    est_minutes: int
    description_md: str
    requirements: List[Requirement]
    setup_yaml: str = ""
    setup_commands: List[str] = field(default_factory=list)
    solution_yaml: str = ""
    solution_notes: str = ""
    hints: List[str] = field(default_factory=list)

    @property
    def points(self) -> int:
        return sum(r.points for r in self.requirements)


@dataclass
class TaskContext:
    """Inputs handed to a task template so it can produce a concrete task.

    Templates should derive any random names/values from ``rng`` so generation
    stays deterministic for a given exam seed.
    """

    namespace: str
    task_id: str
    index: int
    rng: random.Random


# A task template is a function that turns a context into a concrete Task.
TaskBuilder = Callable[[TaskContext], Task]


@dataclass
class TemplateSpec:
    """Registry entry describing a single task template."""

    key: str
    topic: Topic
    mode: Mode
    est_minutes: int
    builder: TaskBuilder
    weight: float = 1.0


# Exam size presets: (target task count, target minutes).
SIZE_PRESETS: Dict[str, Dict[str, int]] = {
    "full": {"min_tasks": 15, "max_tasks": 17, "minutes": 120},
    "mini": {"min_tasks": 6, "max_tasks": 8, "minutes": 45},
}


@dataclass
class ExamConfig:
    """Knobs controlling how an exam is assembled."""

    size: str = "full"
    seed: int = 0
    troubleshoot_ratio: float = 0.70

    @property
    def min_tasks(self) -> int:
        return SIZE_PRESETS[self.size]["min_tasks"]

    @property
    def max_tasks(self) -> int:
        return SIZE_PRESETS[self.size]["max_tasks"]

    @property
    def target_minutes(self) -> int:
        return SIZE_PRESETS[self.size]["minutes"]


@dataclass
class Exam:
    """A complete, assembled exam."""

    exam_id: str
    config: ExamConfig
    tasks: List[Task] = field(default_factory=list)
    created_at: str = ""

    @property
    def total_points(self) -> int:
        return sum(t.points for t in self.tasks)

    @property
    def total_minutes(self) -> int:
        return sum(t.est_minutes for t in self.tasks)

    @property
    def troubleshoot_count(self) -> int:
        return sum(1 for t in self.tasks if t.mode is Mode.TROUBLESHOOT)

    @property
    def create_count(self) -> int:
        return sum(1 for t in self.tasks if t.mode is Mode.CREATE)

    def namespaces(self) -> List[str]:
        seen: List[str] = []
        for t in self.tasks:
            if t.namespace and t.namespace not in seen:
                seen.append(t.namespace)
        return seen


def make_requirement(
    rid: str, text: str, check: str, weight: float = 1.0
) -> Requirement:
    """Convenience constructor that trims the check body indentation."""

    return Requirement(id=rid, text=text, check=check.strip("\n"), weight=weight)
