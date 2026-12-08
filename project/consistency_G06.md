# Which local consistency conditions fix the weak gravitational response?

**G06 · 7 December 2026.** Within a specified two-derivative tensor model, conservation and gauge invariance together determine the trace coefficient **before scoring any clocks, forces or waves**. Either identity alone leaves two independent operators. Together they leave one up to normalization. After calibrating a static mass–mass exchange, the surviving operator gives the linearized Einstein static and radiative amplitudes with no further parameter choice. This recovers a known conditional result about massless spin two; the event models have yet to generate its premises.

## Frozen class and derivation

Assume a single symmetric metric perturbation on a translation-invariant 3+1 Minkowski background, parity-even Lorentz contractions, exactly two derivatives, no other fields or scales, and universal linear coupling to a conserved stress tensor. The quadratic dynamics are tested directly at the operator level without requiring self-adjointness at the outset. Let k be a covector, K=k·k, v the contraction of h with k, H=tr(h), and B=k·v. The five candidate terms are

    E = a K h + b (k vᵀ+v kᵀ) + c k kᵀ H + d η B + e η K H.

Divergence freedom for arbitrary h imposes a+b=0, b+d=0 and c+e=0. This permits coupling E=T only to conserved sources. Gauge invariance under δh=kξᵀ+ξkᵀ imposes a+b=0, b+c=0 and d+e=0. Exact constraint ranks are 3 separately and 4 jointly in a five-dimensional space. Normalizing a=1 gives (1,−1,1,1,−1). Exact symbolic substitution verified both identities for arbitrary k, h and ξ. Additional timelike, spacelike and null vectors passed. In a self-adjoint action these identities are related by integration by parts. Their separate ranks here describe the broader operator search. Neither identity follows merely from local event ordering or energy bookkeeping.

In harmonic gauge v=kH/2, the operator is K(h−ηH/2). Tracing and solving gives h=(T−η tr(T)/2)/K, for unit coupling and K nonzero. The one half is fixed in four spacetime dimensions under these premises. The null-pole tests below approach K=0 from an exactly conserved off-shell source; they do not invert a singular matrix on the light cone. For the established action and its gauge symmetry, see [Fierz–Pauli theory on curved spacetime](https://doi.org/10.1140/epjc/s10052-025-14083-3).

## One calibration for static and radiative observables

For static unit dust the uncalibrated mass–mass numerator is 1/2. Multiply the response by two to fix unit mass–mass exchange; choose the physical interaction sign to give attraction. The remaining tests use this same normalization. The flat reference interval, propagation speed, gravitational strength, source stress and equality of source and probe coupling are supplied. The model neither predicts Newton's constant nor selects the sign by the rank argument. The static probe exchange is a pole numerator at fixed stress normalization, not an orbital deflection measurement.

| Exact observable | Predicted after calibration | Independent linearized GR target |
|---|---:|---:|
| Static dust with unit-energy transverse null probe | 2 | 2 |
| Radiative tide, spherical spatial stress | 0 | 0 |
| Pure plus spatial stress, transverse diagonal | (2, −2) | (2, −2) |
| Mixed stress, transverse xx, xy, yy | (3, 2, −3) | (3, 2, −3) |

The radiative target is twice the spatial transverse-traceless projection, in units stripping the common wave pole and ω²/2 of the tidal curvature. Source and detector tensors are provided in exchange.py. The full three-dimensional tidal matrices, including all longitudinal components, agree exactly. Dust calibration is excluded from the four held-out comparisons. G05 independently tested finite-size spatial integrals and angular projections. G06 tests how the operator and its static normalization fix those radiative residues.

## Counterexamples and limits

- Enforcing only the divergence condition admits (1,−1,0,1,0); enforcing only the gauge condition admits (1,−1,1,0,0). Both exclusions were checked exactly.
- The G05 quarter-trace alternative can also be calibrated to static dust. It then produces transverse spherical entries (2/3,2/3) and plus entries (4/3,−4/3). Even where a breathing component vanishes, calibrated shear amplitude can discriminate.
- Under the invertible change of variables h′=h+η tr(h)/3, transforming a coupled stress insertion by the inverse adjoint keeps its physical contraction unchanged. Dust stays at 1 and the null probe at 2. Using the old readout on the new field yields 1/3 for dust but still 2 for the traceless null probe. This is a change-of-variable check on a solution and its readout, not a different metric theory.
- The supplementary operator (1+ℓ²K)E keeps both exact identities and the same massless pole residue. At ℓ²K=1 its static exchange is half the two-derivative value. This explicit fourth-derivative counterexample shows why a radiation test and long-distance calibration cannot establish the operator at every scale. Its extra pole has not been justified physically.

## Reproducibility and open mechanism

protocol.md and freeze.sha256 precede the calculation. derive.py generates the exact ranks, nullspaces and operator.json from component constraints, with no GR benchmark or radiation target in the solver. committed.sha256 fixes those output bytes before the separate exchange calculation. exchange.py independently solves all operator and gauge equations for the response, checks source conservation, and records every comparison including failed controls in exchange.csv. controls.py generates the two ablation tables. All numbers are rational or symbolic. No seed, fitted coefficient or experimental data enter.

One symbolic solver path initially encountered a zero-division error while eliminating redundant rational-function rows. The archived solver uses a nonsingular row selection at a regular sample point, solves that subsystem symbolically, then verifies every original equation exactly. No physics inputs or thresholds changed.

    sha256sum -c manifest.sha256
    python derive.py
    python exchange.py
    python controls.py

**Next test G07.** Can an explicit local event discretization support both identities, a common propagating cone and a single physical long-wavelength tensor sector? Freeze the discrete exchange and difference stencils before counting gauge modes or looking at dispersion. Test adjointness, conservation, gauge decoupling and high-frequency spurious zeros against low-frequency tensor and matter signals. Include a broken-stencil control. A lattice with Lorentz structure or coordinate redundancy inserted at the start is a conditional implementation. Emergence of the interval scale, dynamical matter backreaction and nonlinear 3+1 Einstein equations remain separate open problems.
