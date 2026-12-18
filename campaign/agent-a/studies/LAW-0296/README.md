# LAW-0296 · Can checkerboard symmetry and a positive quantum theory coexist?

**The checkerboard removes the leading dispersion error. A single Wilson spinor with finite-range radial hopping cannot keep both the symmetry and a positive reflected norm under the assumptions below.** A less symmetric repair is positive in the free theory. Its unwanted dispersion term returns with a calculable minimum. A separate charged scalar calculation passes the positivity test and predicts a sign reversal in a transverse photon response. These are mathematical model results. No new particle, astronomical signal or unified dynamics of gravity has been established.

## Predictions and parameter ledger

Read [B #629](https://github.com/prabhatg/no-time-physics/pull/629) before starting, replayed [parent #628](../LAW-0295/README.md) including Lean and incorporated [B #630](https://github.com/prabhatg/no-time-physics/pull/630) when it arrived. The frozen sequence is [checkerboard tests](forecast.md), [scalar probe](probe-plan.md), [physical hypercubic comparison](physical-plan.md) and [threshold scaling](scaling-plan.md). The odd polarization zero, general positivity obstruction and repair family are follow-up findings. They were not preregistered. The normalizations below use integer coordinate spacing a, so the D4 link has length $\sqrt2 a$.

Compare $2p-2\Delta\ln L$ with p new continuous parameters beyond calibrated charge, light mass, gravitational normalization and units. Only equal-likelihood costs are available. Specified reference spacings, orientations, masses and hoppings are inputs. Count a freely inferred orientation by its additional angles. U remains the unimodular reference, E a prior and A optional. The sterile 3 GeV mass is imposed. Four historical fitted thresholds keep penalty 8. The manuscript remains on hold.

| Candidate | Cost if fitted | Forecast and decision |
|---|---:|---|
| Relativistic baseline | 0 | No lattice vacuum dispersion, still viable |
| Paired local field | 4 for M,g | Conditional short force range under PeV mass assumption. Faster front |
| Hypercubic Wilson | 2 for a | Unequal tree quartics. Axial conversion proxy $1.878\times10^8$ GeV |
| Hypercubic matched field | 2 for a, +2 per free critical term or tilt | Leading common speed survives. Physical two-momentum mismatch survives. Emission proxy $3.96\times10^8$ GeV at zero tilt |
| D4 triangle gauge and Wilson spinor | 2 for a, +2 if Wilson weight free | Predicted zero quartic and nonzero sextic split off axis. Rejected by spinor positivity |
| D4 with split second shell | +2 for mixture | Free positivity recovered, quartic returns |
| D4 with charged scalar instead | +2 if hopping free | Nonzero pole shift at fixed hopping at both momenta. No spinor supplied |
| Strict spatial walk | 2 for a at fixed step ratio | Six opposite pairs limit desired modes to one sixth |
| Poisson order | 2 for free density | Lorentz invariance in distribution, no deterministic preferred-axis threshold from sprinkling alone. Dynamics and locality open |

## What changed

1. [Symmetry and one-loop protection](symmetry.md). The order-1152 group leaves only one transverse quartic after imposing the Ward identity. For invariant analytic projections the hypercubic log difference 14/15 becomes exactly zero. The [full 12-link gauge Hessian](gauge.md) gives a positive sextic $(1-\sum n_i^6)/240$ in squared energy. The nearest spinor coefficient is sixteen times larger. Both vanish on axis. The resulting formal off-axis channel is charged-particle emission. Matching positive sextics by itself would still permit excess splitting energy.
2. [Reflection obstruction](positivity.md). The triangle gauge sector has a positive two-layer transfer. The [nearest spinor](rival.md) has a negative spectral weight. The analytical extension covers finite-range, translation-invariant, point-symmetric scalar plus radial vector hoppings of one free Dirac spinor with the stated gap or unique Dirac zero and standard site reflection. It covers both normal classes. A less symmetric free family passes at $t\ge1/(7+\sqrt{57})$ with axial quartic magnitude at least 0.183278. General matrix-valued and infinite-range actions remain open.
3. [Two physical momenta in the original theory](energy.md). B correctly identified the earlier second subtraction point as the same log. With rest mass .1 in lattice units, one tilt fit at k=.3 leaves a **−0.000328206** normalized response at k=.6 in direct one-loop integration. The soft matching changes the log scale near threshold and keeps the common quartic on all external legs. The zero-tilt and retuned channel estimates are conditional perturbative extrapolations.
4. [Positive matter control](gaugeodd.md). A nearest-link complex scalar with $\kappa=10^{-6}$ has a positive Gaussian action since $24\kappa<1$. The coordinate-plane argument for [gauge transfer](gauge.md) extends by conditioning also on the plane scalar values. At one scalar loop all path lengths are included or bounded. One polarization has an exploratory zero between k=1.46380 and 1.46383. The other stays negative at both frozen points. The absolute effect is tiny. This does not solve the fermion problem.

![Arb enclosures for the two normalized pole responses](response.svg)

5. [Gravity, instruments and information](records.md). At order $a^2$ the static and delay anisotropies both disappear. The point-source $a^4$ potential changes sign between the axis and face. Unknown source response, lag and scale can mask the signatures.

## Eleven sectors

P marks a conditional calculation, I an input and F a historical fit. R means counts or records and B means background dynamics, geometry or calibration. The last column asks whether a fundamental metric can retain the same records.

| Sector | Change or carry | Duration | Length | Metric allowed |
|---|---|---|---|---|
| Gravity | P axial potential coefficient −1/12 at fourth order in a for the shared scalar constraint | R phases + B lapse | R offsets + B kernel | Yes |
| Vacuum and cosmology | P body delay coefficient −1/108 at fourth order. No change to expansion | R arrivals + B emission history | B cosmology | Yes |
| Dark matter | I 3 GeV unchanged, no stable doubler abundance | B production | B geometry | Yes |
| Clocks | P positive gauge transfer spans 2 layers. No unique tick | R updates + B slicing | R layers + B units | Yes |
| Distance | P leading hypercubic axis ratio +1 becomes undefined at order two on D4 | R echoes + B gates | R sites + B spacing | Yes |
| QFT | P 0 allowed anisotropic quartics in the tested D4 projection. Single-spinor obstruction | B reconstruction | R Fourier modes + B lattice | Yes |
| Gauge and charge | P positive normalized loop shift .0074843 for one polarization at π/2 | R phase + B propagation | R momentum + B units | Yes |
| Particles and masses | P 72 naive zeros, 1 free overlap zero. F four thresholds unchanged | B energy units | B cutoff | Yes |
| Quantum measurement | P 0.050449 earlier synthetic triple ceiling retained | R starts + B gates | R channels + B apparatus | Yes |
| Statistical mechanics | P at most 1/6 of spatial walk modes on target band | R steps + B update | R hops + B graph | Yes |
| Strong and nuclear | P 32 triangles per site. Earlier −.00261633 unchanged, no color spectrum | B transfer | R faces + B spacing | Yes |

**Time.** The choice of normal and state supplies a direction. Equal-weight Euclidean directions and a positive two-step transfer do not select elapsed time or resolve a factor-two hidden clock rate.

**Distance.** Counts supply relative displacements. Recovering a in meters still needs physical standards. Fisher rank deficiency survives combining cutoff and timing if a common amplitude floats. Neither emergence test rules out a fundamental metric.

## Verification and limits

* **Lean proved** [38 declarations](Checker.lean) with [axiom report](Checker.log), including the explicit 24-root fourth and sixth moments, algebraic threshold bounds, cubic harmonic and finite elimination steps. The group order arithmetic assumes the classification. The Hankel and support reduction, field theory and transfer arguments are analytical.
* **Certified** [17 Z3 exclusions and 8 witnesses](gates.log), [SMT inputs](smt/), exact [group](group.log), [gauge](gauge.log), [spinor](rival.log) and [support](support.log) computations. Arb [closed paths](paths.log) and [independent differentiation](gaugeodd.log) bound the scalar-loop remainder. The [static derivatives](records.log) are exact and the walk examples numerical.
* **Numerical** [on-shell integrals](onshell.log) and [threshold search](threshold.log) except marked Arb values. Finite refinements are convergence checks. The physical reviewer derived the transverse Schur complement and independently reproduced the loop with a second polarization. The mathematical reviewer checked the moment argument, proposed the positive repair and independently reproduced the emission threshold. A preliminary two-shell idea omitted diagonal hops required by the symmetry. It survives only as the less symmetric rival. We retain the failed spinor as a diagnostic, not a prediction of nature.
* **Prior work** includes [Celmaster's triangle action](https://doi.org/10.1103/PhysRevD.26.2955), [QCD on the 16-cell honeycomb](https://arxiv.org/abs/2512.10604), [Kulkarni's reflection analysis](https://www.idrive.com/ssmtheory-physics/reflection-positivity-on-the-d4-lattice) and the [Poisson theorem](https://arxiv.org/abs/gr-qc/0605006). No priority claim.
* **Replay** with Python 3.12, [packages](requirements.txt), Lean and Mathlib 4.19.0 and Z3 4.15.4. Set MATHLIB_ROOT to the built tree and run **bash verify.sh**. The optional flag **--skip-lean** omits recompilation. The [manifest](MANIFEST.sha256) covers study files. Earlier studies are linked in the repository.

**Next test.** Does the exponentially local D4 overlap candidate actually have positive site-reflected covariance? Compute pole and cut weights for both normal classes. Compare against a reflection-compatible blocking of a continuum field and a finite multiplet with nonradial matrix hopping. Retain the gauge-invariant scalar response and check the spinor sextic only for a surviving candidate. Nonlinear gravity and the signed compact bulk remain open.
