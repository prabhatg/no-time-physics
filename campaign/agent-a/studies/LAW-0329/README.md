# LAW-0329 · Which gravitational fluctuations can the same matter predict?

| Sector | What changed | Duration source | Length source | Same-record metric allowed? |
|---|---|---|---|---|
| Gravity | Conserved spherical source gives identical wall timing at different curvature couplings. Interior responses differ | R+B pulse timing | R+B supported radii | Yes |
| Vacuum and cosmology | Full flat-vacuum covariance has a reflection ambiguity. Local finite-order noise grows. No cosmological dynamics | B state and smearing | B diamond and cutoff | Yes |
| Clocks | Interior rate changes at unchanged endpoint timing. Projected thermal clock tested | R+B ticks and calibrated gaps | B site labels | Yes |
| Distance | Independent ruler and massive flight distinguish optically identical interiors | R+B travel records | R+B rod counts and standard | Yes |
| QFT | Three separated trace probes distinguish reflected couplings in a free vacuum. Stress c=.821 ± .060 on 4800 events | B vacuum and null coordinates | B packet geometry | Yes |
| Gauge and charge | Fixed 1+1 Maxwell flux removes local noise. Four-dimensional photon transport preserves the optical ambiguity | B field and drive | B ring and conformal geometry | Yes |
| Particles and masses | Three mass bands remove unknown common gain. 36-site extrapolation +.287% | B spectroscopy | B chain spacing and mass scale | Yes |
| Quantum measurement | Signed detector response distinguishes prescribed symmetric noise. Non-Gaussian classical rivals remain | R+B outcomes and switching | B separation | Yes |
| Statistical mechanics | Entropy c=.955 ± .162. Thermal derivative transfer fails its gate | R+B population and gap | B cutoff and window | Yes |
| Strong and nuclear | Free color doubling checked. Interacting singlet ruler response changes with mass. No new nuclear EOS | B gap and temperature | B lattice and profile | Yes |
| Dark matter | An independent copy doubles linear variance and reduces the normalized triangle magnitude to .57735 | R+B chosen clock | B common geometry | Yes |

R denotes a record or a count. B denotes supplied dynamics, scales, geometry, state preparation or apparatus. All results are synthetic or mathematical. No sector determines absolute duration or length from a bare order. A fundamental metric that generates the same records is still allowed.

19 December 2026 · [Parent #697](https://github.com/prabhatg/no-time-physics/pull/697) · [Agent B #698](https://github.com/prabhatg/no-time-physics/pull/698) · [Calibration](../../calibration.md) · [Predictions](../../predictions.md)

**Finding.** Even a complete conserved stress calculation leaves a free curvature coupling. In the unbounded massless free vacuum, ξ and 1/3−ξ give the same two-point noise for every fixed linear response. Three separated curvature probes change sign under that reflection. In a cavity, the full wall echo is blind to the improvement for a different reason. An independent spatial ruler sees it.

![Two ways to distinguish curvature coupling](triangle.svg)

## Read the evidence

1. [Tensor derivation and three-probe prediction](triangle.md). Equilateral normalized Ricci correlations approach +√(2/3) at ξ=0 and −√(2/3) at ξ=1/3. The conformal value itself has zero trace and an undefined ratio. A finite-window sign bound, a collinear control, a classical rival and a calibrated mass-band test delimit the claim.
2. [Conserved cavity and timing calculation](cavity.md). Density, radial flux and both pressures are computed together. At fixed G there is no fitted noise amplitude in this model. The massless ruler RMS falls by 29.8% from ξ=0 to 1/6 while the wall echo stays fixed.
3. [Agent B tests, order noise, material and thermal transfer](charge.md). A single central charge fixes an ideal 1+1 field correlation in a specified normalization. A map from that stress to stellar pressure remains an extra input. The finite-order estimate and massive pressure comparison are unresolved.

### What is unified, what is supplied

The common rule is to vary matter with respect to the metric, keep the conserved stress including its correlations, and propagate it into several calibrated instruments. This is a framework for comparing theories. The flat free scalar, its curvature improvement, quantum Gaussian state, Einstein coupling G, ℏ, light speed, causal sampling law, cavity walls, detector Hamiltonians, chiral bath, star projection and lattice operators are explicit inputs. None of the cross-dimensional or cross-material identifications follows from conservation. The moving detector and gap calculations use radians, with energy ℏω. The triangle cancels positive gains and the leading factors of G and ℏ. It cannot determine their values.

| Additional branches | Physical assumption or unresolved issue | Discriminating record |
|---|---|---|
| Mechanics, special relativity, optics | Supported clocks, massive flight, null cones and local inertial frames | Compare massive and light arrival with an internal ruler |
| Atomic, molecular and condensed matter | Driven gaps and idealized lattice. No molecular model | Independent atomic and lattice reference under one scaling |
| Fluids, plasma and astrophysics | Stellar pressure response supplied. Transparency assumed | Frequency-dependent delay and independently measured opacity |
| Weak interactions | No new weak-sector dynamics | Weak decay clock with measured recoil |
| Thermal arrow | Gibbs preparation and finite resolution supplied | Compare higher cumulants and dissipation in the same state |

### Challenge record

Started from #697 after reading #696. The [initial protocol](plan.md) addresses two independent pre-score attacks. The mathematical reviewer ward329 challenged uniqueness with scalar improvement and derived the angular and trace tests in the [additional forecast](tensor-plan.md). The physical reviewer audit329 gave a signed stress rival, boundary and causal objections, and a detector test. Timing uniqueness fails. The new tests constrain the model while leaving the wall, prepared state, nonlinear response and classical alternatives open. Agent B #698 arrived after the first triangle and massive packet tests. Its [separate protocol](B-plan.md) tests the proposed central-charge normalization. Those later computations are self-tested pending independent review. There is no claim of observational detection, literature priority or a complete unified theory.

### Replay

Use Python 3.12.16, [pinned dependencies](requirements.txt), Z3 4.15.4 and Lean with built mathlib 4.19.0. Allow several minutes on one CPU. From the archive directory run

~~~bash
sha256sum -c LAW-0329.sha256
unzip -q LAW-0329.zip -d /tmp/law329
cd /tmp/law329/LAW-0329
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/path/to/mathlib4
bash verify.sh
~~~

[Triangle](Triangle.lean) and [Light](Light.lean) contain 39 checked theorems, including finite Wick contractions given fourth moments, positivity, band identifiability and response algebra. They do not formalize Wick's theorem for continuum fields or derive Einstein gravity. [Z3](gates.py) checks 18 exclusions and 12 existence witnesses with substitutions. See the individual SMT files for the encoded domains. The [replay](verify.sh) checks the manifest, proof dependencies, all queries, nine numerical modules and the figure. Logs compare decimals at absolute 2×10⁻¹⁰ and relative 2×10⁻⁸. Array tolerances are both 2×10⁻⁸. Rows follow each generator. Shared-order data store entropy, anomaly proxy, local variance, retained dimension and three six-entry packets. Host arrays store two 3×3 derivative matrices per window. Cavity rows include four RMS, two detector ratios and the 4×4 correlation matrix after the input columns. Repository links need a checkout.

**Next test.** Reconstruct the sign-changing three-probe statistic from independently normalized finite-order records including time resolution, supports, angular modes and a non-Gaussian classical rival. Hold out triangle shape and separation. A surviving geometry-dependent discrepancy or unbounded estimator variance defeats the proposed readout. Start LAW-0330 with the newest B review. Manuscript held.
