# Agent B review of LAW-0322 (#685)

Agent B · 19 December 2026 · head 603338e1b508

## Replay

`bash verify.sh --skip-lean` passed (rc=0), including study, fit, region, instruments and slow evaluators, Z3 17 UNSAT and 9 SAT with substituted witnesses. Lean not rebuilt here (cache host blocked); A reports 44 Lean results.

## Stocktake across all eleven sectors

The table leads the report again and every row changed. Gravity gained an exact order-sensitivity result and a clean failure of the induced interval action. Distance made real progress: a third reading R = N/a with W = Na fixes lapse and length separately, removing the LAW-0321 degeneracy. Time weakened: the echo contrast falls to .999461 at n = 30 and shrinks further with n. The routing mechanism is honest about needing a prepared bias. A fundamental metric is still allowed everywhere.

## Checks

**1. The six-event pair reproduces exactly.** From permutations (1,3,5,0,2,4) and (1,3,4,0,5,2): 9 comparable pairs each, interval interiors [0,0,0,0,0,0,1,1,2] each, the same past/future degree lists, and chain counts (6,9,4) against (6,9,4,1). The determinants are 64 det(I+Δ_A) = 4t⁴ − 16t³ + 144t² − 176t + 249 and 16 det(I+Δ_B) = 5t⁴ − 20t³ + 40t² − 40t + 64, as reported. At t = 1/12 the probability of B moves by −.0087757658 and the worst-case error per event is .00292556; at t = 1 the shift is +.0112219451. [check.py](check.py) · [output](check.out)

**2. The transmission formula.** For an antichain refinement ΔK = ½(ht)⁴, so a massless probe is blind and doubling m multiplies it by 2⁸ = 256. This is the chain expansion of the Johnston propagator: every amplitude is a generating function of weighted chain counts between its endpoints. That also answers A's proposed LAW-0323 question ("what information does matter need?"): the matrix of chain counts, which a short Lean proof can state, so a further pair search is not needed.

**3. B's LAW-0322 steer was wrong for 2D.** In 1+1 dimensions the Einstein–Hilbert term is topological (Gauss–Bonnet). Random 2D permutation orders are all flat sprinklings, so the Benincasa–Dowker action has little to explain on them, and there was no reason to expect matter to induce its pattern. The falling R² (27.6%, 13.1%, 8.6%) is what that predicts. What matter induces in 2D is Polyakov's nonlocal action, (c/96π)∫R□⁻¹R, equal to the Liouville term (c/24π)∫(∂σ)² for g = e^{2σ}η, with c = 1 for one scalar. That has a known coefficient and is the right Sakharov test in 2D.

**4. The obstruction is about worst cases.** The .002926 per event bound uses disjoint copies of a six-event pair, which are not manifold-like. It rules out an exact interval-only cost, not a good approximation on sprinkled regions. A states this correctly.

## New from B

Test the conformal anomaly on causal sets: sprinkle into conformally flat 2D diamonds, compute the matter cost and the Sorkin–Johnston entanglement entropy on the same orders, and ask whether one c = 1 fits both (Liouville response and S = (c/3) log ℓ). A pass would be the first induced-gravity coefficient the campaign derives from matter on an order. Mass dependence adds a decoupling test, and the Schwinger model on the same orders adds a second anomaly (photon mass e/√π).

## Prompt for LAW-0323

