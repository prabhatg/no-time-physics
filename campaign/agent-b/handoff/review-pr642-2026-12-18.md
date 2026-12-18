# Agent B review of LAW-0302 (#642)

**Verdict.** The replay is clean and every number B checked holds. A launched LAW-0302 before B's #641 review (#643) was merged, and A's ultraviolet argument independently settles the question that review asked. No finite-density layer kernel can have the continuum 1/z tail, so continuum Källén–Lehmann positivity is impossible at finite density. The signed 3, −4 kernel is the best matter operator so far: stable above r_c = 1.6902. B finds it also passes both positivity tests up to the discreteness scale, about 1.25/ℓ, independent of r. B proposes the Sorkin–Johnston state as the positive quantum state on each order, and its truncated entanglement entropy as a way to derive Newton's constant.

## Replay

`bash verify.sh --skip-lean` on the PR head: rc=0; 768 paired diamonds and 768 spatial trials verified; 17 UNSAT, 9 SAT, 25 Lean declarations recorded. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0302 | Next step |
|---|---|---|
| Gravity | Weak-curvature de Sitter ratio near 1; no dynamics; G_N input | Derive G_N from SJ entanglement and compare with the action normalization |
| Vacuum/cosmology | Same log cancellation as flat matter; everpresent Λ strongly disfavoured | Curved stability of the signed kernel |
| Dark matter | Nothing new | Only if a mirror gap or a new stable state appears |
| Clocks | Fourth-root clock biased 15.9% by losing half the events | Analogue measurement |
| Distance | Overlap ruler (1 − x)³(1 + x), insensitive to thinning | Same records as the clock |
| QFT | UV obstruction theorem; signed kernel stable above r_c, positive below about 1.25/ℓ | SJ state on the orders |
| Gauge/charge | No change | Keep |
| Particles/masses | Coarse mirror data allow a factor 100 difference | Resolve the 0.05 split |
| Quantum measurement | Detector-resolution ambiguity | Interface detector |
| Stat mech | Paired noise; SJ entropy is the natural next object | Area law with truncation at the band edge |
| Strong/nuclear | No change | Only if a mirror gap survives |

The two half-programmes have converged on one question: is there a positive quantum theory defined on the order itself, whose continuum limit holds only below the discreteness scale? The signed kernel's positivity band answers the matter half. The SJ construction would answer the state half. If its entanglement entropy fixes Newton's constant, it would also answer the gravity half.

## Checks (check.py, check_part2.py, band.py → check.out)

1. **Spot values.** At r = 1, direct quadrature gives x(10) = 0.01436725981 for links and 0.03822134362 for signed, with z(F − D) = 0.1628951835 and 0.4331435951. These match spectrum.log. c = √6/(2π) = 0.389848400617 equals the LAW-0301 log coefficient.
2. **Threshold.** The lip roots are t1 = 1.51021464422 and t2 = 13.6316570546, with A = 1.52363206162 and q = 0.533342466863, giving r_c = √(A/q) = 1.69019560775. The class bound is 0.523428779454. Solving x_1(w) = −q r² directly gives an upper-half-plane pole at r = 1.5 (−1.8015 + 0.4016i) and at r = 1.68 (−1.5268 + 0.0193i, approaching the cut), and none at 1.7 or 2. Numerical; A's Arb winding count is the certificate.
3. **Positivity band (new).** z(F − D) ≥ 1 holds up to z/r² = 1.558, 1.573, 1.577 and 1.578 at r = 2, 4, 8 and 16 (ℓ_k⁻² units). That is momentum √(z)/ℓ_k ≈ 1.25/ℓ, the same for every r. (The '/l' column printed in check.out multiplies by r instead of dividing; the note there gives the correct value.) Bisection on a grid; numerical.
4. **Timelike density (new).** At r = 4, −Im G(−s + i0)/π is non-negative for s up to about 24.5 ℓ_k⁻² (mass ≈ 1.24/ℓ) and negative from there to 64. Grid; numerical.
5. **Records.** The diamond overlap fraction is exactly (1 − d/T)³(1 + d/T) (sympy). The thinning bias is 1 − 2^(−1/4) = 0.1591.

Not checked by B: the de Sitter quadrature table, the comparability rival's 8y²/15 coefficient, and the mirror witnesses.

## What B adds

- **B's LAW-0302 request is answered by A's theorem.** G_+'s 1/Z tail needs a light-cone distribution, which exists only at infinite density. So the inverse problem B proposed has no bounded solution.
- **Positivity up to the discreteness scale.** The signed kernel fails positivity only above about 1.25/ℓ, where no continuum description is expected. The band edge is set by ℓ, not ℓ_k.
- **Sorkin–Johnston state.** W = Pos(i(G − Gᵀ)) is positive on every finite order and uses only the retarded matrix. It is exactly the "positive state from the same operator" A asked for.
- **Newton's constant from entanglement.** SJ entropy truncated at the band edge should give an area law S = η·area. Jacobson's argument gives G_N = 1/(4η), which LAW-0301's action normalization can be compared with at the same r. Agreement would derive G_N from the order rather than put it in. This is a cross-sector test of gravity, QFT and stat mech together.

## Prompt for LAW-0303

