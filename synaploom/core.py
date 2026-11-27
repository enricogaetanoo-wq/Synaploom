"""Small deterministic experiment, not a general-purpose AI runtime."""
from dataclasses import dataclass
from collections.abc import Callable, Mapping
from heapq import heappop, heappush
from itertools import count
from math import isfinite
from types import MappingProxyType
from typing import Any


class ExecutionError(RuntimeError):
    pass


@dataclass(frozen=True)
class Capability:
    name: str
    requires: frozenset[str]
    produces: str
    cost: float
    execute: Callable[[Mapping[str, Any]], Any]
    verify: Callable[[Any, Mapping[str, Any]], bool]

    def __post_init__(self) -> None:
        if not self.name or not self.produces or not isfinite(self.cost) or self.cost <= 0:
            raise ValueError("Capability needs a name, output and positive finite cost")


@dataclass(frozen=True)
class RunResult:
    artifacts: dict[str, Any]
    events: tuple[str, ...]
    attempted_cost: float


def plan(available: frozenset[str], goal: str, capabilities: tuple[Capability, ...]) -> tuple[Capability, ...]:
    """Dijkstra search over available artifact types; bounded by a small registry."""
    serial = count()
    queue = [(0.0, next(serial), available, ())]
    best = {available: 0.0}
    while queue:
        cost, _, state, path = heappop(queue)
        if cost != best[state]:
            continue
        if goal in state:
            return path
        for cap in capabilities:
            if cap.produces in state or not cap.requires <= state:
                continue
            new = state | {cap.produces}
            new_cost = cost + cap.cost
            if new_cost < best.get(new, float("inf")):
                best[new] = new_cost
                heappush(queue, (new_cost, next(serial), new, path + (cap,)))
    raise ExecutionError(f"No feasible plan for {goal}")


def run(initial: Mapping[str, Any], goal: str, capabilities: tuple[Capability, ...], *, budget: float = 100.0) -> RunResult:
    """Execute and replan after a tool or verifier fails. Only pure demo functions are supported."""
    if len({c.name for c in capabilities}) != len(capabilities):
        raise ValueError("Capability names must be unique")
    if not isfinite(budget) or budget < 0:
        raise ValueError("Budget must be finite and non-negative")
    artifacts = dict(initial)
    excluded: set[str] = set()
    events: list[str] = []
    spent = 0.0
    while goal not in artifacts:
        remaining = tuple(c for c in capabilities if c.name not in excluded)
        path = plan(frozenset(artifacts), goal, remaining)
        if spent + sum(c.cost for c in path) > budget:
            raise ExecutionError("Remaining plan exceeds budget")
        for cap in path:
            spent += cap.cost
            # Only declared inputs are made available to the executor.
            inputs = MappingProxyType({k: artifacts[k] for k in cap.requires})
            try:
                value = cap.execute(inputs)
                if not cap.verify(value, inputs):
                    raise ValueError("Verification failed")
            except Exception as exc:
                excluded.add(cap.name)
                events.append(f"FAILED {cap.name}: {type(exc).__name__}; replanning")
                break
            artifacts[cap.produces] = value
            events.append(f"VERIFIED {cap.name} -> {cap.produces}")
    return RunResult(artifacts, tuple(events), spent)
