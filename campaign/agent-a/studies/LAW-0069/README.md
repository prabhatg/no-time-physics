# LAW-0069 · Opposite circulation with identical source energy

[Registration #212](https://github.com/prabhatg/no-time-physics/issues/212) · [Protocol freeze](https://github.com/prabhatg/no-time-physics/commit/bebe15c9e9f011b72b93a53cc6a282514da4df6d) · [Frozen forecasts](https://github.com/prabhatg/no-time-physics/commit/bee2059f13c8d921789106943706f462c386cdfa) · [LAW-0068 predecessor](../LAW-0068/README.md)

**The registered test passed.** Reversing the ring current held the complete energy map fixed in all 48 pairs and reversed both the current map and the signed angular momentum. Both clock predictions were identical within every pair. The current-dependent part of light bending changed sign. The energy-only rival missed every nonzero optical contrast.

| Held-out observable | Pass count | Worst relative error |
| --- | ---: | ---: |
| Ramsey phase shift | 96/96 | 0.9740% |
| Decay log-survival shift | 96/96 | 0.9740% |
| Signed full bending, +x direction | 96/96 | 0.6691% |
| Signed full bending, −x direction | 96/96 | 0.6691% |
| Reciprocal half-difference | 96/96 | 1.4479% |
| Reciprocal half-difference from energy only | 0/96 | 100% |

The sealed optical half-differences had magnitudes from 0.202 to 6.699 mrad. All eight equal-energy counterstream controls passed both clocks and both full angles and had exactly zero half-difference. All 104 ledgers had zero signed vertex-flow imbalance and no net linear momentum. The recorded forecasts were exactly invariant under input-record reversal at both grid pitches. Halving the pitch changed the clocks by at most 0.5993% of their respective benchmarks, full angles by 2.5115%, and the angular half-difference by 5.5787%. The independent continuum calculation changed by at most 1.39 × 10⁻¹⁷ in the reported units when the source quadrature order doubled.

![Held-out signed reciprocal bending contrast](circulation.svg)

A representative pair had energy 128, angular momentum −64 and +64, and the same frozen Ramsey shift of −2.555 mrad and decay log-survival shift of −0.001642. For negative angular momentum, the two rays bent by +11.930 and +10.011 mrad, respectively. For positive angular momentum, the two angles exchanged values. The counterstream partner gave +10.970 mrad in either direction. These are the predictions for the three opaque IDs `e333b804386c0fc293be`, `a5e9ef95b8b79e6ed0e1`, and `aa41ba9adbd5ff309bb5`.

## Local derivation and independent evaluator

A carrier on a directed edge contributes one unit each of energy, forward momentum and longitudinal stress. The supplied stationary support adds three energy units plus enough longitudinal tension to cancel the carrier stress locally, and carries no rest-frame momentum. The incoming and outgoing signed transport agree at each vertex. At a bend the support supplies the change in carrier momentum, with an equal and opposite impulse delivered back to the support. Opposite circulation exchanges the two directed counts on every edge, preserving energy, total spatial stress and corner support load. A balanced counterstream divides the same inventory evenly between directions and cancels momentum density on each link. The source lattice and support law are prescribed.

The predictor deposits adjacent subedge contributions at their endpoints. Each component has a nearest-neighbor flux proportional to the potential difference. The source term fixes the divergence and summing over sites cancels interior bonds. The reused numerical kernel solves this balance for a unit site. Superposition then gives energy potential U and current potential A with the same coupling. The stencil across all rays stays inside the common interior of the translated, clamped grid kernels. The maximum audited kernel site residual was 1.77 × 10⁻¹⁶ and the maximum overall flux error was 1.45 × 10⁻¹⁵.

The next step uses the supplied static linearized spin-two coupling. With background signature −+++, pressure canceled and c=1, inverse trace reversal gives h00=2U, hii=2U, and h0i=−4Ai. Expanding the future null bond relation to first order yields the optical action increment

```text
(1 + 2U) |dx| − 4 A · dx.
```

Vary a ray node sideways while holding endpoints fixed. The length term supplies the difference between the incoming and outgoing transverse directions. The scalar variation supplies the integrated transverse gradient of 2U. The change of the oriented link term compares two paths around a narrow strip. The line integrals on shared strip edges cancel. Along +x the current turn is +4 times the circulation of A around the strip divided by its width. Along −x its sign is reversed. In the continuum limit the signed result is the integral of 2 ∂y U plus or minus 4(∂x Ay − ∂y Ax). A site-gradient shift of the link one-form contributes zero to the curl. Both transverse end links enter the finite-endpoint result. For stationary clocks the off-diagonal term drops out, leaving the near-to-far shift −(U_near−U_far). The LAW-0068 fixture supplied both readout gains without a new fit.

The numerical forecaster uses local balance, link averaging and accumulated plaquettes. The separate scorer integrates continuum point-kernel derivatives analytically along each finite ray and then uses Gaussian quadrature over the four continuous source segments. Equality between them checks the signed integration, deposition, directional bookkeeping and scale transfer. The continuum weak-field current term is consistent with [Sereno 2005](https://doi.org/10.1111/j.1745-3933.2005.00026.x). The reported quantity is a local angular direction change relative to a supplied nonrotating frame.

## Exact reference bypass

The archive retains 16 exact pairs in units of 10⁻¹². A spin-blind rival retains the clock readings and the even bending. A shared angular offset can then duplicate the forward readout exactly. The reverse reading breaks every such collision because subtracting the two directions cancels the shared offset. Direction-dependent offsets equal and opposite to one another restore all 16 collisions when allowed. The counterexample records the original angular components, rival response and both bias models separately.

## Scope and next constraint

This is a stationary, first-order synthetic transfer test. The clocks and optics share a field response under the assumed linearized coupling. The source graph, pitch, coupling, support tension, nonrotating reference, and first-order ray kinematics are supplied. The test does not account dynamically for the formation of the stressed support, radiating sources, field momentum or backreaction. The local plaquette derivation fixes how light bends once the coupling is specified. A stronger test would derive the relative energy/current coupling from autonomous local dynamics, then change the support stresses or perturb the circulation and forecast field and source recoil.

| Area | Evidence and supplied law | Next discriminating observation |
| --- | --- | --- |
| Mechanics | Closed carrier flow, equal-and-opposite modeled corner impulses | Recoil when a ring segment yields |
| Relativity | Static current term with supplied linearized coupling | Same closed loop viewed from a moving apparatus |
| Quantum matter and measurement | Transferred expected phase and survival with distinct readout maps | Interferometer and decay trial outcomes predicted by microscopic rules |
| Electromagnetism | Optical bond action and transverse response | Finite polarized wave packet through the same geometry |
| Strong interactions | No strong-sector dynamics | Circulation in a bound source with resolved internal stress |
| Weak interactions | Decay as a calibrated readout | Two independently modeled weak decay species |
| Statistical and many-body physics | Exact inventories and synthetic instrument expectations | Finite-count distributions and closure under partial visibility |
| Condensed matter | Prescribed support tension and static lattice | Stress and return flow from a material support model |
| Fluids | Prescribed closed flow with compensated stress | Compare equal-energy circulation with independently varied pressure |
| Plasma | No charged-medium dynamics | Separate current-induced geometry from plasma dispersion |
| Gravity | Reciprocal angular contrast at fixed energy and supplied current coupling | Predict angular signal from an autonomous source and field rule |
| Astrophysics | Finite-ray linearized lens benchmark | Constrain rotation in an observed lens with independently surveyed geometry |
| Cosmology | No expanding background dynamics | Transport test with reference drift on a changing network |

## Verification and replay

The GitHub forecast commit contains both clock and both signed angular predictions, public apparatus records, and the sealed target hash. Its tree was verified before scoring. The software holdout was procedurally separated and had no independent custodian.

Lean 4.19.0 checked reversal of edge sources, exact corner and link accounting, gauge invariance, cancellation across adjacent plaquettes, angle parity, common-reference cancellation and the bypass obstruction. Z3 4.13.3.0 returned `unsat unsat unsat sat` for an energy-only collision under nonzero circulation, gauge-dependent curl, a shared-offset collision across both directions, and a feasible direction-dependent collision. These are exact checks of the registered algebra. Numerical agreement, discretization and event ordering are separately replayed.

Download the [archive](../../archives/LAW-0069.zip) and [checksum](../../archives/LAW-0069.sha256). Verify the ZIP checksum, extract into a fresh directory and run `bash LAW-0069/verify.sh`. Set `LEAN` to the Lean 4.19.0 executable if needed. The archive includes the immutable LAW-0068 kernel as a sibling directory. Verification uses Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and the system `libz3`, and compares replayed inputs, forecasts, scores and figure byte for byte.
