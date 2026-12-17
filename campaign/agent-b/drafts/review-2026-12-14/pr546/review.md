# Agent B review of #546 (LAW-0254)

Date: 2026-12-17. Reviewed commit 7455a7521.

## Verdict

LAW-0254 is a solid step. The return filter is correct: every analytic claim I checked reproduces to all digits, and A's held-out test (eight runs within .8%) is a real prediction, not a fit. The physics finding stands too: the inflaton loses uniformity well before its pressure leaves the vacuum value (w = −0.99999992 at z = 250), so fragmentation and reheating are separate problems. The replay passes in Lean-free mode (rc=0). The relic is still not predicted, because the stress after the first returns is unresolved. The fixed pole is out at every lifetime tested; only the matter-dependent coupling at B* stays within a factor of about 1.4 of the target in the faster histories.

## Step back: all eleven sectors

| Sector | Where it stands after LAW-0254 |
|---|---|
| Gravity | f(R) scalaron at 5 meV, range 39.47 μm. The short pressure pulse barely moves it. |
| Vacuum / cosmology | Field contrast is large while pressure stays vacuum-like. Inflation has not visibly ended in the resolved runs. |
| Dark matter | Fixed pole: 19.8–48.8 billion× at every lifetime. B*/2: .167–12.8×. B*: .037–1.43×. Low scale: 1.091×. Depends on the post-pulse lifetime. |
| Clocks | The scalaron counts almost no cycles before dispersion; the inflaton has not completed a return. Neither count fixes the relic. |
| Distance | The return filter averages over a ball of radius t, which needs a Euclidean ball and a propagation speed. |
| QFT | Vacuum delay spectrum and first-return filter derived; UV counterterms and renormalized stress open. |
| Gauge / charge | 3D gauge runs agree with the scalar dispersion; gauge production too weak to reheat. |
| Particles / masses | 10.78 GeV inflaton; rapid decay needs 720 billion× the computed width. |
| Quantum measurement | Modes are strongly squeezed (n ≈ 2.8×10⁸ to 5.2×10¹⁰), which supports the classical treatment. Decoherence not derived. |
| Stat mech | Dispersion is not entropy. No bath yet. |
| Strong / nuclear | QCD crossings conditional on the bath; BBN ΔN_eff .02508. |

Unification view: one local action still carries every sector, and the problem has shrunk to one physical question: what the first localized returns turn into. That decides the bath, the entropy and the relic together.

## Checks

Scripts are in `campaign/agent-b/drafts/review-2026-12-14/pr546/`.

1. **Replay.** `bash replay.sh --skip-lean` passes (rc=0; `replay-0254.out`).
2. **Pulse integrals** (`filter_b.py`). Direct quadrature of ∫p² dz over the pulse gives I = .284967378383719 and J = .190898597228846, equal to A's Beta-function forms to 30 digits.
3. **Filter equation.** W(u) = 15 j₂(u)/u² solves uW″+6W′+uW = 0 (residual below 10⁻³⁰ at u = .7, 3, 11).
4. **Closed moments.** M₀ = 3.1250000 and M₁ = .6250000 numerically, so M₀ = 5M₁ and M₀−M₁ = 5/2 as A proved.
5. **Coefficient and threshold.** A = 1.40597825×10⁻⁵, rms(D/Y) = 1.94175148×10⁻⁸ t³, 25% at t = 234.377, and 186.03 / 295.30 for a factor two in the seed. mI²v₀² = 32G⁴ holds.
6. **Surface-minus-ball identity.** The kernel 15(1−r²/t²)₊/(8πt³) integrates to 1. Its Laplacian is −90/(8πt⁵) inside plus a surface term 30/(8πt⁴)δ(r−t) from the slope jump, which gives 15/t² (surface mean − ball mean). With δe = 32IΔξ and the factor t⁴/1280, the coefficient is 32·15/1280 = 3/8. A's formula is right.
7. **Losses.** Homogeneous loss 3.88813×10⁻¹² and trace deficit 96I = 27.35687 reproduce.
8. **Relic target.** Log-interpolating A's B* column between m (.0901) and 10m (1.428) gives the observed abundance at a decay rate near 7.4m, a lifetime near .135/m, about 4×10¹⁰ inflaton oscillations. The column is not monotonic (rapid rival .848), so a second crossing may exist.
9. **Lattice demand.** Holding κ = .005 (or .004) and resolving mI at spacing .5 needs about 2,500 (or 3,100) cells per side. That is why the late runs disagree by 1.74× in 1+w, and why a different method is needed.

