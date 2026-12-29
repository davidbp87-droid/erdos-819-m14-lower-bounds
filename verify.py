#!/usr/bin/env python3
"""Direct-definition verifier (stdlib only)."""
import json, math, sys
data = json.load(open("witnesses.json"))
def score(A, N):
    return len({a+b for i, a in enumerate(A) for b in A[i:] if a+b <= N})
ok = True
for w in data["witnesses"]:
    A, N = w["A"], w["N"]
    assert len(A) == math.isqrt(N) == 14, (N, len(A))
    assert len(set(A)) == 14 and all(1 <= a <= N for a in A), A
    s = score(A, N)
    print(f"N={N} |A|=14 score={s} claimed={w['score']}")
    ok &= (s == w["score"])
# monotonicity in N for fixed |A|=14 gives the plateau lower bounds
table = {}
for N in range(196, 225):
    table[N] = max(score(w["A"], N) for w in data["witnesses"] if max(w["A"]) <= N)
for N in range(196, 202): assert table[N] >= 100, (N, table[N])
for N in range(202, 222): assert table[N] >= 101, (N, table[N])
for N in range(222, 225): assert table[N] >= 102, (N, table[N])
print("plateau lower bounds 100/101/102 verified for N=196..224")
# negative controls: corrupted witnesses must not reach the claimed scores
bad = [3,5,6,11,18,27,41,45,73,82,89,94,95,96]
assert score(bad, 196) < 100, score(bad, 196)
assert score(data["witnesses"][0]["A"][:-1], 196) < 100
assert score(list(range(1, 15)), 196) < 100
print("negative controls rejected as expected")
print("ALL CHECKS PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
