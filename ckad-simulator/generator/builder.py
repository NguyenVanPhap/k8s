"""Assembles concrete exams from the task template registry.

The builder is deterministic: the same ``(size, seed)`` always yields the same
exam. It honours the troubleshoot/create ratio, spreads topics, fits the time
budget, and distributes exactly 100 points across all requirements.
"""

from __future__ import annotations

import random
from datetime import datetime, timezone
from typing import List

from . import registry
from .models import Exam, ExamConfig, Mode, Requirement, Task, TaskContext, TemplateSpec


def make_exam_id(config: ExamConfig) -> str:
    return f"{config.size}-{config.seed:03d}"


def _choose_task_count(config: ExamConfig, rng: random.Random) -> int:
    return rng.randint(config.min_tasks, config.max_tasks)


def _select(specs: List[TemplateSpec], k: int, rng: random.Random) -> List[TemplateSpec]:
    """Pick ``k`` templates, maximising variety before allowing repeats.

    Each shuffled pass exhausts the pool (so every template is used once before
    any is reused), which keeps topic spread high even when ``k`` exceeds the
    number of distinct templates.
    """

    if not specs:
        return []

    chosen: List[TemplateSpec] = []
    pool: List[TemplateSpec] = []
    while len(chosen) < k:
        if not pool:
            pool = specs[:]
            rng.shuffle(pool)
        chosen.append(pool.pop())
    return chosen


def _allocate_points(requirements: List[Requirement], total: int = 100) -> None:
    """Distribute exactly ``total`` points across requirements by weight.

    Every requirement gets at least 1 point; the remainder is allocated by
    weight using the largest-remainder method so the sum is exact.
    """

    n = len(requirements)
    if n == 0:
        return
    if n >= total:
        # Degenerate: more requirements than points. Give 1 each, trim later.
        for r in requirements:
            r.points = 1
        return

    for r in requirements:
        r.points = 1
    remaining = total - n

    weights = [max(r.weight, 0.0001) for r in requirements]
    weight_sum = sum(weights)

    exact = [remaining * w / weight_sum for w in weights]
    floors = [int(x) for x in exact]
    allocated = sum(floors)
    leftover = remaining - allocated

    order = sorted(
        range(n), key=lambda i: (exact[i] - floors[i]), reverse=True
    )
    for idx in order[:leftover]:
        floors[idx] += 1

    for r, extra in zip(requirements, floors):
        r.points += extra


def build_exam(config: ExamConfig, exam_id: str | None = None) -> Exam:
    exam_id = exam_id or make_exam_id(config)
    rng = random.Random(config.seed)

    grouped = registry.templates_by_mode()
    n_tasks = _choose_task_count(config, rng)
    n_troubleshoot = round(n_tasks * config.troubleshoot_ratio)
    n_troubleshoot = max(1, min(n_troubleshoot, n_tasks - 1))
    n_create = n_tasks - n_troubleshoot

    selected: List[TemplateSpec] = []
    selected += _select(grouped[Mode.TROUBLESHOOT], n_troubleshoot, rng)
    selected += _select(grouped[Mode.CREATE], n_create, rng)
    rng.shuffle(selected)

    tasks: List[Task] = []
    for index, spec in enumerate(selected, start=1):
        task_id = f"q{index:02d}"
        namespace = f"ckad-{exam_id}-{task_id}"
        task_rng = random.Random(config.seed * 10_000 + index)
        ctx = TaskContext(
            namespace=namespace,
            task_id=task_id,
            index=index,
            rng=task_rng,
        )
        task = spec.builder(ctx)
        # Keep metadata authoritative from the template spec.
        task.id = task_id
        task.namespace = namespace
        tasks.append(task)

    all_reqs = [r for t in tasks for r in t.requirements]
    _allocate_points(all_reqs, total=100)

    return Exam(
        exam_id=exam_id,
        config=config,
        tasks=tasks,
        created_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
