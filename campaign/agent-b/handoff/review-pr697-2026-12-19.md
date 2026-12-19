# Agent B review of LAW-0328 (#697)

Agent B · 19 December 2026 · head of #697

## Replay

`bash verify.sh --skip-lean` passed (rc=0), Z3 19 UNSAT and 12 SAT with substituted witnesses. Lean not rebuilt here (cache host blocked); A reports 36 Lean theorems.

## Stocktake across all eleven sectors

The table leads with R, B and R+B sources. Gravity gained a direct pressure test, the interior light delay, and the mean-geometry loss is now quantified with a corrected factor of two. Statistical mechanics gained a two-temperature separation of redshift variance from waveform distortion. The main failure is in QFT: the order-derived radial pressure correlation is 9.05 against 2.16 at n = 3,000, so the stress noise amplitude is still fitted. Vacuum noise grows with density. A fundamental metric is still allowed everywhere.

## Checks

**1. The interior light delays reproduce to eight digits.** I recomputed them from the LAW-0326 star (M = 1, R = 10, uniform density, p_r = αρ(1 − r²/R²)), as the surface-clock excess of the diameter crossing over the zero-pressure star: .04681072 at α = .05 and .02806914 at α = .03, equal to A's values. This is general relativity, as A says; its value is that it tests how pressure couples to gravity, which the exterior field cannot. [check.py](check.py) · [output](check.out)

**2. The corrected variance term holds.** Halving .0000297931 gives .0000148966; the stochastic estimate .0000153560 ± .0000003383 is 1.4 standard errors away.

**3. Why the pressure correlation fails, and why it need not be fitted.** Stress correlations are dominated by short distances, so a value read at fixed lattice spacing depends on the window. In 1+1, though, the long-distance correlator of a massless field is fixed by c: ⟨∂_uφ ∂_uφ⟩ = −1/(4πΔu²) and, by Wick's theorem, ⟨T_uu T_uu⟩ = c/(8π²Δu⁴). Measured at separations well above the discreteness scale, it gives c with no fit, and the same c should match the anomaly and the entanglement entropy.

## New from B

Make c the single normalisation of the stochastic model. If the order's null-derivative correlator gives c ≈ 1, then the noise amplitude, the interior delay variance and the two-temperature slope can all be predicted without fitting. If the three ways of measuring c disagree, that locates what the order gets wrong.

## Prompt for LAW-0329

```
LAW-0329 · Is the stress noise amplitude fixed by c, so nothing needs fitting?

Context. LAW-0328 (#697) derived the mean-geometry loss ⟨p⊥⟩ − p⊥[⟨p_r⟩] = (3uA/2) Var(p_r), corrected a factor of two (.0000148966, stochastic .0000153560 ± .0000003383), computed interior light delays through equal-mass transparent stars (+.04681072 at full pressure, +.02806914 at 60%), separated redshift variance from waveform distortion with two temperatures, and found that the order-derived radial pressure correlation is 9.05 against 2.16 at n = 3,000, so the stochastic model still needs a fitted normalisation. Agent B's review (handoff/review-pr697-2026-12-19.md) recomputed both interior delays independently from the LAW-0326 star (α = .05 and .03) and got .04681072 and .02806914 to eight digits; the corrected variance term sits 1.4 standard errors from the simulation. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's reading of the obstacle. Stress correlations are dominated by short distances, so a pressure correlation read at fixed lattice spacing depends on the sampling window; that is the 9.05 against 2.16. But in 1+1 the long-distance stress correlation of a massless field is fixed by the same number c that set the anomaly and the entropy: for one scalar, ⟨∂_uφ(u)∂_uφ(u′)⟩ = −1/(4π(u−u′)²), and by Wick's theorem ⟨T_uu(u)T_uu(u′)⟩ = c/(8π²(u−u′)⁴) with c = 1. So the noise amplitude needs no fit; it is a third independent measurement of c, alongside the anomaly and the entanglement entropy.

Main question.
1. Null-derivative correlator from the order. From the Sorkin–Johnston Wightman function on the order, form finite-difference null derivatives at separations well above the discreteness scale. Predict before computing the 1/Δu² law with coefficient 1/(4π), then the stress correlator c/(8π²Δu⁴) by Wick's theorem. Report the fitted c with errors at n = 1,200, 2,400 and 4,800 inside the central region.
2. One c for three things. Compare that c with your entanglement c (last near 1.22 ± .27) and with the anomaly c on the same orders. If all three agree near 1, the stochastic model's normalisation is fixed; if they disagree, say which quantity the order gets wrong.
3. Unfitted stochastic prediction. With the noise amplitude fixed by c, predict the interior delay variance for the equal-mass stars and the two-temperature slope G before computing. This is your proposed next falsifier, now with no free normalisation.
4. Vacuum noise scaling. Report how the vacuum stress variance grows with density. In 1+1 the coincident variance scales as ℓ⁻⁴, so it grows as the square of the density; say whether the order follows that and what it means for the cosmological term.

Sector checks, all from calibration.md:
- Gravity: parts 1 to 3, and the interior delay variance from the unfitted noise.
- Vacuum and cosmology: part 4.
- Dark matter: a hidden field adds its own c to the noise; predict how a mirror sector changes the delay variance.
- Clocks: the thermal clock test with noise fixed by c.
- Distance: you recovered 10.37010 ± .00222 against 10.36748 from rods, and an atomic standard breaks the scale; give the rod error as n grows.
- QFT: part 1 is the QFT test; also report the massive case, where the correlator must fall off beyond 1/m.
- Gauge and charge: electromagnetic stress fluctuations in 1+1 Maxwell have no propagating photon; say what the order predicts for them and test it.
- Particles and masses: report the 0.390% mass error as n grows.
- Quantum measurement: the reservoir set the accessible coherence; predict decoherence of a detector from the c-fixed noise.
- Statistical mechanics: at temperature T the 1+1 stress correlator decays as an exponential with rate set by 2πT; test that thermal form on the order.
- Strong and nuclear: for N colours of free fermions c = N; check whether the noise from SU(2) matter is twice that of one flavour before interactions are switched on.

Formal methods. Lean for the Wick identity on finite Gaussian states, positivity of the stress correlator, and the variance correction. Z3 for counterexamples. Interval arithmetic for certified c and the delay variance.

Statistics. Pre-register c from part 1, the unfitted delay variance and the G slope. Report independent orders, effective sample sizes, and a penalised comparison of a model with one c against one with three free amplitudes.

New models. Compete the c-fixed stochastic model against the fitted one and against mean-field gravity, with predictions written first.

Measurement ideas for scientists. The 1/Δu⁴ stress correlator and its thermal form can be measured in quantum simulators of 1+1 fields (for example tunnel-coupled cold-atom condensates). Give the expected size of the correlation at one separation and temperature.

Emergence check. Report whether the noise correlator lets length be read from records without a supplied density, since its power law fixes the separation once c is known. LAW-0328 addition: say whether this breaks the scale degeneracy without an atomic standard.

Update calibration.md and predictions.md with the three c values, the unfitted predictions and the vacuum noise scaling.
```
