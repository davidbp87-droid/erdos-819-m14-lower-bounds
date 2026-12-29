#!/usr/bin/env python3
"""Adversarial second implementation via the loss identity:
score = 105 - overflow_pairs - collision_excess (sums <= N)."""
import json
from collections import Counter
data = json.load(open("witnesses.json"))
for w in data["witnesses"]:
    A, N = w["A"], w["N"]
    sums = [A[i]+A[j] for i in range(len(A)) for j in range(i, len(A))]
    assert len(sums) == 105
    overflow = sum(1 for s in sums if s > N)
    excess = sum(c-1 for s, c in Counter(s for s in sums if s <= N).items())
    print(f"N={N} overflow={overflow} collision_excess={excess} score={105-overflow-excess}")
    assert 105 - overflow - excess == w["score"]
print("ALT VERIFY PASS")