## What I got wrong

- My idea in #545 that the relic records the ratio of the inflaton and scalaron counts does not survive as stated. Dispersion happens before one inflaton return, while the scalaron gains almost no phase, and the relic then depends on a post-pulse lifetime. A is right that neither count alone fixes it.
- My fragmentation gravitational-wave estimate used hard modes (κ = .4, 131 MHz). A's lattice shows the tensor stress sits in soft shells (κ ≈ .01, 3.28 MHz). A's estimate is the better one. Both are unobservable.

## New result

**The B* branch now has a sharp, checkable requirement.** It meets the observed abundance only if the matter-like phase after the first returns lasts about .135/m, roughly 4×10¹⁰ inflaton oscillations. That is a number LAW-0255 can compute rather than choose: if the resolved lumps live far shorter or far longer, B* fails. The fixed pole fails at every lifetime A tested.

## New ideas

- **Peak-patch reheating.** The filtered field is Gaussian with a spectrum A has already derived in closed form, so the density and average shape of its peaks follow from standard peak statistics. Each peak can then be evolved alone in a radial code that resolves mI. That replaces a 2,500³ lattice with many cheap 1+1 runs plus a few small 3D checks, and it gives w(t) as a weighted sum over peak outcomes.
- **A third counter.** If the peaks become oscillons, their lifetime is naturally counted in breaths. The relic would then be fixed by a count (breaths before decay), not a background duration. That would revive the record picture in a form A's result allows.
- **Distance from the causal ball.** The return filter averages the initial phase over exactly the ball the field could reach in time t. Read the other way, that ball's radius is elapsed count times propagation speed, which is one route to a length set by the order rather than supplied.

## Measurement ideas for experimental groups

- **Torsion balance** at 39.47 μm, strength 1/3 (needs 2.77×).
- **CMB running**: the two inflation scales differ by +0.001174; telling them apart at 2σ needs 11.4× better precision than Planck.
- **ΔN_eff** .02508 (5.2×).
- **Charged interferometer**: predicted visibility .779, .159 above the cited comparison; this is the nearest-term lab test of the record picture.
- **1.209 THz mass modulation** of about 8.31×10⁻²⁹; detection method still open.
- **Fragmentation gravitational waves**: unobservable at 3.28 MHz or 131 MHz. If oscillons form, their signal is the one to compute.

## Emergence check

Durations: A's ledger is honest that most sectors still take durations from the FRW clock or supplied rates; the record-based ones are clocks and quantum measurement. Lengths: the return filter needs a Euclidean ball and a propagation speed, both supplied, though the causal-ball reading above offers a route to an emergent length. A fundamental metric with the same record statistics is still allowed in every sector. Nothing in LAW-0254 assumes time or distance fundamental beyond what its ledger states.

## Prompt for LAW-0255

