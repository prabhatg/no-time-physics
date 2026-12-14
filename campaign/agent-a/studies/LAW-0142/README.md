# LAW-0142 · Can one corrected geometry carry gravity, light and matter?

[Current one-page status](../../../../STATUS.md) · [Revised plan](plan.md) · [Challenge ledger](review.md)

**[Post-review corrections on conversion, causality and scope](errata.md)**

**A single corrected cone fails in the five-dimensional model. A more restrictive pattern survives.** When the graviton and its gauge partner propagate across a vacuum gravitational wave, the eight physical bosonic modes split into two groups of four. A scalar creates a structural obstacle to keeping just those two branches. This is a conditional analytical prediction, with no claim of experimental discovery or priority.

## A · Close the weak probe line

In the rigid D3/D7/O7 model the relative scalar gap is $G(0)=-2+\delta_N/2$ under the stated regularity assumptions. The [crossed calculation](crossed.md) gives the mixed coefficient expected from

$$\delta_N=-\frac{32(1+2\ln2)}{3\pi^2}(N+1)g^2+O(g^4).$$

Only the sum in fixed physical canonical variables is coordinate independent. **87.14%** comes from converting the kinetic normalization. The remaining **12.86%** vertex passes a reconstructed [SU(n) benchmark](benchmark-results.md) at six ranks including the different large-n power laws. Only poles and rank scaling are published comparisons. The finite values reconstruct regulator factors omitted in the published comparison. They do not independently verify the whole USp vertex, which still lacks a second-gauge on-shell calculation.

At sufficiently weak coupling either sign of a small correction leaves the gap negative. The sign determines which way it moves. At finite string scale the classical brane term selects a more probe-localized mode. The example with one spectator and string coupling .01 crosses at roughly **0.061–0.064** in normalized separation, from disk plus loop to a conditional insertion of the rigid correction. This is truncation sensitivity. The sign is regime dependent. [Roots](roots.log) · [Nonforward obstruction and angular prediction](scattering.md)

## B · Dynamical gravity

Use a separate known action, minimal ungauged five-dimensional supergravity with its supersymmetric curvature-squared invariant. The Einstein and gauge fields are dynamical and mix in a freely specified incoming gravitational wave that solves the background equations. There is no identification between its graviphoton, the rigid probe photon and measured electromagnetism. No compactification relating their couplings has been established.

For the real traceless three-axis tidal tensor T, the first-order correction to the physical wave operator is $4\alpha M(T)\partial_v^2$ where $\alpha$ is an unknown length squared. One branch is locally superluminal relative to the background for either nonzero sign of the coupling. Both the direct variation and a separate spin-3/2 construction give

$$M(T)^2=\frac23\mathrm{tr}(T^2)I_8,\qquad \mathrm{tr}M(T)=0.$$

Thus the characteristic shifts are $\pm\sqrt{2\mathrm{tr}(T^2)/3}$ in units of the common factor for a counterwave. The two shifts coincide at zero correction or zero tide. Co-propagation removes the shift. A generic incoming photon samples both branches. Omitting the mixed Chern–Simons term can turn two distinct shifts into eight. Conversely the two-branch condition fixes the relative curvature, gauge and mixing coefficients up to orientation in the tested three-operator class.

![Corrected propagation branches and conversion weights](branches.png)

[Field equations and inverse test](gravity.md) · [Tensor checks](gravity.log) · [Independent spin construction](multiplet.log) · [Figure data](branches.csv)

**Conversion and phase.** For a weak pulse with fixed axes and tides proportional to $(1,-1,0)$, three orthogonal graviphoton inputs give graviton conversion weights in the ratio **1 : 1 : 4**. At small angle this follows from covariance whenever mixing is present. Even the finite-angle law admits a rival with different phases. For any fixed tidal shape the small-angle average conversion is half the squared pulse angle, where the eigenphase split is twice that angle. Reversing the species gives three tenths instead, consistent with counting all incoming modes. These are flux predictions in the stated low-energy geometric-optics window. No detector, universal front speed or UV causality result follows.

## Limits of the two-branch ansatz

A freely propagating scalar adds an unshifted branch. In a bosonic rival with a scalar coupling to Gauss–Bonnet, a generic tide gives **five distinct shifts**. The [matter calculation](matter.md) gives the cubic that predicts the extra three and a counterexample to testing only axially symmetric waves.

More generally, assume a finite positive-norm space of massless bosonic polarizations in five dimensions and a self-adjoint rotation-covariant correction linear in the tidal tensor. Two shifts at even one tide with three distinct eigenvalues force a five-generator Clifford algebra. Its rotation content requires a spin-three partner for every spin-zero polarization. With spins at most two, only repeated spin-one plus spin-two pairs can have that spectrum. This excludes a route to universal propagation in this class. A unified action can still have several propagation cones.

## What this changes across physics

| Area | Evidence and supplied ingredients | Next measurement or failure test |
|---|---|---|
| Gravity and relativity | Dynamical five-dimensional metric, Lorentzian signature and Newton constant supplied. Curvature response derived in an EFT | Check all polarizations of one nonaxial wave and control focusing |
| Gauge fields, waves, mechanics and optics | Calibrated tidal phase predicts conversion. Total canonical flux is conserved | Measure conversion by input axis and reciprocal channel |
| Quantum matter and particles | Supersymmetry supplied. A scalar changes the branch count in an explicit action | Add a consistent dynamical matter multiplet and measure the cubic shifts |
| Strong, weak and nuclear forces | SU(n) benchmark tests tensor and color bookkeeping. No Standard Model matching | Identify a charged current and separately test a weak or confined channel |
| Atomic, molecular and condensed matter | Spin-3/2 quadrupole algebra has a material analogue. No material parameters predicted | Test the normalized five-generator algebra in an independently calibrated quartet |
| Fluids and plasmas | No transport equation, absorption or plasma dispersion | Vary density and polarization before attributing delays to curvature |
| Statistics, thermodynamics and information | Flux weights are conditional on preparation. No entropy production or physical memory demonstrated | Independent coverage and loss accounting before inferring a record advantage |
| Astrophysics and cosmology | Ideal sandwich wave only. No cosmological boundary conditions or fitted source | Require a four-dimensional mapping and an independently measured tidal history |
| Time, distance and action | Prepared order and orientation, $c=\hbar=1$ and calibrated rulers supplied. No emergent time identified | Test a phase ratio per independently calibrated action across materials. One cycle is $2\pi$ radians |

The pulse-order calculation distinguishes noncommuting dynamics. It still assumes causal order and prepared radiation. There is no new observer score. The manuscript and apparatus remain on hold. All historical identifiers are retained.

## Reproduction

From the unpacked study run **bash verify.sh** in the [listed environment](environment.txt). The clean run checks 55 Lean statements and 70 standalone Z3 cases (58 exclusions and 12 witnesses) as well as the symbolic and numerical checks. The formal results cover the reduced algebra and logic. The action, tensor identification and representation argument require independent physical and mathematical review.

[Manifest](MANIFEST.sha256) · [Replay archive](../../archives/LAW-0142-replay.zip) · [Clean log](../../archives/LAW-0142-clean.log) · [Next falsifier](next.md)
