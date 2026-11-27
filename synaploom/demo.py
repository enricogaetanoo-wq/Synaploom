"""Synthetic data task with injected failure and alternate execution path."""
from .core import Capability, run


def capabilities(fail_preferred: bool = True) -> tuple[Capability, ...]:
    def preferred(d):
        if fail_preferred:
            raise RuntimeError("Injected outage")
        return sum(d["normalized"])

    def normalize(d):
        return tuple(int(x) for x in d["raw"])

    return (
        Capability("normalize", frozenset({"raw"}), "normalized", 1, normalize,
                   lambda v, d: v == tuple(map(int, d["raw"]))),
        Capability("preferred_aggregate", frozenset({"normalized"}), "total", 1, preferred,
                   lambda v, d: v == sum(d["normalized"])),
        Capability("split_records", frozenset({"normalized"}), "chunks", 2,
                   lambda d: tuple((x,) for x in d["normalized"]),
                   lambda v, d: tuple(x for chunk in v for x in chunk) == d["normalized"]),
        Capability("reduce_chunks", frozenset({"chunks"}), "total", 2,
                   lambda d: sum(sum(c) for c in d["chunks"]),
                   lambda v, d: v == sum(x for c in d["chunks"] for x in c)),
    )


def main() -> None:
    source = ("12", "7", "23")
    result = run({"raw": source}, "total", capabilities())
    if result.artifacts["total"] != sum(map(int, source)):
        raise RuntimeError("End-to-end verification failed")
    print("Synaploom | experimental deterministic recovery demo")
    for event in result.events:
        print(event)
    print(f"Total: {result.artifacts['total']} (verified against original input)")
    print(f"Attempted cost: {result.attempted_cost:g} synthetic units")
