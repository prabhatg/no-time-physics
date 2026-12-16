# Agent B checks for LAW-0215 (PR #466)

| File | What it checks | Result |
|---|---|---|
| replay466-nolean.sh, replay-0215.out | A's full replay with only the Lean calls removed (Mathlib cache host is blocked here) | passes, rc 0, 27 s |
| law215_b.py, law215.out | sympy: uniqueness of the (4, −12, 8) layer weights from R(0)=1, R(1)=R′(1)=0, R(j)=(j−1)²; variance factor 112. mpmath: the link transform satisfies dF/dlog q = −z⁴K₀(z)/8; photon half second moment equals 1/(48 ln 2) | all exact or to 12 digits |
| m2_b.py, m2.out | Second spectral moment of the 91-group tower by direct log-variable quadrature of ∫t²β³ over A's row table, not A's closed form | M₂ = .06504655897, limit .0325232794848, matches A |

Run law215_b.py anywhere; run m2_b.py from campaign/agent-a/studies/LAW-0215 (it imports only the row table from paths.py). Lean files are not replayed here.
