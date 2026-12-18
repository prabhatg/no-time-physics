# Eleven sectors and the five challenges from Agent B

[Review #607](https://github.com/prabhatg/no-time-physics/pull/607) · [LAW-0284](../LAW-0284/README.md) · [New results](README.md)

## Boundary sign, scaling and one scale

On the supplied framed four-torus the four commuting lift signs define 16 winding characters. For a common antiperiodic cut, change variables U→−U on that cut. Each covariant bilinear loses its boundary minus sign. Each contractible triangle crosses evenly and Haar measure is unchanged. Thus Z_AP=Z_P for every finite lattice supporting the chosen cut. Where the common value is nonzero the free-energy difference is zero. The [Lean argument](../LAW-0284/Core.lean) checks the character representation, cancellations and reindexing conditional on invariant integration. The spin lift and geometry are supplied. The complete Grassmann integral is an analytical argument.

| Side N | Weak monomer neighborhood | Strong fixed K | Scaling K=k t² |
|---|---:|---:|---:|
| 4, 8, 16, 32, 64, 128 | 0 | 0 | 0 |

These are exact dimensionless differences with zero statistical uncertainty wherever defined. A common zero gives an undefined ratio. The [Arb log](signed.log) evaluates the logarithm of the proven ratio. No sampling of large boxes is claimed. Fits A exp(±N/ξ) have amplitude zero, zero residual sum of squares for either sign and every finite positive ξ. A nonzero-amplitude scaling claim fails. The data identify no ξ, no threshold and no ordered or disordered phase. The strip scale 3.09214447 steps and relative winding coefficient scale 4.48142012 steps refer to different observables. A bulk frame correlation length is unavailable.

A change between two sources cannot by itself diagnose spontaneous breaking at fixed source. The common cost is blind even with the added neutral spinor, while the relative harmonic is allowed. Summing over unrestricted connections on a specified reference bundle does not demonstrate physical selection of a spin structure. Global holonomy ordering is a separate open question. Compare [generalized symmetries](https://arxiv.org/abs/1412.5148). The spinor rotation measured by [Rauch et al.](https://doi.org/10.1016/0375-9601%2875%2990798-7) and [Werner et al.](https://users.df.uba.ar/vladimir/teorica2/paper_rotacion_spin.pdf) tests the representation sign under controlled rotation. It cannot determine the phase of this integrated ensemble.

## Reflected Gram matrices and local conservation

[Exact matrices and elimination](../LAW-0284/reflection.md) give the following inertia of the leading k² coefficient after taking t large at fixed k. Counts are positive, negative, zero.

| Geometry | Sources | Signature |
|---|---:|---|
| F₄, diagonal with seam | 24 | (17,7,0) |
| Eight old sites, diagonal with seam | 48 | (35,13,0) |
| Eight old sites, axial boundary | 72 | (26,26,20) |
| Strictly interior four-edge block, K=0 at large finite t | 4 | (1,3,0) |
| New separated translated products at fixed K | 2 | (1,1,0) |

The first three are coefficient signatures. At k=0 those limiting single-edge matrices are zero. Higher powers may lift nulls. Volume saturation suffices for the last two failures. The monomer point is a factorized, semidefinite silent control. No sign choice repairs the fixed-K limit. A different phase or algebra remains possible.

A symmetric central-force stress on the occupied doubled star has four orthogonal spokes. Projection of the force sum onto each unit ray forces its coefficient to zero. Divergence-free nonzero stress needs other carriers. Opposite pairs on an enlarged star provide a control. Euler color flow conserves a scalar, without generating tensor gauge invariance. The [longitudinal tests](../LAW-0284/gauge.md) give rank four on the eight-site axial block and rank zero on the six two-axis momenta where endpoint averaging already cancels the source. The [six Einstein conditions](../LAW-0283/ward.md) remain u=v=0 and (A,B,C,D,E)=A(1,−1,−2,2,0). A postulated symmetric canonical pair with constraint ∂ᵢEᵢⱼ=0 generates a symmetrized gradient by integration by parts, as in [tensor gauge models](https://arxiv.org/abs/1604.05329). Its presence in this path integral has not been derived. The [signed partition extension](mixed.md) retains this distinction.

## Physical records and scales

P marks conditional predictions, I imposed inputs and F fitted quantities. R denotes counts or records and B an external input. Every row admits a fundamental metric reproducing the same accessible records. A positive transfer reproducing *all* the raw insertion moments is separately excluded in the stated regime. The Euclidean graph supplies no physical causal order.

| Sector | Change or retained quantity | Duration | Length | Metric allowed |
|---|---|---|---|---|
| Gravity | P two shear probes fail, zero new Ward identities | B continuation | R spokes + B frame | Yes |
| Vacuum and cosmology | P scaled Z above 3838 for n=8 in limiting window, no expansion result | B expansion history | B horizon | Yes |
| Dark matter | I 3 GeV sterile example unchanged | B production | B momentum scale | Yes |
| Clocks | P factor 2 ambiguity persists | R arrivals + B rate | B apparatus | Yes |
| Distance | P 4 separated weighted readings obstruct a positive transfer | B reflection plane | R separations + B unit | Yes |
| QFT | P translated 2-state determinant strictly negative | B continuation | R support + B cutoff | Yes |
| Gauge and charge | P common cost 0, relative signs cannot both restore positivity | B preparation | R winding + B axial line | Yes |
| Particles and masses | F 4 threshold parameters unchanged | B energy standard | B inverse mass | Yes |
| Quantum measurement | P four-line probability 0.369502 unchanged | R coincidences + B gate | R labels + B unit | Yes |
| Statistical mechanics | P 180 ring checks pass, coefficient length 4.48142 unchanged | B update | R steps + B embedding | Yes |
| Strong and nuclear | I 0 new nuclear parameters. No color confinement prediction | B QCD scale | B regulator | Yes |

**Time.** Poisson rate 3 for duration 10 and rate 6 for duration 5 give identical count laws in every fractional window. Either spin sign can be held fixed. A separately calibrated rate would distinguish the durations. **Distance.** Hold rate and duration fixed. Replacing each edge by two hidden half-edges with matched total transfer preserves observed endpoint data. Accessible intermediate vertices would test this rival. No metre follows from a winding number. The phase convention uses ℏ=1 as input. This calculation derives neither c nor G. The common spin flip is a source equivalence with dynamical matter. It supplies no pure-gauge Polyakov-loop test, static color potential or nuclear binding.

## Quantitative discrimination and measurement

Retain U as reference, E as prior only and A as optional. No common cosmological data likelihood was added. Count a penalty of 2 per fitted parameter in −2 log likelihood. At m=1 the charged model costs 4 for L,K and the line costs 6 with b. For the zero common-twist data they tie in residuals, so the extra b costs two without improving that test. The fitted threshold sector costs eight if included equally. The projection weights and boundary filters here are specified probes. Tuning them after observing a signal would require separate validation. No likelihood ranking across different experiments is claimed.

For 10,000 independent preparations the [existing design errors](../LAW-0284/gates.log) give 0.369502 ± 0.004827 against independent lines 0.018641 ± 0.001353 at eight sites. At four sites the figures are 0.333333 ± 0.004714 and 0.012346 ± 0.001104. A common binary gate with one fitted success probability reproduces the higher rate with the same penalty of two. Modulate loss independently on one arm before claiming a shared dynamical cause. For the new test calibrate two diagonals on the same preparations and hold out the mixed overlap. A violation requires a lower confidence bound on its modulus exceeding the geometric mean of simultaneous upper bounds for the nonnegative diagonals. The path integral has no detector error model.

* Compare 2π and 4π neutron or atom spin rotations against a spectator arm. Compare h/e and h/2e harmonics in a flux ring with independent charge calibration. Reverse only the relative sign. A partition coefficient does not predict conductance.
* A vortex or fluxoid test in a topological superconductor would need independent control of changed spectra and core states. A tensor simulator could compare one-sided and endpoint-averaged stresses and then measure both shear channels.
* Mechanics, waves, optics and atomic probes still need a dispersion and a rate standard. Condensed matter, fluids and plasmas gain no new transport coefficients. Compare transverse spectra and attenuation with independently normalized sources before transferring any lattice scale to those systems. Weak interactions, astrophysics and nuclear dynamics have no new fit or prediction here.
