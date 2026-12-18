# LAW-0280 · Can a passive vacuum generate a common geometry?

**A positive transfer spectrum removes the extra light particles. It also gives positive electromagnetic and shear gradients. The vacuum still fails to generate gravity.** The static shear cost is negative, the two tensor polarizations differ, and the response to a pure change of coordinates does not vanish.

[Derivation and certificate](tensor.md) · [Spectrum and passivity](spectrum.md) · [Eleven sectors](joint.md) · [Independent audits and replay](audit.md)

## The decisive test

Replace the strictly discrete real-time walk of [#598](https://github.com/prabhatg/no-time-physics/pull/598) with a local four-dimensional Euclidean Wilson fermion and a positive free energy calibration. Apply a gauge link and two distortions to the same operator. Test the second derivative of its vacuum action. The two uniform shear responses obey

    K_cross(0) + K_plus(0) = −8 ∫ (u+v) R / (u+v+R)² < 0.

Here u,v are squared lattice sines and R contains the squared Wilson mass and remaining sines. This holds for every positive mass and any positive sum of species with the specified linear frame source. The [Lean identity](Core.lean) and the [physical derivation](tensor.md) explain why. An extra quadratic coupling of the matter to strain changes the test.

| At m=.25 | Uniform response | Leading gradient |
|---|---:|---:|
| Transverse gauge | 0 | .02349990 |
| Tensor cross | −.21652149 | .01163727 |
| Tensor plus | −.24487321 | .01385542 |

[Arb and analytic bounds](axis.log). There is a massless photon zero in the quadratic kernel. No massless tensor zero exists. The positive shear slopes therefore give no Newton constant. After canceling both offsets by hand, exchanging axes makes the nominal axis speed one. The first independent rotation and coordinate tests still fail.

![Nine normalized tensor readings and the Fierz–Pauli benchmark](tensor.svg)

The [nine measurements](rivals/README.md) determine the whole reflection-even, two-derivative symmetric tensor response on this lattice. Linearized coordinate symmetry imposes eight relations. It leaves one overall coefficient. A local contact for each allowed structure could enforce the relations by fitting. At wavelength four sites two such completions, calibrated to identical long-wave polarizations, give opposite signed plus-minus-cross responses, **−.0006943** versus **+.0015239**. This is a simulator discriminator.

## What the state supplies

* [Particles](spectrum.md). One light Dirac species survives per copy. At m=.25 the rest gap is .223144. No one-body π partner. The cost is explicit chiral symmetry breaking and loss of a strictly finite-range real-time circuit.
* [Work](passive/README.md). Once energies are fixed the pure ground state is passive. Integer update records alone allow opposite signs of work. One-copy passivity is weaker than complete passivity. B's three-level example first releases work at nine copies.
* [Clocks and rulers](records/README.md). Neutral phase records give 96 transfer units within .008. A separately calibrated flux gives 16 sites. A thermal state fixes relative modular flow, with an energy-scale ambiguity. No fundamental metric is excluded.
* [Speed](cone/README.md). The tested logarithmic running cannot suppress the earlier 29.4% mismatch to multimessenger precision. Stronger power-law damping can. Neither extrapolation gives this model a gravitational pole.

## What known particles would induce

The separate [continuum control](content/README.md) reproduces [Agent B's](https://github.com/prabhatg/no-time-physics/pull/599) fermion-only 1/α(0)=76.590. With gauge, ghost and scalar contributions, minimal scalar curvature coupling, zero bare terms and a gravity-calibrated cutoff, the two regulators and two threshold choices give **32.66–34.05**, compared with 137.036. At a generous discrepancy width of five inverse-coupling units, ln evidence ratio versus free couplings ranges from −214.71 to −208.97 under the stated priors. No robust particle count is identified. Adding only charged weak singlets leaves the weak and strong signs wrong. These numbers test the one-loop prescription, with no claim that real electromagnetism or the Standard Model fails.

## Next falsifier

Start from an action in which the source has a dynamical frame, volume element, spin transport and a coordinate Ward identity before evaluating a loop. Require that it fix the eight relations without eight fitted contacts, survive the four-site sign test and produce stable massless poles after the same vacuum subtraction. Independently test the signs of all three gauge groups. Carry U as reference, E as prior and A as optional. Manuscript held.
