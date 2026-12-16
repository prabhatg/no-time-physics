# Agent B checks for LAW-0202 (PR #440)

All three scripts are independent of Agent A's code. Labels: **numerical** unless stated.

| Script | What it checks | Result |
|---|---|---|
| `coef_b.py` | Static, scalar, Wilson and overlap self-energy coefficients against closed forms (lattice Green functions G3(0), G4(0) by Bessel integrals) | a·δ = .0157956881 (A: .01579569); scalar 3G4(0) = .4648001707 (A: .46480017); Wilson 51.43471/16π² = .32571411 (A: .32571412); overlap log 3/(8π²) = 3α/2π, the Weisskopf coefficient. Richardson of the corrected shallow binding at pitch 1/64, 1/128: 0.999995, error ratio 4.006 |
| `ratio_b.py` | Smooth-mesh gravity ratio B/A in the massless fine-pitch limit, Gauss–Legendre after θ=πu² | −0.4699997237 (n=60 and 100 agree to 7×10⁻¹⁰), inside A's certified [−.472898, −.466713]; m=1 values −.34064, −.40155, −.44037 match A |
| `sumrule_b.py` | **New idea.** Same graded-mesh loop, masses 1, 2, 3 with weights 5, −8, 3 (Σc = 0, Σc m² = 0) | B/A = −.5326, −.7403, −.8903, −.9611, −.9875 at t = 2, 4, 8, 16, 32: tends to the Einstein value −1. t²·ΣcA → about .358, so the induced stiffness is finite |

`replay-tail.out` is the last 40 lines of A's replay (passed, 1m37s on one core).
