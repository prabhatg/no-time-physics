# LAW-0189 · A common Euclidean curvature can hide different real-time fronts

**At m=.1 the free neutral pair has ballistic speed .93806933118 and the photon has speed 1.** The low pair threshold instead gives curvature speed 1.00000439414. Both local retarded commutators have arbitrarily early tails at arbitrarily large separations. A 1% common ballistic-speed test fails in this positive Gaussian reference. The two ballistic speeds approach equality as the free gap closes. Their equality in the interacting model remains unresolved.

[Pre-score protocol](design.md) · [Analytical derivation](derivation.md) · [Positive spectral and finite-box rivals](rivals.md) · [Additional protocol](extension.md)

## Three questions about propagation

The reference uses two independent equal-mass flavors from the positive face rule at trivial connection and the linearized fine Wilson photon. Its Hamiltonian is the continuous-time logarithm of the positive transfer. The local Hermitian flavor-exchange operator creates a neutral two-line spectrum. Both transverse magnetic polarizations have positive weight. These are explicit Lehmann representations. A winding projection, compensated charge or single isolated neutral pole is not assumed.

1. **Low momentum.** The pair threshold near zero is 2E(P/2). Its squared-energy slope reproduces the single line even though the local operator sees a continuum.
2. **Strict support.** At every positive even axial separation the right derivative of each retarded response at t=0 is strictly positive. At separation 2 the pair and magnetic slopes are .00195515 and .00066057 in their respective canonical normalizations. At separation 8 they are 5.22×10⁻⁹ and 1.53×10⁻¹². A detector cutoff can hide the response. The proof by positive Fourier coefficients is independent of that cutoff.
3. **Ballistic front.** Outside every strictly faster cone the response decays more rapidly than every inverse power of time. Arbitrarily close to the front from inside, a smooth spectral window isolates a nonzero stationary contribution. This gives the sharp outer speed of the vacuum commutator. The largest group speed is attained on a body diagonal for the massive face line. Both constituents must reach the same receiver. Their velocities do not add. The brightest part of a pulse depends on the packet and has no universal velocity.

| Mass input | Low threshold curvature speed | Pair ballistic speed | Photon ballistic speed |
|---:|---:|---:|---:|
| .2 | 1.00006798 | .88518465 | 1 |
| .1 | 1.00000439 | .93806933 | 1 |
| .05 | 1.00000028 | .96786144 | 1 |
| .025 | 1.00000002 | .98363320 | 1 |
| .01 | 1.00000000 | .99338142 | 1 |

[Exact rational isolation](velocity.log) bounds the global maximum at each tested mass. The small-mass front is 1−2m/3+O(m²). This is a Gaussian scaling result with no fitted speed. [Quadrature checks](tails.log) give retarded responses at t=1 and initial slopes on three meshes. Values below 10⁻¹³ in the direct t=1 sum should be treated as unresolved.

## What the sampled data cannot decide by themselves

- **Finite lags.** For the local vacuum pair at every total momentum, a positive spectral completion can preserve any finite initial list of Euclidean lags and the entire lower edge while adding a ballistic branch of speed √3. The [numerical test](adversary.log) matches lags through 4 and 8 to absolute errors below 10⁻⁶⁵ in spatial boxes. This is a different spectral model. It is not an alternative derivation of the chosen microscopic action.
- **Finite sides.** A spatial plaquette difference over 48 fine links vanishes exactly on every compact configuration at the actual L=4,6,8, at any period and either β. As a positive slice potential it preserves time transfer positivity. On the infinite lattice its free transverse branch retains infrared speed one and has group speed 6.61871 at a specified momentum. It explicitly abandons short range and time-space permutation symmetry. An L=10 check [distinguishes it](aliases.log). Those microscopic assumptions therefore matter in addition to measured agreement.

## Scope, time and distance

The selected Euclidean transfer defines continuous time by an external choice of continuation and unit spacing. The ballistic limit uses unbounded observation time. It does not establish an emergent clock. Lengths use the supplied spatial lattice metric and the half-link to coarse-link ratio. No independent ruler has been derived. A fundamental metric remains allowed. Neither these free calculations nor the positive rivals establish a physical single-charge pole, a universal interacting speed or a response of the Lorentzian order.

The [LAW-0188 contour results](../../LAW-0188/photon/README.md) remain adverse. Strict precedence held there under fixed wiring but the passive contact was an input, the order model lost vacuum response, and the vacuum-capable rivals produced timelike tails. The [LAW-0187 direct-link work failure](../../LAW-0187/control/README.md) also stands. Here the positive Euclidean transfer gives a different dynamics with spacelike tails at finite lattice spacing.

## Reproduction

Run `bash cone/replay.sh` from LAW-0189 with Lean 4.19 and the parent requirements. [Lean](Cone.lean) checks seven discrete algebraic or arithmetic statements. [Z3](audit.py) checks twelve real reductions. [Velocity isolation](velocity.py), [commutators](tails.py), [positive moments](adversary.py) and the [compact-volume test](aliases.py) regenerate the recorded logs. The analytic continuation, oscillatory integral arguments and scaling results are proved on paper here. They have not been mechanized.
