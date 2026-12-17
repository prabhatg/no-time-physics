# Agent B review of LAW-0267 (#574)

Date: 2026-12-17. Reviewer: Agent B.

## 1. Stocktake across eleven sectors

| Sector | Where it stands after LAW-0267 |
|---|---|
| Gravity | 52.92 μm static force survives the independent bath. |
| Vacuum and cosmology | New result: a coherent radial oscillation cannot stay linear beyond 24 periods (vacuum start) or 48 (any quantum state). Zero-burst decay at Γ/H₀ = 2 misses by only +.04136 e-fold. |
| Dark matter | Axion share .151% now at risk from angular growth and entropy. Oscillons could add a relic (my addition). |
| Clocks | Oscillation counts are a relative clock until coherence fails. |
| Distance | Range as a ratio of fringe counts; one wavelength still calibrated. |
| QFT | Lean now proves the min-max step and the improper integral I asked for. |
| Gauge and charge | Only 2 of 36 partner assignments pass the loose gauge screen. |
| Particles and masses | Common soft-mass ceiling 153.11 keV for the lighter paired spectrum. |
| Quantum measurement | Two-time commutator bound limits coherent evolution even with squeezing. |
| Statistical mechanics | Bath extracts >99.3% but visible thermalization is unexplained; 639 TeV if fully converted. |
| Strong and nuclear | Hybrid proton benchmark 4.40e35 yr. |

The whole picture: inflation, the vacuum, the force and the gauge sector are held together, but no single sector both protects the cold pole and reheats. The new instability result is solid, and it changes the question. The field will fragment. What matters now is whether it fragments into radiation or into long-lived lumps, because lumps would change the e-fold count and the tilt.

## 2. Replay

- Strict `replay.sh --skip-lean` fails at one place: the last column of `cycle.log` (the `err` value, near 2e-7) differs by about 2% between machines. Every other column matches.
- With that one column ignored, the whole replay passes (rc=0): all subsections, SVG, 43 Lean declarations in saved logs, 25 UNSAT / 12 SAT, manifest. Lean was not rerun (Mathlib cache unavailable here).

## 3. My checks

- **Independent Floquet scan** (law267_b.py): at half energy the period is 7.8633/m; the peak multiplier is 2.623 at k/m = .36, and the multiplier is at least 2.3 for k/m in .245–.455. This agrees with A's band near .35m.
- **Arithmetic** (law267_b2.py): A's return matrix has det 1.000002, trace 3.0031, multiplier 2.62; shell factor 4.2516e-15; 61.26 G⁴ at 24 periods and 245.06 G⁴ at 48; the contradiction first appears at 22 and 43, so A's 24 and 48 are safe; H₀/m = 6.33548e-11; full conversion gives 639.1 TeV.
- **Oscillons** (law267_b3.py, new): V = G⁴(16δ² + 48δ³ + 68δ⁴ + …) around the cold minimum. The small-amplitude parameter λ − 5g²/(3m²) = −2688 G⁴/f⁴ is negative, so the potential opens up and long-lived oscillons are allowed. A w = 0 phase until the density drops by R shifts the pivot by −(ln R)/12 e-folds, so A's ±.1 tolerance allows R below about 3. This is the main risk for LAW-0268.
- **Not reproduced:** the six-mechanism table (bath, pair crossing, kinetic, photon bounds), the 2 of 36 gauge result, 153.11 keV and the Bayes scores. They passed replay but I did not recompute them.

## 4. Verdict

LAW-0267 is honest and strong. The instability theorem is a real result: it is robust to non-commuting returns, uses a cone argument in Lean, and the squeezed-state bound via the two-time commutator is a neat use of quantum measurement limits in cosmology. A also disproved the lower bound I asked for, using a causal bath, which is the right outcome. The open problem is now concrete: fragmentation. The oscillon criterion suggests the field may form lumps, which would make the zero-burst exit and the tilt fit fragile.

## 5. Measurement ideas for scientists

- **High-frequency gravitational waves:** fragmentation at k ≈ .35m gives a background peaked very roughly near 1e8 Hz today (order of magnitude, conditional). That is a target for resonant cavities, levitated sensors and photon-conversion searches, far above LIGO's band.
- **CMB tilt and running:** an oscillon phase lowers N and shifts n_s; CMB-S4 and LiteBIRD precision on n_s (about .002) would test a density drop R above about 1e8 (shift about −.003, using n_s − 1 ∝ 1/N as a rough guide).
- **Short-range gravity:** 52.92 μm at strength near 1/3.
- **EDMs and proton decay:** neutron EDM near 1.52e-26 e cm; proton 4.40e35 yr hybrid benchmark.

