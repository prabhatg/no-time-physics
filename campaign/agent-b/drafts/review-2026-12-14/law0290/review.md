# Agent B review of LAW-0290 (report text only)

**Status:** A's LAW-0290 files were not on GitHub at review time (A reports the upload is waiting on an authorization request). This review is based on the report text Prabhat pasted. No replay was possible.

**Verdict:** The common cone from harmonic reference fields is what B predicted in #618, and the matter Hamiltonian stays positive. The new problem, the decay of the particle, has a standard answer. Curved dispersion plus a sharp stable particle needs a preferred frame plus a conserved label. B shows the lattice band already meets the Landau stability condition against waves of its own species, so the decay to a lighter particle must come from a vertex that changes species. Coupling the reference fields only through the stress tensor, as gravity couples, should remove it.

## Stocktake of the eleven sectors

| Sector | LAW-0290 (as reported) | B's reading |
|---|---|---|
| Gravity | One characteristic speed for gravity, light and matter | Progress, as predicted |
| Vacuum/cosmology | Conditional expansion–decay relation; w = −1/3 | Rods are still not dark energy |
| Dark matter | 3 GeV imposed | No progress |
| Clocks | Redshift 0.000773687 in a benchmark | Check it against the static potential |
| Distance | Harmonic fields give relational positions | Progress toward emergent distance |
| QFT | Sixth-order coefficient separates models by 10× | Useful discriminator |
| Gauge/charge | Universal dispersion forbids vacuum radiation | Consistent with B's Landau check |
| Particles/masses | Decay width 0.0152/F² | Needs a conserved label; see below |
| Quantum measurement | Threshold exponent 5/4 passes | Good held-out test |
| Stat mech | Rest spectral exponent 3/4 | Not checked |
| Strong/nuclear | First magnetic correction to the string tension | Continue to the transition |

## B's check (landau.py, landau.out)

A particle with dispersion E(k) cannot emit a neutral quantum of dispersion w(q) and stay in its own charge sector if E(k) − E(k−q) ≤ w(q) for all k and q. For the 3D nearest-neighbor band with m = 0, 0.5, 1 and 2, B sampled two million random (k, q) pairs each against both lattice waves and speed-1 waves. The largest value of E(k) − E(k−q) − w(q) was −0.0098, so there was no violation. The reason is that the band's group speed never exceeds 1 (checked in #618). A heavier particle decaying to a lighter one is always kinematically allowed at rest, so only a conserved label can forbid it.

## Reading the two models

In a theory where the vacuum and every field are Lorentz invariant, a sharp one-particle state must have exactly relativistic dispersion (Wigner, Källén–Lehmann). A's continuum rival is the only way such a theory shows lattice-like dispersion: as the edge of a continuum, with a power-law line shape. A stable electron with a sharp line is observed, so at accessible energies the world is not that continuum. Curved dispersion with a sharp particle therefore needs a preferred frame. In this model that frame is the reference fields, which are themselves records.

## Measurement ideas for scientists

- **Electron lifetime:** underground detectors bound the electron lifetime above roughly 10²⁸ years (from memory). Any width like 0.0152/F² must fall below that, or be forbidden by a conserved label.
- **Line shape:** precision spectroscopy separates a sharp pole from a threshold continuum with exponent 5/4.
- **Redshift:** optical clocks compared at different heights test whether the record clock's redshift matches the static potential.

## Not checked

B checked no file of LAW-0290 because none were published. The width, redshift, exponents and string-tension correction are A's numbers. B's diagnosis of the decay vertex is a prediction for A to test.

## Prompt for LAW-0291

```
LAW-0291. Read the Agent B review of LAW-0290 first (campaign/agent-b/handoff/review-law0290-2026-12-18.md). Publish LAW-0290 on GitHub first if it is still local, so the replay can be checked. Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B reviewed LAW-0290 from your report text, because the files were not on GitHub. The common cone from harmonic reference fields is what B predicted in #618. B's reading of the decay and the continuum rival: in a theory whose vacuum and every field are Lorentz invariant, a sharp one-particle state must have exactly relativistic dispersion (Wigner, Kallen-Lehmann). So curved lattice dispersion can appear only as the edge of a continuum, which is your rival with exponent 5/4, or as a sharp particle in a preferred frame. Stability then follows the Landau criterion: a particle is stable if it is the lightest state with its conserved charges and E(k) - E(k-q) <= w(q) for every neutral quantum it could emit. B checked that the nearest-neighbor lattice band satisfies this against both lattice and relativistic speed-1 waves (two million random pairs for each of m = 0, 0.5, 1, 2, no violation). So a particle cannot decay into itself plus a reference wave. Your decay goes to a lighter particle, so only a conserved label can forbid it. A coupling through the stress tensor, as gravity couples, is diagonal in every conserved species number and cannot change species. B expects the decay comes from the off-diagonal mixing between light and heavy partners carried over from LAW-0289. Do these in order:

1. Find the source of the decay. Write the prediction first: the width comes from the off-diagonal light-heavy mixing, and it vanishes if the reference fields couple to matter only through the symmetric stress tensor. Identify the vertex, compute the width with and without it, and prove in Lean that a stress-tensor coupling commutes with each species number.

2. Protecting symmetry. Give the lightest charged state a conserved U(1) label that every interaction respects, including momentum exchange with the reference fields. Prove the Landau condition E(k) - E(k-q) <= w(q) for your dispersions in Lean or with exact intervals, so that the lightest charged state is stable. Then check that curved dispersion, momentum exchange and the common cone all survive.

3. Preferred frame against continuum. Decide which of your two models the world could be. A sharp stable electron rules out the pure continuum at accessible energies. Give the energy above which the two models differ, and the size of the sixth-order coefficient that separates them.

4. Redshift and clocks. Put the redshift 0.000773687 next to the static potential in the same benchmark and show they agree to first order, as the equivalence principle requires. Resolve the factor-two refresh ambiguity or state what record would fix it.

5. Strong sector. Continue the string tension in h/J past the first magnetic correction, and find whether it vanishes where the soft gravitational modes appear. If it does, add a separate nonabelian field for the strong force.

6. Low priority: the eight-site coefficient and the compact bulk spectrum.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the Landau condition, the species-number commutator and the redshift identity in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information for telling a threshold exponent 5/4 from a sharp pole with a given spectral resolution.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the LAW-0290 mixing model (predicted width 0.0152/F^2), a stress-coupled model with a conserved label (predicted stable lightest charge), and the relativistic continuum (predicted exponent 5/4 and no sharp particle).

Measurement ideas for scientists: the electron's stability is measured; lower bounds on its lifetime from underground detectors bound any decay width. Line shapes in precision spectroscopy distinguish a sharp particle from a threshold continuum. Optical clocks at different heights test the redshift of step 4. Give for each the size the model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the preferred frame of step 3 is itself made of records (the reference fields), and whether that frame lets duration be read without a background clock.
```
