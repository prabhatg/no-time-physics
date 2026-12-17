# Light, charged matter and a neutral pole from one determinant

**Certified for a finite Gaussian saddle.** The same charged modes now induce electric and magnetic response and supply a neutral bubble. On the original rounded stencil the photon is too slow. A single higher spatial derivative fitted to one soft light reading makes all three low-momentum dispersion speeds agree within 1% on the finer grids. Even then the weaker bound state misses the moving-gap target in a large box. A faster charged branch survives. No evidence of a universal causal speed follows.

[Design](plan.md) · [Repair](extend.md) · [Neutral channel](neutral.md) · [Volume test](size.md) · [Lean](Induction.lean) · [Z3](guards.py) · [Independent interval verifier](verify.cpp) · [All coefficients](cert.csv) · [Photon scores](scores.csv) · [Neutral scores](neutral.csv)

## Mechanism

Use N identical free complex oscillators per charged flavor with continuous canonical time, unit mass and cubic pitch a=2π/W. Each axial shift Tᵢ includes the compact gauge phase. Spectral functions act on each Tᵢ separately. In the following p is physical momentum, t=ap and

    f(t)=acosh²[3(2+cosh a)/(2+cos t)−2]/a² − 1 + η sin⁸(t/2)/a²,
    K=1+Σᵢ f(Tᵢ),   H=Π†Π+φ†Kφ.

Use η=0 first and compare the elementary f=4 sin²(t/2)/a². All three directional squares are positive separately. The extra term is a positive multiple of ||(1−T)⁴ φ||². Gauge changes conjugate K. The following is the response of Tr log(−D₀²+K) **per complex field**, without an externally added gauge kinetic term. Treat the stationary translation-invariant vacuum and the quadratic large-copy expansion as assumptions. [Independent physical audit](../ward/README.md) tests the nonlinear static sign. Periodic holonomy is a separate mode. No nonperturbative control of the dynamical gauge integral is assumed.

## Derivation for axial transfer

At zero background, take external spatial momentum P along y and polarization along x. Write x=√K(p), y=√K(p+P), s=x+y, d=∂f(apₓ)/∂pₓ, k=2sin(aP/2)/a. Brackets sum over the whole periodic cube divided by physical volume. For timelike z=E² below T²=min s² the two frequency orders of a unit bilinear give

    B(z)=⟨ s/[2xy(s²−z)] ⟩.

For the transverse response insert d on both legs. The static pair term is R=d²/(2xys). The seagull is ⟨f″/(2x)⟩. Subtract the uniform static twist response, an explicitly measured finite-box correction independent of P for this polarization. This defines the magnetic gradient response. Retain the actual twist and the unsubtracted pair term separately. No pointwise gauge-noninvariant mass term is added to the Hamiltonian. After symmetrizing under p→−p−P the subtracted seagull is C=⟨d²(x⁻³+y⁻³)/8⟩. The following factorization eliminates cancellation:

    M=C−⟨R⟩=⟨R (x−y)²(s²+xy)/(4x²y²)⟩,
    Π_T(z)=M−z⟨R/(s²−z)⟩,
    Z_L=⟨(x−y)²/(2xy s k²)⟩.

The last equation uses the crossed canonical density (x−y)/(2√xy). Equivalently the pure-gauge axial vertex is (x²−y²)/k. Its static contact cancels exactly, leaving the same temporal slope. Lean proves the cleared factorization. C and the pair contribution are each larger than M. Omitting either one destroys the cancellation. The finite samples have M>0, Z_L>0 and |twist|<.001M. The transfer pole z* is the first positive zero of Π_T. Its slope is strictly negative below threshold. The transverse pole weight relative to the electric calibration is

    R_pole=Z_L/⟨R s²/(s²−z*)²⟩ .

The static condition is k²Z_L/M=1. The residue test compares R_pole to the previous free Ω²/k². R_pole alone omits higher spectral weight and contact response. Equal static response, pole weight, frequency and equal-time variance are four different calibrations. For n complex fields the external effective electric strength is 1/(n Z_L). The column N gives 8/Z_L, the real-valued field count required for strength 1/8 at that momentum. With two flavors per copy divide by two. No common integer count or running coupling was fitted.

## The soft speed and its cost

**Proved algebra, certified finite sums.** Before quadrature, take P to zero in the symmetrized integrand. With v_y=∂x/∂p_y the ratio becomes

    c_IR² = 5 ⟨d² v_y² / x⁵⟩ / ⟨d² / x⁵⟩ .

