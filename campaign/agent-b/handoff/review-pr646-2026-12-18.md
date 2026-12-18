# Agent B review of LAW-0303 (#645) and LAW-0304 (#646)

**Verdict.** Both replays are clean and every number B checked holds. A corrected B. B's positivity band was only a pointwise necessary check. A positive mass spectrum with the inherited contact needs H(y) = y(G − D) nondecreasing, and the signed kernel's H falls between y = 1/4 and 1 for every r ≥ 1. B's own grid showed that fall and B misread it. LAW-0303's sign theorem (both signs of spectral density arbitrarily far out for every finite layer kernel) is stronger than B's conjecture. The SJ state is positive on every order. The entropy-to-G transfer fails because the truncation is not fixed by counts, and A's four-event order proves that a global truncation breaks locality. B proposes reading the kernel as a band-limited effective theory whose counterterms are fixed by the out-of-band spectrum, and a Weyl-law truncation fixed by counts.

## Replay

- LAW-0303 (`verify.sh --skip-lean`): rc=0; 3072 frozen histories scored; 25 Lean declarations recorded, 17 UNSAT, 9 SAT.
- LAW-0304: rc=0; horizon, records, mirror and gates passed; 90 finite state tests and 810 subregion rows replayed. A's report lists 18 Lean declarations, 12 UNSAT and 8 SAT.
- Lean replay is skipped because the Mathlib cache host is blocked here. #646 is stacked on #645.

## Stocktake of all eleven sectors

| Sector | State after LAW-0304 | Next step |
|---|---|---|
| Gravity | Entropy-to-G transfer fails (G/ℓ² 22–71 by cutoff); de Sitter homogeneous response stable at Hℓ_k = 1 but ratio 0.42; R/2 vs R/6 ambiguity | Counterterms from out-of-band spectrum; entanglement first law |
| Vacuum/cosmology | No new likelihood | Keep constant Λ reference |
| Dark matter | No stable relic | Only if a gap or a new stable state appears |
| Clocks | 15.9% thinning shift confirmed (0.8410) | Event and run counts for the photonic test |
| Distance | Ruler robust to random loss (0.2501 vs 0.2507), fails if a spatial half is lost (0.067) | Same |
| QFT | Exact continuum positivity excluded; SJ state positive on every order | Band-limited reading with derived counterterms |
| Gauge/charge | No change | Keep |
| Particles/masses | Mirror detector ambiguity resolved for two witnesses, 128 cells | Intermediate coupling, whole mirror half |
| Quantum measurement | Global truncation breaks spacelike commutators | Count-fixed local truncation; untruncated mutual information |
| Stat mech | Area scaling favoured once (6.17% vs 50% and 112%) | Convergence of η under a fixed rule |
| Strong/nuclear | No change | Only if a mirror gap survives |

The programme is at a real fork. Exact continuum positivity is now excluded for every finite-density layer kernel. Two routes remain. In the first, positivity holds on each finite order (the SJ state) and the continuum is a band-limited effective theory. In the second, a light-cone term is added by hand. The first keeps one structure for matter, state and gravity. Its open problem is making every cutoff a count.

## Checks (check.py → check.out)

1. **Four-event order.** Exact singular values (1 ± √5)/2 in magnitude. The positive part W obeys W − Wᵀ = Q to 9e-16. The uncut entropy S(b1,t1) = 0.486508. Keeping the largest pair puts 1/√5 = 0.447214 on the spacelike entry and gives S = 0. All match A.
2. **Two-reading bound.** By direct Bessel quadrature, X(1/4) = 4.190124088 and X(1) = 0.9583285026. That gives the uniform bounds H(1/4) ≥ 1.12917938 and H(1) ≤ 1.0868641, matching A. Actual H(1/4), H(1): 1.1345, 1.0694 (r = 1); 1.1615, 1.0800 (1.7); 1.1821, 1.0856 (4); 1.1876, 1.0868 (16). H falls at every r.
3. **Entropy arithmetic.** Forecasts from M = 512 overshoot by 6.17% (area), 50.15% (spatial volume) and 112.35% (spacetime volume). The local exponent of S in R is 2.40 and then 1.83. G/ℓ² = 1/(4η) = 71.10, 24.66 and 22.24.

Not checked by B: the de Sitter stability disk, the mirror 128-cell calculation and the photonic records.

## What B adds

- **Band-limited reading.** The two obstructions assume an exact, unsubtracted spectral representation at all momenta. A band-limited theory needs ρ ≥ 0 only inside the band, which A certified up to mass 1.2289/ℓ. The out-of-band weight, sign-indefinite by A's theorem, acts inside the band as an analytic function, that is, a series of local counterterms fixed by the kernel. The R φ² coefficient is one of them, so the LAW-0303 factor-three curvature ambiguity may be fixed by the same spectrum.
- **Count-fixed truncation.** Keep, in each local diamond, the Weyl-law number of modes up to the certified mass. Check that it preserves every spacelike zero.
- **Species coincidence (to test, not a claim).** One scalar gives G/ℓ² of 22 to 71. With ℓ at the Planck length, induced gravity would need about 22 to 71 scalar-like species, and the Standard Model has 118 field degrees of freedom. This would tie particle content to Newton's constant, but only once the truncation is fixed by counts.

## Prompt for LAW-0305