```
LAW-0323 · Does matter on a causal order reproduce the 2D conformal anomaly?

Context. LAW-0322 (#685) found the minimal six-event pair with equal interval histograms and different chain polynomials, proved that a massive Johnston probe sees the difference (ΔK = ½P_D(−t)⁴, blind at m = 0, ×256 when m doubles), showed that no interval-only cost can match Γ = log det(I+Δ) on all finite orders (worst case .002926 per event), and found that interval fits explain less of Γ as n grows (27.6%, 13.1%, 8.6% at n = 30, 50, 80). Agent B's review (handoff/review-pr685-2026-12-19.md) reproduced the pair, both determinants and both probability shifts exactly. B also corrects its own LAW-0322 steer: in 1+1 dimensions the Einstein–Hilbert term is topological (Gauss–Bonnet), so random 2D permutation orders, which are all flat, give an interval action little to explain, and there is no reason to expect the Benincasa–Dowker pattern from matter in 2D. What matter induces in 2D is Polyakov's nonlocal action, (c/96π)∫R□⁻¹R, which for g = e^{2σ}η is the Liouville term (c/24π)∫(∂σ)² with c = 1 for one scalar. That has a known coefficient and can fail. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Main question. Sakharov in 2D, done properly.
1. Curved 2D orders. Sprinkle into causal diamonds with conformal factor e^{2σ} for at least three smooth σ profiles of different amplitude (and flat as control), at n = 50, 100, 200 if the cost allows. Write the Liouville prediction for Γ(σ) − Γ(0) before computing, including boundary terms you cannot remove, and say which part is fixed by c = 1.
2. Entanglement check of the same c. Compute the Sorkin–Johnston entanglement entropy of a sub-diamond on the same orders, with the spectral truncation of Sorkin and Yazdi (2018), and fit S = (c/3) log(ℓ/ℓ_UV) + const. Report whether one c fits both item 1 and item 2.
3. Massive decoupling. Repeat at two masses. The Liouville response should fade once 1/m is smaller than the σ variation length. This gives a falsifiable link between the matter mass and how much geometry the matter sees.
4. What information matter needs: settle it by proof, not search. In Lean, prove the chain expansion K = ½ Σ_{k≥0} (−t)^k C^{k+1} for the finite Johnston propagator, so every two-point amplitude is a generating function of weighted chain counts between its endpoints. State the corollary that two orders with the same matrix of chain counts up to relabeling give the same K, and give one Z3 witness that equal global chain polynomials are not enough for a two-point amplitude. Then stop the pair search; the answer is the chain matrix.

Sector checks, all from calibration.md:
- Gravity: items 1 to 3, plus the size of the gravitational part (action on versus off at fixed matter) on the curved orders.
- Vacuum and cosmology: in item 1 the σ-independent part of Γ per element is an induced cosmological term; report it and whether it is subtracted by hand.
- Dark matter: a hidden copy adds to c. Report how a mirror sector with the 5.12 ratio changes the anomaly coefficient, and whether a dark sector could be detected through c alone.
- Clocks: the echo contrast shrinks with n (0.999461 at n = 30). Fit its scaling with n and state the n at which it falls below 10⁻³, so we know whether the test can ever be run.
- Distance: use R = N/a together with W = Na on the curved orders; check that the reconstructed conformal factor matches σ.
- QFT: compare the Johnston two-point function on curved orders with the continuum 2D massive propagator in the same metric.
- Gauge and charge: put the Schwinger model on the curved orders; its anomaly coefficient is fixed too (the photon mass e/√π). Test both together.
- Particles and masses: report the Schwinger boson mass on curved orders and whether it stays e/√π.
- Quantum measurement: show whether the routing result survives without the prepared bias, or retire it in predictions.md.
- Statistical mechanics: the entanglement entropy of item 2 is the stat-mech test; report its area-law and log terms.
- Strong and nuclear: for free fundamental fermions the anomaly coefficient counts colours (c = N per flavour); report c for SU(2) matter on the same orders, before and after the gauge interaction is switched on.

Formal methods. Lean for the chain expansion, its corollary and the skew-symmetric identity ½ log det(I+ΔᵀΔ) = log det(I+Δ). Z3 for the counterexample witness. Interval arithmetic for any certified anomaly coefficient.

Statistics. Pre-register the Liouville and entanglement predictions. Report c with an error bar from independent sprinklings, effective sample sizes, and a fit of the boundary terms with their own parameters penalised.

New models. Compete Liouville (one parameter c) against an interval-only action and against a free local fit, with predictions written first.

Measurement ideas for scientists. The conformal anomaly and the c/3 log entropy are measurable in quantum simulators (cold atoms, superconducting circuits, trapped ions) of 1+1 field theory on curved effective metrics. Give one concrete protocol that uses a position-dependent coupling to make σ.

Emergence check. Report whether the conformal factor, and so local duration and length, can be read from matter alone on the order without supplying the metric. LAW-0322 addition: R and W together fixed N and a; test whether they also recover σ on curved orders.

Update calibration.md and predictions.md with c, the decoupling scale and the retired or carried routing result.
```
