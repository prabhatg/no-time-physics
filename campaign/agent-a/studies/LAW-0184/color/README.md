# Color and heat in three spatial dimensions

**A neutral meson moves in the full finite-box calculation. Its energy splitting changes under a quark axis perturbation.** Neither this measurement nor perturbative attraction establishes a universal limiting speed. A separate thermal rival exactly matches the heat capacity at every temperature yet fails a staggered density test.

[Initial design](design.md) · [Gauge and quark perturbations](extension.md) · [Agent B extension](review.md) · [Rows and scores](score.log) · [Analytic controls](controls.log) · [Speed and thermal output](review.log)

## One interacting color and electric ensemble

Work at infinite bare color coupling, a tractable endpoint. The periodic 4⁴ links carry a compact phase A and Q in SU(3). Use face weights 1/[2(cosh(8 asinh(.10652/2))−cos φ)] and exp(β₃ Re tr Q_face/3), with β₃=0. Two degenerate Wilson flavors, both unit charge, couple to U=exp(iA)Q. Their temporal boundary is antiperiodic. In cutoff units the diagonal is b=m+1+3a and the directed hopping terms are −hμ(1∓γμ)/2 times the appropriate parallel transporter. Set h₀=1, hᵢ=a, m=.1, r=1. This differs from the parent electric test by the two triplet flavors, ordinary periodic seam and absence of half-charge links. The connected flavor-changing pseudoscalar has zero total electric charge. No open colored line or isolated charged state enters.

[Fields](fields.py) uses the LAW-0183 pure proposal [kernel](exact.cpp), independently seeded hot and cold chains, 4608 warmup steps then 24 fields per start separated by 96 steps. Haar links from independent complex QR with corrected phases and unit determinant accompany each draw. Reweight by det(D)², computing the exact finite Wilson Schur determinant and all inverse columns for dimension 3072. Check phase positivity, inverse residuals and local color covariance on each initial draw. Determinant overlap ESS is 42.08/48, maximum normalized weight .0484. No accepted global electric flux moves. Errors are the largest nominal delete-block jackknife errors at lengths 2,4,8. Sector bias, cutoff and short-period effects remain.

Use γ₅ hermiticity to read the spin-color squared norm of each source-to-sink block. Average translations, time reflections and sets of momenta with j components of magnitude π/2 and the others zero. For a single positive periodic image at period 4, R=C(2)/C(1) is sech E. Report arcosh(1/R) as a **two-lag statistic**. A positive mixture has the same ratio for a weighted mix of coshes. There is no single-state assumption in the simulation.

| j | Paired R | Full R | Full effective E | Full E minus rest |
|---|---:|---:|---:|---:|
|0|.131334|.131426 ± .000052|2.71811|0|
|1|.126235|.126320 ± .000050|2.75807|.03996 ± .00010|
|2|.121812|.121891 ± .000054|2.79404|.07593 ± .00020|
|3|.117939|.118014 ± .000062|2.82660|.10849 ± .00035|

All four ratio deviations lie below .08%, passing the 5% test. This challenges motion in three directions but has no small resolved momentum. The combined normalized Polyakov line is −.000004 ± .00449. Its real nearest-neighbor pair is −.00204 ± .00077, even of the wrong sign for the positive external-pair interpretation. The corresponding adjoint pair is .00021 ± .00021. Retain the failure. There is no usable potential, string-breaking or screening length here. A strongly coupled microscopic action alone cannot establish a confinement scale, let alone nuclear binding.

### Two separate axis perturbations

* [Quark response](tilt.log) on the **first eight fields per start**. Vary a=.9,1,1.1 at fixed m and Wilson parameter. Recompute both the determinant and inverse, using the same unweighted proposals. ESS exceeds 14/16 in each case. The axial split rises .037023, .039945, .042615. The paired endpoint change is .005593 ± .000045 using blocks 1,2,4. The paired-path predictions are .037006, .039929 and .042603. The rest statistic also changes substantially. This perturbation is not a constant physical mass comparison.
* [Gauge response](derivative.log) on all 48 samples. Weight by exp(δt Sₜ+δs Sₛ) with S the sum of normalized real color traces over the three corresponding face orientations. Differentiate the normalized correlators and their ratio, checking by central differences at 10⁻⁵. The axial splitting derivatives are .001293 ± .000824 temporal and .001136 ± .000556 spatial. Along (δt,δs)=(δ,−δ) the change per δ is .000157 ± .001084, unresolved. The latter is an algebraic susceptibility. It would require negative coupling along one direction at this endpoint. Do not infer reflection positivity there.

## Derivation of the singlet benchmark