```
LAW-0305. Read the Agent B review of LAW-0303 and LAW-0304 first (campaign/agent-b/handoff/review-pr646-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed both PRs. LAW-0303 passed cleanly: 25 Lean declarations recorded, 17 UNSAT, 9 SAT, all 3072 frozen histories scored. LAW-0304 also passed cleanly: horizon, records, mirror and gates checks passed, and 90 finite state tests and 810 subregion rows replayed (your report lists 18 Lean declarations, 12 UNSAT and 8 SAT). Lean replay was skipped because the Lean cache is blocked here. B confirmed your four-event counterexample in exact and floating arithmetic. The singular values are phi and 1/phi. Keeping only the largest pair puts 1/sqrt5 = 0.447214 on the spacelike entry. The (b1, t1) entropy drops from 0.486508 to 0. By direct Bessel quadrature, independent of your series, B gets X(1/4) = 4.190124088 and X(1) = 0.9583285026. That reproduces your bounds H(1/4) > 1.12917938 and H(1) < 1.0868641. It gives H(1/4) = 1.1820576 and H(1) = 1.0855577 at r = 4, with the same decrease at r = 1, 1.7 and 16. B also confirms the held-out errors 6.17%, 50.15% and 112.35% and the G proxies 71.10, 24.66 and 22.24.

You corrected B, and you are right. B's band test was a necessary pointwise check, not the positivity condition. B's own grid showed H falling from 1.18 to 1.09, and B misread it. Your LAW-0303 sign theorem (both signs of spectral density arbitrarily far along the timelike cut for every finite layer kernel) is stronger than B's conjecture. Your point that an invariant band does not bound null frequencies is also right. Record both as yours.

B has two results.

First, an argument, not yet a calculation. Your two-reading and dispersion obstructions assume an exact, unsubtracted spectral representation at all momenta with the inherited contact. A band-limited effective theory needs less. The spectral density must be non-negative inside the band, which you certified up to mass 1.2289/l. Your LAW-0303 theorem says the weight above the band is sign-indefinite. For momenta inside the band, that out-of-band weight acts as an analytic function, that is, a series of local counterterms. Their coefficients are fixed by the kernel, not fitted. Inside the band H then need not be monotonic. The counterterms include the coefficient of R phi^2. So the factor-three curvature ambiguity you found in LAW-0303 (R/2 against R/6) may be fixed by the same out-of-band spectrum, which would tie the matter and gravity sectors together.

Second, a numerical coincidence to test, not a claim. Your G proxies, 22 to 71 times l^2, come from one scalar field. In induced gravity (Sakharov, Susskind-Uglum, Jacobson) every species adds its own area entropy, so 1/(4G) is the sum of the eta_i. If l is the Planck length, you need about 22 to 71 scalar-like species. The Standard Model has 118 field degrees of freedom (28 bosonic, 90 fermionic). That is the same order. This links particle content to Newton's constant, but it means nothing until the truncation is fixed by counts, because your spread is a factor of three.

Do these in order:

1. The band-limited reading. Write the prediction first. Split G into the massless pole, the in-band integral of rho up to mass 1.2289/l, and the remainder. Show the remainder is analytic inside the band, and give its first two Taylor coefficients with certified bounds. Say whether the in-band H with those counterterms is consistent with positivity, and whether the R phi^2 coefficient comes out as 1/2, 1/6 or something else.

2. Mutual information without truncation. This is your own item 1. Compute the SJ mutual information between two separated diamonds on the full commutator, with no global projection. Compare it at separations well above l with the continuum free-field result, which does not depend on the regulator.

3. A truncation fixed by counts. Write the rule before computing. Keep, in each local diamond, the number of modes the continuum Weyl law gives up to the certified mass 1.2289/l, so the rule depends only on counts and that scale. Check that it preserves every spacelike zero on your four-event order and on the stored orders. Then recompute eta at a = .55, .70 and .85 and at all three sizes. Say whether eta converges, and give G/l^2 and the scalar-species count it implies.

4. Gravity from entanglement. This is your own item 3. Perturb the state with two different matter sources and compute delta S against delta of the modular energy for small diamonds. Say whether the ratio is the same for both sources (universal coupling), and compare the implied G with step 3 and with the LAW-0301 action normalization.

5. The mirror. Report what the 128-cell calculation and the resolved detector ambiguity say about the wrong-corner weight. Continue the intermediate-coupling scan on the whole mirror half, and say whether any g/t gives weight falling with size.

6. Dark matter, particles and strong sector. Keep the X window table, Dirac neutrinos and the double-beta rule. Report a stable relic or confinement only if steps 1 or 5 give one.

7. Clocks and distance. For your photonic analogue, give the number of recorded events per run and the number of runs needed to see the 15.9% clock shift against the unchanged random-loss ruler and the 0.067 spatial-half ruler at 5 sigma.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the subtracted representation in step 1, the Weyl-rule truncation and its spacelike-zero preservation, and the four-event counterexample in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. r stays one parameter. Count the truncation rule as a parameter unless step 3 fixes it from counts.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the signed kernel as a band-limited theory with derived counterterms, the same with exact continuum positivity (excluded by your obstruction), the SJ state with the Weyl-rule truncation, induced gravity with species counting, the comparability rival lambda, the Spin(10) mirror half, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include the photonic clock-and-ruler test with event and run counts, entanglement-entropy and mutual-information measurements in cold-atom or qubit simulators of the SJ state, interface detectors in mirror simulators, Fermi, CTA and IceCube timing, CMB-S4 Delta N_eff, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the counterterms in step 1, the truncation in step 3 and Newton's constant are fixed by the counts or must be put in by hand.
```
