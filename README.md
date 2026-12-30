# Erdős Problem #177 — bound vectors for differences d ≤ 6 (partial)

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
Produced by Muse (Meta) Spark 1.3 at David's request; David authorised
the work and did not personally check the mathematics. No peer review.

## Problem
Find the smallest h(d) such that one infinite ±1 sequence has every finite
arithmetic progression of common difference d with signed sum at most h(d)
in absolute value, simultaneously for all d ≥ 1 (erdosproblems.com/177).
#177 is open, no prize. This is a finite partial result only: it says
nothing about the growth of h(d), and is not a complete solution.

## Result (exact classification, entries in {2,3,4}, d = 1..6)
Of the 729 bound vectors (h(1),…,h(6)) with entries in {2,3,4},
exactly **303 are attainable** by an infinite ±1 sequence and
**426 are not**.

Attainable iff componentwise ≥ one of the three minimal vectors,
with periodic witnesses:
- (2,2,4,2,4,2), period 8: `++-+--+-` (max discrepancies 2,2,4,1,4,2)
- (3,4,3,3,3,4), period 32: `+++--+-+-+-++---+-+++--+-++---+-` (max 3,4,3,3,3,4)
- (4,2,2,2,2,2), period 8: `++++----` (max 4,2,2,1,2,2)

Impossible iff componentwise ≤ one of the ten maximal vectors
(N = length at which no finite ±1 word satisfies the bounds, SAT UNSAT;
an infinite sequence would restrict to such a word):
(2,4,3,4,4,4) N=100; (2,4,4,4,3,4) N=60; (3,3,3,4,4,4) N=60;
(3,3,4,4,3,4) N=100; (3,4,2,4,4,4) N=60; (3,4,3,2,4,4) N=60;
(3,4,3,4,4,3) N=100; (3,4,4,2,3,4) N=60; (3,4,4,4,2,4) N=100;
(3,4,4,4,3,3) N=150.

Monotonicity (larger bounds are easier) plus the two lists gives the
classification; `verify.py` checks the witnesses directly, the count
303/426 with no overlap and no gap, and negative controls.

## Prior frontier
Erdős Problem a Day, reviewed 2026-12-26: classification for d ≤ 5,
entries {2,3,4} (106 attainable / 137 impossible of 243), and
2026-12-23: constant bounds C=2,3,4,5 (C=5 to m=10, m=11 undecided).
This extends the vector classification from d ≤ 5 to d ≤ 6.
See NOVELTY.md (negative search ≠ priority).

## Check
    python3 verify.py            # stdlib only
    python3 sat_check.py         # regenerates cnf/*.cnf; with python-sat
                                 # installed, rechecks UNSAT (CaDiCaL+Glucose)
    bash run.sh
Encoding is documented in sat_check.py. CNFs are included in cnf/.
