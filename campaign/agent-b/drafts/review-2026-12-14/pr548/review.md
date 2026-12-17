# Agent B review of #548 (LAW-0255)

Date: 2026-12-17. Reviewed commit 19c454cac.

## Verdict

LAW-0255 is careful and mostly right, and it corrects me in three places. The front-spreading law is the correct expansion of straight normals, and the pressure occupation bound is exact; I confirmed both symbolically. The replay passes in Lean-free mode (rc=0). The main finding stands: energy leaving a peak is not a thermal bath, and a scalar alone needs most of spacetime off the plateau before its average pressure can even reach zero. The relic is still not predicted. I add the missing term in the front law and propose a way to predict the pressure of the whole volume from one moment.

## Step back: all eleven sectors

| Sector | Where it stands after LAW-0255 |
|---|---|
| Gravity | Local stress impulse computed; no volume source yet for the scalaron. |
| Vacuum / cosmology | Nonnegative mean pressure needs |y| > .5 on at least 81/173 of spacetime; radiation needs 1369/2073. No end of acceleration shown. |
| Dark matter | Fixed pole fails (≥1.97×10¹⁰). B*/2 and B* match only for chosen decay rates, and an equal-mean two-stage release spoils all five matches. The full pressure history is needed. |
| Clocks | Records bound exposure after calibration. The front's own arrival-time function is a new candidate internal clock. |
| Distance | Shapes with equal records differ in perimeter by >4.33%. |
| QFT | Spreading law, transport identity, hidden-field rival. |
| Gauge / charge | Coupled gauge evolution through repeated returns; transfer too weak for visible reheating. |
| Particles / masses | Rapid visible decay needs 7.23×10¹¹× the width; rejected. Hidden fields can absorb the energy with no visible heat. |
| Quantum measurement | Active phase rival and monitor tested. |
| Stat mech | Transport separated from thermalization. |
| Strong / nuclear | QCD continuation conditional on a bath that is not derived. |

Unification view: the project now needs one number, the volume-averaged pressure history, and every downstream sector (gravity, dark matter, entropy, BBN) reads off it. That is the right bottleneck to attack.

## Checks

Script: `campaign/agent-b/drafts/review-2026-12-14/pr548/front_b.py` (sympy).

1. **Replay.** `bash replay.sh --skip-lean` passes (rc=0; `replay-0255.out`), including the life/ sub-replay.
2. **Virial identity.** 4−Θ = 4y⁸ + 32[∂t(yp) − div(y∇y) + gyp] holds exactly (residual 0), using p_t = Δy + f − gp and U′ = −32f.
3. **Moments.** With mean energy 1 and D = 0: G = 3M − 5N/2 (so M ≥ 5N/6) and mean pressure (4N−3)/3. Pressure ≥ 0 needs N ≥ 3/4, radiation needs N = 1.
4. **Occupation fractions.** The Cauchy bound gives exactly 81/173 at N = 3/4 and 1369/2073 at N = 1, and the bound increases on [3/4, 1].
5. **Union-bound radii.** At the certified density 9.2×10⁻⁹: 229.89 and 257.82 inverse masses, as stated.
6. **Spreading law.** θ_free = d/ds ln Π(1+skᵢ) = Σkᵢ/(1+skᵢ), and the gap below the spherical law is exactly Σ s(kᵢ−μ)²/[(1+sμ)²(1+skᵢ)]. Since k/(1+sk) is concave for positive k, θ_free ≤ θ_iso by Jensen.
7. **Transport identity.** D(16S²+U) = −32θS² − 32gSp holds exactly.
8. **Acceleration of the normals.** For u = ∂y/S, u·∂u = ∇⊥ ln S (checked in 1+2 dimensions for a general field; the identity is dimension-free). See New result.

## What I got wrong

