# Erdős Problem #819 — lower bounds in the m = 14 block (196 ≤ N ≤ 224)

**Outcome class: finite partial result only.** This is not a complete solution
of Erdős #819, not an emerald/diamond, and not prize-eligible (#819 carries
no prize). The asymptotic question f(N) ~ N/2 is untouched (and is reported
solved elsewhere in 2026 claims; nothing here bears on it).

Signed: David Balsa <davidbp87@gmail.com>. Publication consent: yes.
Disclosure: this work was done by Muse (Meta) Spark 1.3; David authorised
it but did not personally check the mathematics. No peer review.

## Statement

For N ≥ 1 let

  f(N) = max |(A + A) ∩ [1, N]|  over A ⊆ [1, N] with |A| = ⌊√N⌋,

pair sums a + b with a ≤ b (Erdős–Freud; OEIS A400702). For
196 ≤ N ≤ 224, ⌊√N⌋ = 14 and there are C(15,2) = 105 unordered pairs.

## Result (lower bounds by explicit witnesses)

- f(N) ≥ 100 for 196 ≤ N ≤ 201,
  witness at N = 196: A = {3,5,6,11,18,27,41,45,73,82,89,94,95,97}
  (100 distinct pair sums, all ≤ 196).
- f(N) ≥ 101 for 202 ≤ N ≤ 221,
  witness at N = 202: A = {3,5,8,9,16,26,38,54,69,78,88,95,96,101}
  (101 distinct pair sums, all ≤ 202).
- f(N) ≥ 102 for 222 ≤ N ≤ 224,
  witness at N = 222: A = {1,3,9,14,20,22,32,52,67,74,83,107,108,111}
  (102 distinct pair sums, all ≤ 222).

The plateau ranges follow because, for fixed |A| = 14, the score
|(A+A) ∩ [1,N]| is non-decreasing in N, and each witness already lies in
[1,196] ⊆ [1,N] for the whole block. No optimality is claimed: the exact
values f(196), …, f(224) remain open here. (Trivially f(N) ≤ 105; in fact
f(N) ≤ 104 in this block, since score 105 would force A Sidon with
2·max A ≤ N ≤ 224 and min A ≥ 1, i.e. span ≤ 111, contradicting the
optimal Golomb ruler length G(14) = 127. That upper bound is quoted, not
re-proved.)

## Prior state / novelty check (2026-12-29, before computing and again
## before publishing)

- OEIS A400702: b-file read in full, values through N = 150 (f(150) = 75).
- Erdős Problem a Day: exact values through N = 195 claimed and reviewed
  (f(169) = 87; f = 88 on 170..187; f = 89 on 188..195; submission
  pt49jq), building on R. R. Kawane's Zenodo records (exact through
  N = 168 and f(195) = 89; DataCite 10.5281/zenodo.24952590 and related).
- DataCite/Zenodo search for "Erdos 819 f(196)", "A400702": no record
  with values or lower bounds for N ≥ 196 located. Zenodo's own site/API
  returned 403 from this network, so Zenodo was searched via DataCite
  and web search only — a recorded gap.
- teorth/erdosproblems data: #819 open, no prize, OEIS A400702.
- Own repositories davidbp87-droid/erdos-*: no prior #819 repository.
- December 2026 claims located concern the asymptotic f(N) ~ N/2
  (Cinna Davis; Howe et al.; Discovery Lab Lean), not the m = 14 table.

A negative search is not a priority claim; the witnesses above are simply
the best lower bounds this search found and, as far as the sources above
show, the first published bounds for the m = 14 block.

## Method

Simulated annealing over 14-subsets of [1,N] maximising the number of
distinct pair sums ≤ N (`search819.c`, run with `nice -n 10`; multiple
seeds and warm starts across N). Heuristic search only — it proves the
lower bounds via the exhibited witnesses and proves nothing about
optimality. Exact determination (e.g. loss ≤ 4 at N = 196) was attempted
with branch-and-bound and CP-SAT pilots and not achieved; no exact value
is claimed.

## Verification

- `verify.py` (Python stdlib): recomputes each witness score directly
  from the definition, checks |A| = ⌊√N⌋ = 14 and A ⊆ [1,N], derives the
  plateau table for N = 196..224, and runs negative controls (corrupted
  witness, truncated witness, interval {1..14}) which must score < 100.
- `alt_verify.py`: independent second implementation via the loss
  identity score = 105 − overflow pairs − collision excess.
- Clean-copy test: the published tree was copied to a fresh directory and
  both verifiers run there (see `clean_copy.log`).
- `SHA256SUMS` covers the published files.

Reproduce:

    python3 verify.py
    python3 alt_verify.py
    gcc -O3 -march=native -o search819 search819.c -lm
    nice -n 10 ./search819 222 3000000 33   # heuristic; may find score 102