This is a small-wave coefficient estimated by a specified finite quadrature. The actual finite-box poles are tested separately. Replacing d² by one gives the critical massless neutral channel. Equality of the two coefficients requires zero weighted covariance of d² and v_y². This explains why a common matter determinant alone need not give identical responses.

At W=16,L=64 [the independent Arb sum](exclude.py) brackets a root of the angular matching equation between η=3.0185 and 3.0195. The chosen 3.019 is then fixed, including at W=8,12,24,32,48,64. On the same W=16 grid **no η≥0 in this family** can give both c_IR within 1% of the unit low-energy target and all charged group velocities below 1.01 times c_IR. Sixteen overlapping interval evaluations cover [0,1] and give c_IR<.99. For η≥1 a charged axial mode of angular index 17 has speed above 1.03 by positivity of all polynomial coefficients after clearing the denominator. Z3 verifies the implication. This group velocity test concerns wave packets. It supplies no sharp front bound for spatially nonlocal evolution.

## Stable neutral channel at fixed gauge background

**Conditional analytic reduction with certified inequalities.** Add a second equal-charge flavor and neutral mixing h in the off-diagonal mass-squared block, with local cost N g⁻¹|h|² and |h|≤.1. Both the Maxwell response and the h bubble now follow from the two-flavor log determinant. The mixed Hessian vanishes at h=0 by flavor. In zero gauge field write G=(−∂₀²+K)⁻¹ and X=G¹ᐟ² h G¹ᐟ². The mass floor gives ||X||≤.1. Block elimination gives a determinant shift Tr log(1−XX†) per copy. Each eigenvalue u of XX† satisfies −log(1−u)≤u/.99 by the positive series. Also Tr XX†≤B(0,0)∫|h|² by Cauchy on the translated Euclidean propagators. These estimates extend from finite temporal regulators with the same bounds to the convergent zero-temperature integrals. At every retained point .99 g⁻¹>B(0,0). This establishes stability against auxiliary perturbations at fixed flat gauge background, without claiming global joint gauge stability.

Set g⁻¹=B(E₀²,0) separately at E₀=1.50 and 1.99 for each box. There is no bare auxiliary kinetic term. Solve B(E²,P)=g⁻¹. Use T=min(x+y), the leading charged edge, and measure

    c_neutral=√(E²−E₀²)/P,   c_charge=√f(aP)/P,   c_light=√z*/P,
    S=(T−E)/(√(4+P²)−√(E₀²+P²)).

The joint speed gate requires largest/smallest<1.01. Charge work and binding are separate calibrations. The neutral contact is not explained by electromagnetic attraction. The line energies do not yet include finite-copy gauge recoil. The weak branch at length 8π has κℓ about 2.51 and cannot support an isolated-state claim. Quadrupling length puts κℓ just over ten. At P=2, W=32,L=512 the two gaps then give .9930 and .9729 under separate rest calibration, though both pass the speed gate. This is a stricter test than dispersion agreement.

## Certification details

The [numerical proposal](propose.py) uses direct floating-point subtraction and triangular transverse sums. [Arb](mesh.py) supplies independent trigonometric intervals of radius 10⁻¹², with the volume factor scaled by 10⁸ before rounding. The C++ implementation uses both transverse indices and folds the transfer coordinate by inversion around −P/2. Directed adjacent binary64 endpoints enclose every arithmetic step, including square roots, with fast math and contraction disabled. It brackets zeros by opposite signs, thresholds and monotone derivatives. The electromagnetic and neutral trial centers are widened by 50 and 10 units of 10⁻⁸ in squared energy. A deliberately displaced pole must fail. Early unscaled volume bounds and inverse slope output were too coarse. The finer volume mesh and direct derivative output were used without altering the cases.

In cert.csv the first four integers are W,L,stencil (0 elementary, 1 rounded, 2 expanded), Fourier index. Tick pairs of 10⁻¹⁰ give pole squared, Z_L, M, threshold squared, C, twist, temporal and spatial soft coefficients, maximum sampled axial group speed, R_pole and static ratio. For bubble rows the additional columns are B(0,0), then squared pole, inverse contact and derivative for each rest mass. Score tables use directed 10⁻⁷ ticks. The [check script](score.py) independently tests the electric ratio, twist size, thresholds and stability. The pole enclosures certify arithmetic within the saddle only.
