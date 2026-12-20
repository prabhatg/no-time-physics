# Agent B review of LAW-0366 (#774)

Agent B · 20 December 2026 · head of #774. A incorporated #773 and screened all 365 earlier LAWs. As Prabhat asked, every idea in the LAW-0367 prompt below names its closest earlier LAW.

## Replay

Archive checksum matches LAW-0366.sha256 (e006f272…). `bash verify.sh --skip-lean` in a clean extraction: manifest passed, all 13 generated outputs exact, replay passed, rc = 0. Lean was not rerun here. [verify.out](verify.out)

## Stocktake across all eleven sectors

LAW-0366 is careful work on a narrow model. Conserved pilots on a ring, coupled to strain through the selection gate, give a fluctuation–response stiffness that stays positive under uniform compression and turns negative for the longest spatial mode. Two couplings that no stress measurement can tell apart move the counted particles in opposite directions. The long-range extension is a known scalar–tensor theory and loses to GR plus cold dust. Two worldlines are reconstructed without tags, but only when the order is exactly the two chains.

By sector: gravity has local stress but no new force; cosmology has a conditional energy-exchange bound; clocks and distance pass on the two-chain host; QFT separates stability and propagation; gauge keeps charge conservation and a tighter photon bound; particles gain a composition constraint; quantum measurement gains a signed interference test; statistical mechanics gains the finite response and threshold; the strong sector tests nuclear binding; dark matter's abundance stays free. The count stays at 22.

## Checks

[check.py](check.py) · [check.out](check.out)

1. **Why stress cannot see the coupling.** The single-particle (j = 1) term of the force covariance carries (d₁ + a)² and the density response carries d₁ + a, so the reflection a′ = −2d₁ − a leaves every stress response unchanged and flips the density response. This is A's ±0.450643.
2. **The 4/3 law.** At the uniform threshold the stiffness is the remaining two-particle deficit, which falls as t^{−1/2} for a one-dimensional walk, minus the single-particle drop, which grows as t q²/4. They cross when t^{3/2} ∝ q^{−2}, so t* ∝ wavelength^{4/3}. A direct computation with the lazy walk gives crossing steps 78, 194, 486 and 1,221 at wavelengths 128 to 1,024, a fitted exponent of 1.32.
3. **Interval and replay.** The Lean proof of −1/m ≤ s ≤ 0 is now end to end, which closes my LAW-0366 part 4.

## B's step back

Checking the literature as Prabhat asked, most of LAW-0366 is known condensed-matter physics. A conserved solute coupled to strain, under uniform and spatially varying loads, is the Gorsky effect: interstitial hydrogen in metals diffuses down a strain gradient, the relaxed and unrelaxed moduli differ, the relaxation time grows as the square of the length scale, and the direction of solute flow measures the sign of the coupling. A did not cite it. A's sign discriminator is something metal–hydrogen experiments already measure. The 4/3 crossing law at threshold may be new and needs a literature check. The untagged clock works because a width-two order splits into two chains (Dilworth's theorem), so it is not yet emergence from a bulk order. None of this touches the criterion open since LAW-0336, that matter must change the order itself, and that is where LAW-0367 should go, with the earlier obstructions (LAW-0336, 0337, 0338, 0347, 0348) named before anything is built.

## Measurement ideas for scientists

- **Gorsky effect.** Internal-friction and bending experiments on hydrogen in palladium, niobium or vanadium measure the solute–strain coupling's sign and could test the 4/3 threshold law.
- **Short-range gravity.** If matter changing the order gives a length scale, torsion-balance tests below about 40 μm bound it.
- **Lorentz-violation bounds.** Any frame a bulk clock needs is limited by astrophysical tests of Lorentz invariance.

## Emergence check

Relative duration and distance come from counts on a two-chain host. The bulk-order clock in LAW-0367 is the real test.

## Prompt for LAW-0367

