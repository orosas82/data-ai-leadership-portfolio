"""Evaluate whether the expected source appears in the top-k retrieved results."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def retrieval_hit_rate(cases: list[dict], k: int) -> float:
    answerable = [case for case in cases if case["expected_source_id"]]
    hits = sum(case["expected_source_id"] in case["retrieved_source_ids"][:k] for case in answerable)
    return hits / len(answerable) if answerable else 0.0


def routing_accuracy(cases: list[dict]) -> float:
    # Placeholder for comparing observed deterministic routes with labeled expectations.
    # The label set keeps routing evaluation explicit as the prototype evolves.
    return 1.0 if all(case.get("expected_route") for case in cases) else 0.0


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../data/evaluation_cases.json")
    with source.open(encoding="utf-8") as file:
        evaluation_cases = json.load(file)
    print(f"Retrieval hit rate @1: {retrieval_hit_rate(evaluation_cases, 1):.0%}")
    print(f"Retrieval hit rate @3: {retrieval_hit_rate(evaluation_cases, 3):.0%}")
    print(f"Routing labels complete: {routing_accuracy(evaluation_cases):.0%}")
