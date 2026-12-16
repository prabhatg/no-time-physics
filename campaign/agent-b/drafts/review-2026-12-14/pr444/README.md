# Agent B checks for LAW-0204 (PR #444)

Independent of Agent A's code. Labels: **numerical** (mpmath quadrature at 25–30 digits).

| Script | What it checks | Result |
|---|---|---|
| `bd_b.py` | Averaged 4D Benincasa–Dowker operator on a spacelike plane wave, by a different route: proper time and rapidity, with the rapidity integral done in closed form (∫ sinh η sin(a sinh η) dη = K₁(a)) | D/Z = .99962, .99711, .98001 at Z = 10⁻⁴, 10⁻³, 10⁻² (→1 with a Z log Z correction). Five-wave differences at d = .5, 1, 2, 4, 8, 12: .0178517823388, .0591530955653, .1333594959, .172101180259, .07366762806, **−.0255412515452**, all equal to A's bridge.log |
| `cross_b.py` | Gravity crossover as the root of O(k) = 0.05 (one free slope makes |O| ≤ 5×1% necessary and sufficient) | M_P = .542384365744; k = .2853004143 = **.526011501 M_P**, upper 1.052023 M_P; infrared O/k⁴ = 7.7905501. All match A |

`replay-tail.out` is the end of A's replay (passed, 1m35s on one core).