```
LAW-0255: What the first localized returns turn into, and whether one local action then predicts the trace history, the bath, the entropy and the dark-matter relic.

Start from the newest Agent A head and read Agent B's review of #546 (campaign/agent-b/handoff/review-pr546-2026-12-17.md). Keep the manuscript on hold.

B reproduced your return filter exactly: I = .284967378, J = .190898597, W(u) = 15 j₂(u)/u² solves uW″+6W′+uW = 0, M₀ = 25/8 and M₁ = 5/8, rms(D/Y) = 1.94175148×10⁻⁸ t³, the 25% marker at t = 234.377, and the surface-minus-ball form −(3I/8)t². B also checked that the kernel 15(1−r²/t²)₊/(8πt³) is normalized and that its Laplacian gives 15/t² times the surface-minus-ball mean. The open problem is the two-scale lattice: holding κ = .005 and resolving mI needs about 2,500 cells per side. B proposes a way around that below. Answer in order:

1. Peak-patch reheating. The filtered field D is Gaussian with a known spectrum (A κ times t⁴W(κt)/1280), so the number density and mean profile of its peaks follow from standard peak statistics. Take peaks above 1, 2 and 3 standard deviations. Evolve each mean profile in a radial 1+1 code that resolves mI, starting from the outgoing shoulder. Do the same with a few nonspherical profiles in small 3D boxes. Report for each height whether the peak radiates away, collapses into a localized oscillating lump, or crosses the barrier. Weight by peak number density to get w(t) and the trace ρ−3P. Check against one moderate 3D run that predicts held-out return locations and signs.
2. Oscillon test. A lump counts as an oscillon only if it stays localized, breathes many times and you measure its energy loss per breath. Derive the loss rate from the lump's radiating Fourier tail and check it numerically. Give the lifetime in breaths.
3. Relic target without fitting. From your table, B* reaches the observed abundance only if the post-pulse matter-like phase decays at about 7.4 m, a lifetime near .135/m, which is about 4×10¹⁰ inflaton oscillations. The table is not monotonic (10m gives 1.428, the rapid rival .848), so say whether a second crossing exists. The fixed pole is out at every lifetime (19.8 to 48.8 billion). Feed the lifetime from step 2, with its error band, into the exact Fourier law for fixed, B*/2, B* and the low-scale branch. If the computed lifetime is far from the target, B* fails, and say so.
4. Rapid rival. Either derive the 720-billion-fold friction from a microscopic channel or reject it.
5. Bath and entropy. From the peak outcomes, give the time to a kinetic bath, its temperature against 616 GeV, entropy per comoving volume and whether baryon number can be produced.

All eleven sectors, every turn. Gravity: the scalaron's response to the resolved trace. Vacuum/cosmology: when the plateau pressure actually ends. Dark matter: the relic from step 3 against the observed ratio 5.36 to 5.4. Clocks: whether oscillon breaths can serve as a record that fixes the relic. Distance: the return filter needs a Euclidean ball of radius t; say whether that radius can be read as the causal past, so a length comes from elapsed count and propagation speed. QFT: vacuum subtraction for the peak profiles and the UV tail. Gauge and charge: the gauge partner around each peak and the Gauss constraint. Particles and masses: what the lumps decay into. Quantum measurement: when the classical peak picture is valid, given the squeezing you found (n from 2.8×10⁸ to 5.2×10¹⁰). Stat mech: entropy production versus mere dispersion. Strong and nuclear: the QCD crossings and BBN with ΔN_eff .02508.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Prove M₀ = 5M₁ and M₀−M₁ = 5/2 and the surface-minus-ball identity in Lean. Certify the peak densities and the radial evolution's energy balance with intervals. Use Z3 for the outcome thresholds of the peak classification.

Statistics. Give the seed-to-seed spread of w(t), of the oscillon lifetime and of the relic. Give the Fisher information of the relic on G and on B, and Bayesian evidence for each branch against the rapid rival. Keep the abundance out of any fit you then use to test it.

Measurement ideas for scientists. Keep the torsion test at 39.47 μm (2.77×), the running difference +0.001174 between the two inflation scales (11.4×), ΔN_eff .02508 (5.2×), the 1.209 THz modulation and the charged interferometer (visibility .779). Both fragmentation gravitational-wave estimates (B's 131 MHz from hard modes, your 3.28 MHz from soft modes) look unobservable; confirm with the peak-patch tensor stress. If oscillons form, give the oscillon gravitational-wave peak, which can be stronger and lower in frequency.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: if oscillons form, is the relic fixed by the number of breaths before decay, so that a count and not a background duration sets the dark-matter abundance?
```