Keep identical Wilson paths on the two legs of the correlation. For such a pair the product of transporters cancels. This subset is independent of the sampled links. Crossed paths, multiply visited links, sea correlations and additional surfaces need not cancel in the full answer. The benchmark is a partial sum tested against the full inverse. For directed unit step d, the normalized spin matrix is a rank-two projector P_d. The Clifford algebra gives P_d P_e P_d=(1+d·e)P_d/2. The squared path norm therefore assigns weight λμ=hμ²/b² per step and factor (1+d·e)/2 at a turn. Reverse steps vanish. The first spin trace is two, while the zero-step trace is four.

Set w_d=λμ exp(ip·d). The sum of continuations following d is F_d=1+S+d·J with S=Σ w_e F_e/2 and J=Σ e w_e F_e/2. Eliminate J componentwise. The normalized correlation is

$$
 C(p)=\frac{12/b^2}{1-\sum_\mu g_{\lambda_\mu}(\cos p_\mu)},\quad
 g_l(x)=\frac{l(x-l)}{1-lx}.
$$

The walk converges at the measured parameters by the row sum bound 4 max λ<1. [Independent checks](controls.py) compare an eight-direction matrix solve and a discrete temporal Fourier inversion. Put l=λ₀, Rₛ=1−Σᵢ g_{λᵢ}(cos pᵢ). The pole has cosh E=(Rₛ+l²)/[l(1+Rₛ)]. In time there is also a lag-zero contact. At a=1, cosh M−1=(1−4l)(1−l)/[l(2−3l)]. Expanding gives M=−2 ln(2κ)−6κ²+… for κ=1/(2b), consistent with the leading [heavy Wilson expansion](https://www.research-collection.ethz.ch/server/api/core/bitstreams/48fd955f-0d16-4f4e-8d86-e908660ba7e7/content#page=14).

Differentiation about p=0 gives

$$
\left.\frac{dE^2}{dp_i^2}\right|_0
=\frac{M}{\sinh M}\frac{g'_{\lambda_i}(1)}{g'_l(\cosh M)}
=\frac{M}{\sinh M}\left(\frac{1+l}{2-3l}\right)^2
\quad\text{in the last step for equal axes.}
$$

Here the derivative is with respect to squared momentum. Its square root is .34908 versus .99718 for the free Wilson particle and 1 for the free photon. This passes the 10% difference forecast. A hypercubic kinetic tensor at zero Euclidean momentum does not fix a massive dispersion at imaginary frequency iM. This quantity differs from both a front speed and a measured group velocity. In the paired model as l approaches 1/4 from below, the speed approaches one. This requires changing the mass and is not evidence for the actual critical point. The separate anisotropic column in controls.log holds b fixed when changing spatial hopping, unlike tilt.log.

## Three-dimensional color flow

For B's challenge, change regime to weak coupling in 3+1. Let ℓ increase toward the infrared, v denote the common quark speed, c the gluon speed, r=v/c, G=4π times the geometric mean of electric and magnetic inverse coefficients. At tree level c²=βₛ/βₜ for positive coefficients. In the [bulk one-loop calculation](../../LAW-0183/bulk/README.md), attach C_F to exchange, N=N_f T_F to polarization. Pure Yang–Mills rescales time by c and renormalizes the two coefficients in the same proportion, adding its usual antiscreening term to G′. The resulting truncation is

$$
 (\ln v)'=\frac{2 C_F(1-r)(4r^2+3r+1)}{3πG r(1+r)^2},\quad
 (\ln c)'=\frac{N(r-r^{-1})}{3πG},\quad
 G'=\frac{N(r+r^{-1})}{3π}-\frac{11C_A}{6π}.
$$

Use C_F=4/3, C_A=3, N=1 for two fundamental quarks. The Abelian comparator uses 1,0,1 for one Dirac charge. This is a comparison of two separate fields, omitting mixed higher-loop terms. With c=1 initially and G₀=54.93 borrowed for comparison, r=.8 or 1.2 evolves to .80608 or 1.19287 after ln 10. With no mass threshold, stop at G=10. The ratios are .91128 or 1.08072 after 29.26 or 29.24 log units versus Abelian .85139 or 1.14196. Initial equality persists. Radiation, strong coupling and infrared confinement are outside this comparison. Faster attraction does not reach 1% agreement. The strong-coupling calculation above cannot be extrapolated by this flow.

## A thermal instrument and its rival

First take independent free mode sums. At inverse temperature β with T=1/β, evaluate energy divided by T⁴ using β⁴Σ E n(βE)/L³. For the massless boson use E=2 asinh(v√Σ sin²(pᵢ/2)) and omit the global zero mode. For the Wilson particle define A=1+m+Σ(1−cos pᵢ), then cosh E=(1+A²+Σsin²pᵢ)/(2A). The [control table](controls.log) includes two transverse photon modes, 16 gluon modes, 24 spin-color-particle-flavor modes and a separate single ideal meson using the paired dispersion. Do not add hadronic and free quark gases. The photon coefficient relative to π²/15 at L=64 is 1.111, .988 and .785 for β=8,16,32. The frozen 5% test passes at 16, with competing cutoff and volume corrections. At L=128 the last ratio recovers to .969. One receding thermal wavelength window cannot fix the speed.

For a perturbative color screening diagnostic, replace each boson energy term by 6 n(1+n) and each fermion term by 4 n(1−n), summing once for each dispersion with β³/L³. The weights are the polarization, spin, particle and color-index traces for two flavors. In the continuum massless limit at v=1 this gives 1+2/6, consistent with [the leading Debye coefficient](https://arxiv.org/pdf/0907.4203#page=3). At L=64, β=16, the regulated susceptibility gives .941 in units of g²T², and the first nonzero k/T is 1.57. This is a free-mode estimator, with no screening pole resolved in the sea.

**B's alternating drive in three mobile dimensions.** To isolate identifiability, take continuum photons with c=1 and one unit Dirac charge at zero chemical potential. Change its spatial speeds from 1,1,1 to (1/√.8,1/√.8,.8). Under yᵢ=vᵢpᵢ/T the volume Jacobian in both models is T³. At fixed m, with E=√(y²+(m/T)²), f(E)=1/(1+exp E), both give the same

$$
\frac{C_V}{VT^3}=\frac{4π^2}{15}+4\int\frac{d^3 y}{(2π)^3} E^2 f(1-f),
\qquad \frac{χ}{T^2}=4\int\frac{d^3 y}{(2π)^3} f(1-f).
$$

Drive the density sinusoidally along z with extrema alternating on planes every H, effective wavenumber q=πv_z/(HT). The dimensionless matter response after subtracting the vacuum is

$$
\frac{ΔΠ}{T^2}=2\int \frac{d^3y}{(2π)^3}
\left[(1+D)\frac{f(E)-f(F)}{F-E}-
 (1-D)\frac{f(E)+f(F)}{E+F}\right].
$$

Here F is E evaluated at y+qẑ and D=[E²+qy_z]/(EF). The two bracketed terms follow from tracing the equal-sign and opposite-sign Dirac energy projectors (1±D). Vacuum subtraction removes the filled-band term. This is the irreducible response to a calibrated external potential before photon dressing. At q=0 it equals χ/T², checked independently. Since the uniform probe requires a neutralizing prescription, use it as a thermodynamic susceptibility or as a limit through nonzero momenta.

At m=.1 and β=16, both models give heat coefficient 6.76232 and uniform susceptibility .231969. At H=16 the [response](review.log) splits .158688 versus .179414, **13.06%**. The relative differences at H=8 and 32 are 35.51% and 3.82%. The massless H=16 case gives 16.08%. Changing radial cutoff 45→50 and Legendre order 256→512 changes the gapless comparisons by less than .000002 absolute. This selects between two hypotheses conditional on an externally calibrated wavelength, background field and vacuum subtraction. A different multiplicity, change of probe calibration or unmodeled interaction brings the ambiguity back.

## Audit and replay

Run `bash replay.sh` with the parent requirements and Lean 4.19. Use `bash replay.sh --full` to regenerate the full determinant and correlation streams with g++ 14.2, matching the archived bytes on the original platform. Seeds, proposals, explicit dense/sparse kernels, block resampling and output precision are in the scripts. A new numerical platform can change low bits. Compare streams before interpreting a changed outcome.

The [two starts](cold.dat) and [hot data](hot.dat) give start, index, cumulative flux moves, phase, color and joint plaquette means, summed joint trace, combined Polyakov line and nearest pair, color adjoint line and pair, log weight relative to the diagonal, and four triplets of correlators. [sources.dat](sources.dat) gives temporal and spatial color sums. [0.9.dat](0.9.dat) and [1.1.dat](1.1.dat) include both extra columns. The derivative was added after scoring. The quark tilt, thermal and color flow challenges followed B's review. Shared resources are the LAW-0183 pure generator, lattice conventions, bulk equations and thermal polarization strategy. The SU(3) extension, pair sum, 3D density calculation and checks here were evaluated independently of the parent's numerical result.

[Lean](Singlet.lean) checks seven reductions including the pole and corner algebra. [Z3](guards.py) checks 13 exclusions and two surviving alternatives under their stated polynomial assumptions. No solver proves sampling, continuum QCD or the thermal integrals. One failed screening test and the unresolved gauge-axis slope remain in the report.

**Duration** uses a selected transfer coordinate, supplied period and inverse temperature. The flow parameter counts scale change. **Distance** uses lattice hops and assigned wavelengths. A body-diagonal count would mix the thermal seam with space and requires a new transfer, which this calculation does not posit. Neither the fixed metric rival nor an external clock with the same records is excluded.