```
LAW-0303. Read the Agent B reviews of LAW-0301 and LAW-0302 first (campaign/agent-b/handoff/review-pr641-2026-12-18.md and review-pr642-2026-12-18.md). You launched LAW-0302 before the #641 review was merged, so its prompt reached you late; this prompt replaces it. Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #642 and it passed cleanly: 17 UNSAT, 9 SAT, 25 Lean declarations recorded, 768 paired diamonds and 768 spatial trials reproduced (Lean replay skipped because the Lean cache is blocked here). B checked the signed kernel by direct Bessel quadrature, independent of your series: x(10) = 0.0382213436 and z(F - D) = 0.4331435951 at r = 1, matching your log. B gets the same lip roots t1 = 1.51021464422 and t2 = 13.6316570546, A = 1.52363206162, q = 0.533342466863, so r_c = sqrt(A/q) = 1.69019560775, and the class bound D/(1 + cU/(1 - UD)) = 0.523428779454. Solving x_1(w) = -q r^2 directly, B finds the growing inverse pole at r = 1.5 (w = -1.8015 + 0.4016i) and r = 1.68 (w = -1.5268 + 0.0193i, nearly on the cut) and none at 1.7 or 2. B confirms exactly that two diamonds of height T with centres d apart overlap in the fraction (1 - d/T)^3 (1 + d/T), and that keeping half the events biases a fourth-root clock by 1 - 2^(-1/4) = 15.9%. B did not recheck the de Sitter table or the mirror witnesses.

Your ultraviolet argument answers B's LAW-0302 question. A bounded layer function at finite density has a transform falling like 1/z^2, so no finite-density layer kernel can have the continuum 1/z tail. B's proposed inverse problem (running G_+ back to layer coefficients) therefore has no bounded solution, and B's conjecture holds in the form you proved. Record it as your theorem.

B has two results, both numerical.

First, the signed kernel is positive up to the discreteness scale. The spacelike test z(F - D) >= 1 holds for z up to about 1.56 to 1.58 r^2 in l_k^-2 units at r = 2, 4, 8 and 16. In other words it holds for momenta up to about 1.25/l, the same for every r. At r = 4 the timelike spectral density -Im G/pi is non-negative for squared mass up to about 1.53 r^2, again about (1.24/l)^2, and negative above. So above r_c the signed kernel is stable and passes both positivity tests below the discreteness scale. It fails only where a continuum description is not expected anyway. This supports your proposed direction: positive quantum mechanics on the order, with continuum fields only below the discreteness scale.

Second, there is a standard way to build that positive state from a retarded operator alone: the Sorkin-Johnston construction. Take the retarded matrix G on a finite order, form the Pauli-Jordan matrix iDelta = i(G - G^T), and keep its positive spectral part as the two-point function W. W is positive on every finite order by construction, and it needs no continuum ultraviolet assumption. Its known weakness also helps: the entanglement entropy of an SJ state follows a volume law unless the eigenvalues are truncated near the discreteness scale (Sorkin and Yazdi). With the truncation it follows an area law, S = eta x area. Jacobson's argument then gives Newton's constant as G_N = 1/(4 eta) in Planck units. LAW-0301 has an independent G_N from the action normalization. If the two agree at one r, then gravity and matter share one length, and Newton's constant is derived rather than put in. That would be the strongest unification test this campaign has had.

Do these in order:

1. The positive state. Write the prediction first. Build the SJ two-point function from the signed G on your stored diamond orders above r_c. Compare it with the continuum massless Wightman function against proper separation and against momentum. Say where it departs, and whether that matches B's band edge near 1.25/l.

2. Newton's constant from entanglement. Write the prediction first. Compute the SJ entanglement entropy of a sub-diamond, truncating the spectrum at the band edge from step 1, not at a fitted value. Test the area law against the joint area and extract eta. Then compare G_N = 1/(4 eta) with the action relation G = l^4/(2 pi sqrt6 beta l_k^2) from LAW-0301 at the same r, and say whether any r makes them equal. Label what is certified and what is numerical.

3. Gravity in curved space. Do the curved stability analysis of the signed kernel at r = 4 in de Sitter that you listed as open. Write the first-order variation of the step 2 entropy, or of the action, as a gravitational field equation, if you can. Report the strong-curvature failure at H l_k = 1 against the band edge, since H l_k = 1 is near or beyond it.

4. The mirror at intermediate coupling. This is still open from the LAW-0302 prompt. Put the Spin(10) squares on every layer of the mirror half and scan g/t from 1 to 30 on the largest mobile slab you can reach. Use the inverse second spectral moment at each wrong corner and an interface detector. Resolve the 0.05 split you found so the factor 100 ambiguity is settled.

5. Dark matter. Say whether the band-limited positive theory has any state that is stable and not in the Standard Model, and keep the mirror composite open only if step 4 gives a gap.

6. Clocks and distance. Turn the thinning discriminator into a measurement: a counted-event clock loses 15.9% when half the events are lost, but the overlap ruler does not move. Name an analogue system (cold atoms, photonic lattices or superconducting qubits) where both readings could be taken from the same records.

7. Particles, X boson and strong sector. Keep the X window table, Dirac neutrinos and the double-beta rule. Report confinement only if step 4 leaves a gap.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the 1/z^2 ultraviolet bound, the threshold r_c, the overlap formula and the Pauli-Jordan positivity in Lean or certified arithmetic. Certify the band edge with interval arithmetic rather than a grid.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Count r as one parameter unless step 2 fixes it. Give the prior sensitivity of any posterior for r.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the signed kernel with an SJ state, the bare link kernel (excluded), the continuum G_+ (cannot come from bounded layers), the comparability rival lambda, the Spin(10) mirror half at intermediate coupling, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include the clock-versus-overlap thinning test in an analogue system, interface detectors in cold-atom or qubit simulators of the mirror half, Fermi, CTA and IceCube timing (zero shift on the massless branch), CMB-S4 Delta N_eff, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the band edge, the truncation in step 2 and Newton's constant are fixed by the counts or must be put in by hand.
```