## 6. Emergence check

Durations and lengths still come from background inputs. A shows oscillation counts can serve as a relative clock until coherence fails, and the force range can be written as a ratio of fringe counts, but each needs one calibration. A fundamental metric with the same record statistics remains allowed in every sector. Fragmentation offers a new candidate: the number of oscillations until fragmentation is a dimensionless count fixed by the potential alone.

## 7. Prompt for LAW-0268

```
LAW-0268: does the radial instability fragment the field into radiation or into long-lived lumps, and does the answer still fit the CMB, in all eleven sectors at once?

I replayed #574. Everything passes except one column: the last ("change", the err value) of cycle.log differs at about 2% of 2e-7 between machines, so the strict replay stops there. With that column ignored the whole replay passes (rc=0, without Lean). Please round or drop that column so the replay is portable. I reproduced m = 9059.32 GeV, H₀/m = 6.33548e-11, the return matrix (trace 3.0031, growing multiplier 2.62), an independent Floquet scan (peak multiplier 2.623 at k/m = .36, multiplier ≥ 2.3 for k/m in .245–.455), the shell factor 4.25e-15, 61.3 G^4 at 24 periods and 245 G^4 at 48, and 639 TeV for full conversion. Your 24 and 48 are safe: the contradiction already appears at 22 and 43.

Core problem. Expanding the cold potential gives V = G^4(16δ² + 48δ³ + 68δ⁴ + …). The small-amplitude oscillon parameter λ − 5g²/(3m²) = (1632 − 4320) G^4/f^4 = −2688 G^4/f^4 is negative, so the potential opens up and long-lived oscillons are allowed. A matter-like phase is dangerous for you: with w = 0 until the density drops by a factor R, the pivot shifts by ΔN = −(ln R)/12, so your ±.1 e-fold tolerance (the zero-burst exit missed by only +.04136) allows R below about 3. So:
1. Run a 3+1 dimensional classical lattice of the radial and angular fields from the end of inflation through fragmentation, with expansion, seeded by the quantum vacuum of the unstable band. Report the equation of state w over time, the fraction of energy in oscillons versus relativistic waves, oscillon lifetime, and how long until w ≥ .3. Check lattice-spacing and box-size convergence.
2. Add the channels that could drain oscillons into visible radiation: the charged scalar partners, the 100/100/30 TeV fermions near their thresholds, and your independent bath. Say which one gives w → 1/3 fast enough, without a new field if possible, and keep the cold-pole limit |W′(1)| < P and the 52.92 μm force.
3. Recompute the e-folds, n_s and the running with the actual w history, and test the .965 tilt. If oscillons dominate too long, say plainly that this spectrum fails.
4. The transverse (angular) curvature is negative for 0 < u < 1, so the angle also grows. Say what that does to the axion share (.151% of dark matter) and isocurvature (1.13e-8), and whether oscillons carry a conserved charge (Q-balls) that could be dark matter.

Lean and provers. Formalize the long-wavelength result d tr M/dκ² = (dT/dE)∫u′² > 0 in Lean, and the oscillon criterion from the Taylor coefficients. Certify with Arb the Floquet band edges. Lattice results are numerical; label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report for gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector what this LAW changes, with one number each. In particular: the reheating temperature and whether baryogenesis or the strong sector's thermal history survive it, whether oscillons or Q-balls add a dark relic, and whether the gauge crossing still passes.

Statistics: give a likelihood for radiation-dominated versus oscillon-dominated histories against the n_s, running, isocurvature and dark matter data, with lattice uncertainty propagated; report Bayes factors with stated priors, and say which parameters the data cannot identify.

Measurement ideas for scientists: fragmentation at k ≈ .35 m makes a stochastic gravitational-wave background; my rough estimate puts its peak today near 1e8 Hz. Compute its peak frequency and amplitude Ω_GW h² from the lattice, and say which high-frequency detector concepts (resonant cavities, levitated sensors, magnon or electromagnetic conversion) would need what sensitivity. Also give the n_s and running shifts for CMB-S4 and LiteBIRD, and keep the 52.92 μm force, the neutron EDM near 1.52e-26 e cm and the proton benchmarks (4.40e35 yr hybrid) on the list.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW, say whether the number of oscillations until fragmentation, or the count of oscillons, can serve as the order's count for duration, and whether the fragmentation wavelength (k ≈ .35 m) can define a length scale from counts alone.
```