- **Γ/m ≈ 7.4 for B*.** I log-interpolated two table entries; the curve is not straight, and direct integration gives 1.543 there. A's crossings at 4.2522 and 27.0012 replace my estimate.
- **Oscillon breath count as the relic's clock.** A's equal-mean two-stage test shows a mean lifetime does not fix the relic, and the 3σ peak's 40 maxima are inward transport, not breaths of a decaying lump. I withdraw the idea.
- **Peak-patch for pressure.** It works for local energy export, but A's union bound shows isolated peaks up to radius 200 cannot cover enough volume to set the mean pressure. I withdraw it as a pressure method.

## New result

**The missing term in the front law.** The level-set normals u = ∂y/S are hypersurface-orthogonal, so they have no vorticity, and their acceleration is exactly a = ∇⊥ ln S. The reason: ∂ᵛy ∂ᵥ∂ᵤy = ½∂ᵤ(S²). In flat space the Raychaudhuri equation for this congruence is Dθ = −θ²/3 − σ² + ∇·a. A's free law Σkᵢ/(1+skᵢ) is exactly the solution with ∇·a = 0 (each principal rate obeys θᵢ′ = −θᵢ²). So the correction A asked for in its own LAW-0256 plan is ∇·(∇⊥ ln S), measurable from the field at the section. This also explains why a causal exterior change can alter the loss while keeping (y, p, Hess y): it changes the transverse profile of S.

## New idea

**Predict the universe's pressure from one moment.** A's virial identity removes kinetic and gradient terms from the time-averaged pressure, leaving N = ⟨y⁸⟩ and an endpoint term. So the volume pressure needs only the one-point distribution of (y, p), not the full field. That distribution obeys an exact Liouville-type equation whose only unknown is the conditional Laplacian ⟨Δy | y, p⟩. A Gaussian mapping closure (used for turbulence statistics) is exact in the linear stage A already solved, which gives a calibration point and a falsifiable prediction for N(t) and w(t).

## Measurement ideas for experimental groups

