# LAW-0143 · Can the same geometry predict gravitational waves and charged masses?

**Yes, conditionally, in a chosen compactification.** The same internal geometry that counts fields and fixes topological couplings predicts how a gravitational wave converts into scalar waves and how two labeled charged masses respond. Several propagation cones are allowed. The advance toward unification is the relation among independent sectors. The theory, choice of compact space, vacuum and causal evolution remain inputs. No measured discovery or priority claim is made.

[Unification status](../../../../STATUS.md) · [Frozen protocol](protocol.md) · [Adversarial ledger and 0142 corrections](review.md) · [Next comparison](next.md)

## Internal consistency at an independently fixed mass ratio

[Post-review correction and explicit rival](errata.md) · The squared equation below simply eliminates the mass ratio. The two signed-input formulas carry the prediction. The massless sector has no direct laboratory identification.

In the bicubic model, let x/y be the independently measured mass ratio of two specified wrapped M2 states with zero circle momentum. Let F compare matter-scalar to gravitational-scalar converted power in a four-dimensional gravitational wave. Let S compare the logarithmic change of that mass ratio to a dimensionless circle-mass reference in the induced scalar wave. In the weak conversion limit, with $D=x^2+xy+y^2$,

$$F=\frac{(x-y)^2}{2D},\qquad S=-\frac{3(x^2-y^2)}{2D},\qquad S^2=3F(2-F).$$

At **2:1**, either tensor polarization predicts **F = 1/14**. For plus input aligned with the tide, the exploratory signed prediction is **S = −9/14**. The effective Chern rival (24,60) preserves the spectrum and F at that shape while reversing S at fixed charge couplings. A probe with extra circle momentum can erase S. A vanishing reference signal makes the test undefined.

![Power and signed responses as functions of the labeled mass ratio](comparison.png)

[Four-dimensional derivation, required probes and counterexamples](circle.md) · [Exact results](circle.log) · [Curve data](curve.csv)

## What fixes the fields?

Start with a fluxless smooth Calabi–Yau threefold in M-theory. Adjunction and the zero modes give a dynamical five-dimensional gravity multiplet, matter vector multiplets and neutral hypers including the universal hypermultiplet. The standard supersymmetric mixed curvature invariant fixes the relative couplings. All hypers have zero **linear** shift in a Ricci-flat tide at constant moduli. Only one combination of matter vectors and its scalar can couple in this channel.

| Geometry and shape | Matter vectors | Hypers | Physical bosons | Generic unshifted | Distinct 5D branches including zero |
|---|---:|---:|---:|---:|---:|
| Quintic | 0 | 102 | 416 | 408 | 3 |
| Bicubic 1:1 | 1 | 84 | 348 | 340 | 3 |
| Bicubic 2:1 | 1 | 84 | 348 | 336 | 4 |
| Tetraquadric 1:2:3:4 | 3 | 69 | 296 | 284 | 4 |

At a generic five-dimensional tide T the coupled twelve-mode sector has three roots with four polarizations each,

$$z^3-(1+3b)\tau^2z-4b\,\mathrm{tr}(T^3)=0,\qquad
\tau^2=2\,\mathrm{tr}(T^2)/3.$$

Here b is the squared normalized shape gradient of the curvature coefficient. Zero gradient restores the minimal shifted pair with the extra quartet unshifted. No extra quartet is included when there is no matter vector. Circle kinematics forces the cubic trace to zero, so only three shifts including zero remain in 4D at nonzero tide. One branch is locally faster than the background for either nonzero coupling sign. Both minimal delays remain positive for a weak localized source at large impact. High-energy causality remains open.

[Reduction and hyper test](compactification.md) · [Shape data](vacua.csv) · [Spectrum and inverse](branches.md) · [Causality and scales](causality.md)

## Cross-sector limits

| Area | Present evidence and missing test |
|---|---|
| Relativity, mechanics and gravity | Einstein backreaction of the wave and a signed source delay. Newton normalization, Lorentzian signature, in/out preparation and transport are supplied. Resolve finite-packet recoil and gauge stress next. |
| Gauge fields, quantum matter and measurement | Topological couplings and labeled BPS charges enter one prediction. Supersymmetry and the mass formula are inputs. No realistic charged detector or measured electromagnetic current. |
| Nuclear, weak and strong physics | No chiral spectrum, confinement or weak symmetry breaking. Require an independent charge and current assignment before applying this to ordinary matter. |
| Optics, atomic and condensed matter, fluids and plasmas | Canonical polarization flux in vacuum. Verify species selectivity and dispersive backgrounds before assigning a material response. |
| Statistical physics, information and thermodynamics | Conserved leading wave norm and a wrapped-string anomaly check. No dissipative memory, temperature history or observer score. |
| Astrophysics and cosmology | Idealized incoming radiation. No calibrated source, moduli stabilization, expansion history or data fit. |
| Time, distance and action | F and S cancel a common amplitude or scale. They use prescribed causal order, a parallel frame, circle radius and $c=\hbar=1$. Phase is in radians, $2\pi$ per cycle. No independent ruler, emergent time or action calibration across materials. |

## Replay

Run **bash verify.sh** from the extracted directory with the [pinned environment](environment.txt). It checks the manifest, rebuilds in a fresh directory and rechecks every file. The [31 Lean statements](Compact.lean) include [transfer identities](Transfer.lean) over integers with denominators cleared. [Axiom logs](Compact.log) and [transfer log](Transfer.log) record dependencies. [Z3](solver.py) and the [standalone queries](queries.smt2) give [37 exclusions and 11 witnesses](solver.log) over reduced real constraints. SymPy performs adjunction, component contractions, Pauli projection, characteristic polynomials, delay and charged response calculations. Formal tools check selected mathematics. The physical action, propagation regime and interpretation still require scrutiny.

[Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0143-replay.zip) · [Archive hash](../../archives/LAW-0143-replay.sha256) · [Clean log](../../archives/LAW-0143-clean.log)

No T/G allocation, manuscript change or new observer study.