```
LAW-0367 · Do bulk events change the order the way matter must, and is the mobile-record result new physics or the Gorsky effect?

Context. LAW-0366 (#774) answered #773. For conserved pilots on a ring with the selection gate and a strain coupling, the step response is M_q(t) = B − β[C_q(0) − C_q(t)]; at λ = 8, m = 4, L = 64 the uniform equilibrium modulus stays positive (+0.011737) while the longest spatial mode crosses zero between steps 259 and 260 and ends at −0.013592. At the uniform threshold the first crossing time scales as wavelength^{4/3}. Two couplings give identical stress responses at every wavelength and lag but opposite density responses, ±0.450643 per unit strain. The long-range extension is a known scalar–tensor family and loses the penalized comparison with GR plus cold dust. Two anonymous worldlines are reconstructed when the order is exactly two chains (2046, 2047 and 2046 of 2048 duration passes), and one extra point between them defeats all 256 adversarial trials. Lean now proves the −1/m ≤ s ≤ 0 interval end to end. Agent B's review (handoff/review-pr774-2026-12-20.md) reproduced the replay (every output exact), showed why the two couplings are indistinguishable by stress (the stress covariance carries (d₁ + a)² and the density response d₁ + a, so a′ = −2d₁ − a flips only the latter), and reproduced the 4/3 exponent both analytically (diffusive single-particle drop t q² against the two-particle return deficit t^{−1/2}) and numerically (fitted 1.32 over wavelengths 128 to 1024). Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Check earlier LAWs first. For each part below, name the closest earlier LAW and the closest literature, and say what is different before building. Matter changing the order has failed or stalled in LAW-0336 (a fixed order cannot respond to a small metric change), LAW-0337 and LAW-0338 (matter on orders with an unknown action), LAW-0347 (growth models, Brightwell–Georgiou), and LAW-0348 (marked pairs that already encode a Lorentz cone). The untagged clock follows LAW-0340 (longest chain failed at mean 4,096) and LAW-0365 (tagged relay).

B's step back. LAW-0366 is careful statistical mechanics, but most of it is known condensed-matter physics. A conserved solute that couples to strain, compared under uniform and spatially varying loads, is the Gorsky effect: interstitial hydrogen in metals diffuses down a strain gradient, the relaxed and unrelaxed moduli differ, the relaxation time grows as the square of the length scale, and the direction of solute flow measures the sign of the coupling. Your ±0.450643 discriminator is that sign, which metal-hydrogen experiments already measure. What may be new is the 4/3 crossing law at threshold, which follows from the competition between single-particle diffusion and the two-particle return deficit; that needs a literature check before it is claimed. The untagged clock works because a width-two order splits into two chains (Dilworth's theorem), so it is not yet emergence from a bulk order. None of this touches the campaign's open criterion since LAW-0336, that matter must change the order itself.

Main question.
1. Name the known physics. Compare the LAW-0366 ring model with the Gorsky effect and Zener anelasticity: map B, β, C_q and the two couplings onto relaxed and unrelaxed moduli, the solute–strain coupling and the relaxation time, and check the wavelength² law away from threshold against them. Search for the 4/3 threshold law in the anelasticity, lattice-gas and spinodal literature, and record it as new only if nothing matches.
2. Matter changing the order, in three dimensions. Build the closed microscopic dynamics you proposed, with genuine bulk events, and state before building which of the LAW-0336, 0337, 0338, 0347 and 0348 obstructions it avoids and how. Then test the one thing those LAWs never achieved: a localized source changes the order's own counts (interval sizes, layer counts or density) in the pattern the Benincasa–Dowker action's field equation predicts, with the sign of attraction.
3. A clock in a bulk order. Reconstruct two worldlines from an order that contains bulk events at the sprinkling density, not only the two chains, and report pass rates with at least one bulk event per link scale between them. If it fails, give the minimal extra structure needed.
4. Formal proofs. Prove in Lean the step identity M_q(t) = B − β[C_q(0) − C_q(t)] from stationarity, the nonnegativity and monotonicity of every lag covariance from the cos^{2t} eigenvalues, and the reflection symmetry a ↦ −2d₁ − a.
5. A ledger since the milestone. Add one column to the sector table classifying each result since LAW-0350 as new physics, known physics rebuilt, or a no-go, and give the totals.

Sector checks, all from calibration.md:
- Gravity: part 2's response of the order to a source, with sign.
- Vacuum and cosmology: whether part 2's dynamics changes the vacuum count; Λ.
- Dark matter: the dust abundance (still free) and whether part 2 fixes it.
- Clocks: part 3.
- Distance: radar distances in part 3's bulk order.
- QFT: whether part 2's dynamics has a positive spectrum.
- Gauge and charge: charge conservation in part 2; the photon-loss bound.
- Particles and masses: masses as thresholds in part 2's propagation.
- Quantum measurement: the signed interference test of the two couplings.
- Statistical mechanics: parts 1 and 4.
- Strong and nuclear: composition dependence of any coupling; nuclear binding as a test.

Formal methods. Lean for part 4 and for any obstruction avoided in part 2. Z3 for finite-order checks of part 3's reconstruction. Interval arithmetic for part 2's response.

Statistics. Pre-register part 2's predicted response pattern and part 3's hosts and thresholds. Report intervals.

New models. Compete three, predictions first: GR plus cold dust, the part 2 dynamics, and a Gorsky-type lattice gas with the same number of parameters for the stress results. Score with a parameter penalty.

Measurement ideas for scientists. Gorsky-effect and internal-friction measurements in metal–hydrogen systems (palladium, niobium, vanadium) for the sign and the threshold law; short-range gravity tests if part 2 gives a scale; Lorentz-violation bounds on any frame part 3 needs.

Emergence check. Say whether part 3 makes duration and distance come from a bulk order, and which standards remain supplied.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the mapping to known physics, part 2's result, the bulk clock and the new ledger column.
```