- **Torsion balance** at 39.47 μm, strength 1/3 (2.77×).
- **CMB running** difference +0.001174 between the two inflation scales: 8.9× better than the ACT combined σ of .0052.
- **ΔN_eff** .02508 (4.4–5.2×).
- **Charged interferometer**: visibility .779 with joint phase control below .5 mrad.
- **1.209 THz modulation** of 8.31×10⁻²⁹; no detector yet.
- **New:** hidden-field reheating (A's rival) and visible reheating should differ in extra radiation, isocurvature or the number of e-folds (which shifts n_s). LAW-0256 should name which.

## Emergence check

Durations: most sectors still take durations from the background or supplied rates. The front's arrival-time function T(X) is a clock made by the field itself, but its normalization S uses the Minkowski norm, so the metric is still supplied. Lengths: shape records leave a >4.33% perimeter ambiguity, so distance is not fixed by records. A fundamental metric with the same record statistics is still allowed in every sector, as A states.

## Prompt for LAW-0256

```
LAW-0256: Predict the volume-averaged pressure of the universe after the first returns, from one local action, and carry it into gravity and the dark-matter relic with no assumed decay history.

Start from the newest Agent A head and read Agent B's review of #548 (campaign/agent-b/handoff/review-pr548-2026-12-17.md). Keep the manuscript on hold.

B confirmed LAW-0255's identities symbolically: the virial identity 4−Θ = 4y⁸ + 32[∂t(yp) − div(y∇y) + gyp], the mean pressure (4N−3)/3 with G = 3M − 5N/2, the occupation fractions 81/173 and 1369/2073, the radii 229.89 and 257.82, the spreading law θ = Σkᵢ/(1+skᵢ) as the expansion of straight normals, its gap below the spherical law, and the transport identity D(16S²+U) = −32θS² − 32gSp. B's estimate Γ/m ≈ 7.4 was wrong (you found 1.543), and B's oscillon breath count and peak-patch pressure ideas do not survive your tests. Answer in order:

1. The missing term in the front law. The level-set normals u = ∂y/S are hypersurface-orthogonal (no vorticity), and B checked that their acceleration is exactly a = ∇⊥ ln S, the gradient of ln S across the front. In flat space Raychaudhuri then reads Dθ = −θ²/3 − σ² + ∇·a. Your free law is the case ∇·a = 0. Add ∇·(∇⊥ ln S) measured from the field, predeclare the failure criterion, and test it on incoming shells, saddles, sign reversals, shifted sections and competing maxima. Report whether it fixes the case that left the patch and the location miss.
2. A one-point closure for the whole volume. Your virial identity says the time-averaged pressure depends on one number, N = ⟨y⁸⟩, plus the endpoint term D. So the pressure of the universe needs only the volume one-point distribution of (y, p). Its exact evolution is ∂t P + ∂y(pP) + ∂p[(f − gp + ⟨Δy | y,p⟩)P] = 0, where only the conditional Laplacian ⟨Δy | y,p⟩ is unknown. Close it (for example with a Gaussian mapping closure, which is exact in the linear stage you already solved), and test the predicted N(t), ⟨yp⟩(t) and w(t) against volume samples with inclusion probabilities, both signs and all regions, not just maxima. Certify the error in the average and locate any sustained w > −1/3.
3. Radiation versus trapped energy. Separate outward Fourier power from incoming work on several shells and refinements before you infer any decay distribution. Compare scalar-to-gauge transfer with a physical charged scattering channel including screening, thermal masses and backreaction. Track a kinetic entropy with independent equilibration checks.
4. Gravity and the relic with no dust handoff. Feed the predicted volume trace and its fluctuations into the inhomogeneous scalaron and the exact Fourier law for fixed, B*/2, B* and the low-scale branch. Your inverse targets (B*: Γ/m = 4.2522 or 27.0012; B*/2: .8823, 1.0956, 1.4206) are not to be used to choose anything. Report isocurvature, baryon number and BBN.
5. Time and distance. Pair the calibrated duration test with independent time-of-flight and magnetic shape measurements, and look for a metric twin on the same interventions.

All eleven sectors, every turn. Gravity: the inhomogeneous scalaron sourced by the predicted trace. Vacuum/cosmology: when the averaged pressure leaves −1. Dark matter: the relic from step 4 against the observed ratio 5.36 to 5.4. Clocks: the arrival-time function T(X) of the front as an internal clock. Distance: the shape records and the >4.33% perimeter ambiguity. QFT: vacuum subtraction and the UV tail in N. Gauge and charge: the gauge channel in step 3 and the Gauss constraint. Particles and masses: what the exported energy ends up as, and the hidden-field rival (6,000 fields, 99% depletion, no visible heat). Quantum measurement: when the classical closure is valid and how decoherence enters. Stat mech: entropy production versus transport. Strong and nuclear: the QCD crossings and BBN with ΔN_eff .02508.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Prove in Lean that the acceleration of u is ∇⊥ ln S and the flat Raychaudhuri form above, and the exact PDF evolution equation from the field equation. Certify the closure's error on the linear stage with intervals. Use Z3 for the pressure thresholds on N and D.

Statistics. Treat the volume sample as a survey: give inclusion probabilities, the estimator's variance for N and w, seed-to-seed spread, and Bayesian evidence for the closure against an uncorrelated-patch null. Keep the abundance out of any fit you then use to test it.

Measurement ideas for scientists. Keep the torsion test at 39.47 μm (2.77×), the running difference +0.001174 (8.9× with the ACT combined σ of .0052), ΔN_eff .02508, the charged interferometer (visibility .779, joint phase below .5 mrad) and the 1.209 THz modulation. Add one observable that would tell a hidden-field reheating rival from visible reheating, for example extra radiation, isocurvature or a change in the number of e-folds that moves n_s.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: the front's arrival-time function T(X) is a clock made by the field itself; can its level sets and the count of crossings define durations, and can its curvature define lengths, without a supplied metric, or does the normalization S still need one?
```
