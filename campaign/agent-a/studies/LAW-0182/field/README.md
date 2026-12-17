# Does a strong background freeze a transverse mode?

Agent B identified the exactly flat electric cost of a redistribution within the nonnegative chamber. **The transverse gap shrinks sharply and stays positive at each finite winding in this reduction.** Every measured first mode retains electric and magnetic weight. A fixed-sign chamber leaks. As the mean field grows arbitrarily large at fixed ring size, both the gap and a magnetic matrix element vanish. This supports suppression. It leaves bulk photon propagation in a dynamical charged ensemble open.

I took the question, masses and field sequence from B's review of #397 and the parent action. [Initial protocol](protocol.md) covers N=2,3. [Extension](extension.md) adds N=4 and a second momentum after those scores. The control has externally imposed lattice time steps, site spacings and a chosen polarization. One winding sector is selected at a time. Nothing here derives a clock or a distance scale. A fundamental metric remains possible.

## Geometry and state

Compactify x to a one-link circle at each site j of a periodic y ring of length N. Keep only x holonomies with the original weights on xy and xt faces. Each x link starts and ends at the same site, so its integer electric flux is divergence-free. The ring keeps one transverse polarization. It removes other polarizations, larger x structure, the grounded planes and mobile Wilson charges. This pure face sector has exact winding conservation. It is a change of geometry and matter content from the main simulation.

Set a = 8 asinh(m_sq/2), r = exp(−a), c = (1−r)/(1+r). The Fourier ratio of the integrated face is r to the absolute flux power. Work on integer vectors e with sum NF. In a symmetric transfer convention at zero temperature, drop a common electric factor r^(NF) and normalize each spatial plaquette at zero angle. The resulting operator is

$$
T = D K D,\qquad
D(e)=r^{\sum_i\max(0,-e_i)},\qquad
K(e',e)=\sum_{n\in\mathbb Z^N}
\prod_i c r^{|n_i|}
\,\mathbf 1\{e'_i=e_i+n_i-n_{i-1}\}.
$$

Here each oriented xy face redistributes winding between adjacent links, including two faces when N=2. The diagonal follows from |e|=e+2 max(0,−e). The Fourier multiplier of K in the conjugate phases is

$$
K(\theta)=\prod_i [1+\beta(1-\cos(\theta_i-\theta_{i-1}))]^{-1},
\qquad \beta=2r/(1-r)^2.
$$

Thus K is a positive contraction, and also a stochastic convolution. At fixed N,F the diagonal D decays to zero at infinity, so T is compact. All transitions in this winding sector have positive amplitude. Its largest eigenvalue g is simple with positive translation-invariant eigenvector v. Each mean flux is F. The stationary distribution at an electric slice is v². A single uniform vector e=(F,…,F) would be a different preparation.

**Why the local argument has a boundary.** Moving F+1 units between two initially uniform links costs an extra two in the sum of absolute fluxes. It has nonzero amplitude for every finite F. For example the bare K convolution puts one specified link below zero from the uniform vector with weights .44525, .26070, .10222, .01802 and .00042043 at m_sq=.10652. These are normalized convolution weights before electric factors. They are neither real-time jump probabilities nor stationary frequencies. The last column below gives an independent stationary diagnostic.

## Momentum experiment

Take the eigenvalue u at the top of the first transverse momentum k=2π/N sector and the corresponding unit real standing wave w. The energy is Δ=log(g/u). The electric probe P is e₀−e₁ for N=2,3 and e₀−e₂ for N=4. Measure its fraction |⟨w,Pv⟩|² / ‖Pv‖². A spatial magnetic insertion multiplies K by sin(θ₀−θ₁) in the phase representation. Report |⟨w,D K sin(θ₀−θ₁) D v⟩| / √(gu), the matrix element between states with half a transfer removed on each side. The code multiplies the odd sine by i for real arithmetic. No single-exponential fit enters this calculation.

For m_sq=.10652, all gap ratios below use the first momentum on each ring. The last five columns use N=4 only. The secant is [Δ(π)−Δ(π/2)]/(π/2) in the electric channel on that same ring.

|F|Δ/k, N=2|Δ/k, N=3|Δ/k, N=4|Δ(π)|Secant|Electric fraction at π/2|Magnetic amplitude at π/2|Pr(min e ≤ 0)|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.67173|.82072|.88904|1.85807|.29385|.98683|.17067|1|
|2|.45235|.54631|.57777|1.24983|.21789|.98037|.12572|.78786|
|5|.24313|.28710|.29939|.65591|.11817|.97806|.08156|.31581|
|10|.11413|.13403|.13986|.30272|.05285|.97410|.05173|.09568|
|20|.04207|.04956|.05197|.11060|.01844|.97182|.03007|.02043|

The equal-axis harmonic comparator has Δ/k=2 asinh(sin(k/2))/k independent of F, about .56110, .74809 and .83840. Every nonzero F violates a 1% superposition tolerance. At the original .1 mass the N=3 sequence is .81938, .56528, .30524, .14561 and .05487. F=20 retains 6.70% of its zero-field gap, compared with 6.04% at .10652. The N=4 π excitation carries only 82.4% of the alternating electric weight by F=20, so single-pole saturation would be misleading. These are finite momentum energies in a small transverse ring. The smallest sampled k is π/2. Neither a limiting slope nor a real-time front has been measured.

## Why these modes can be seen

For the untruncated kernel take the reflection swapping the two sites in P. On the ordered half eᵢ>eⱼ the odd kernel is strictly positive. For N=2 this follows from strict decrease of the two-hop convolution with distance. For N=3,4 put d=e′−e and sum over the single free winding integer n in K. At N=3 the exponent is

$$
|n|+|n+d_0|+|n-d_1|.
$$

The last two factors form a symmetric profile centered at (d₁−d₀)/2 with plateau width |d₀+d₁|. At N=4 the exponent is

$$
|n|+|n-d_3|+|n+d_0|+|n+d_0+d_1|.
$$

The two pairs form profiles separated by |d₀−d₂|/2, with widths |d₃| and |d₁|. Reflecting the input increases the separation strictly at fixed widths since both input and output are ordered. The sum of products decreases strictly. To see this, expand each symmetric decreasing profile in nested interval indicators. Intersection counts are nonincreasing with separation. Beyond both plateaus all successive radii have positive coefficients. Choose large radii as nearly equal as the center parities allow. Their intersection strictly shortens on increasing separation by one lattice step.

Positive D preserves the odd kernel's sign. Its largest eigenvector is positive on the ordered half, hence overlaps Pv. The first-momentum projector commutes with reflection and T and contains Pv. Simplicity on the odd half then puts that eigenvector in the first-momentum subspace. For the additional π check project onto translation eigenvalue −1 and even reflection 0↔2, using P=e₀−e₁+e₂−e₃. Only this electric symmetry channel is probed at π.

## Fixed ring, growing F

At any finite winding, strict positivity and compactness give 0<u<g≤1. For each fixed allowed nonzero k, choose a smooth cyclically symmetric bump supported inside the positive simplex xᵢ>0, ∑xᵢ=N and multiply it by ∑ exp(ikj)xⱼ. Sample at x=e/F and normalize. This nonzero trial state has momentum ±k according to convention, D=1 on its support and squared norm before normalization of order F^(N−1). A shift by d changes its normalized squared difference by at most C‖d‖²/F², using the Lipschitz bound and the union of the two supports. The loss of its Rayleigh quotient from one is half that squared difference averaged over K. The geometric shifts have finite second moment. Thus u≥1−O(F⁻²), and 0<Δ≤−log u=O(F⁻²). This is an upper bound with N fixed. The coefficient and the thermodynamic limit remain open.

Also βK² sin²θ ≤ 2(1−K) for any one face angle θ in the multiplier, since βK(1−cosθ) ≤ 1−K. The squared magnetic amplitude above is bounded by 2(‖Dv‖²−g)/(βgu) ≤ 2(1−g)/(βgu). It vanishes at least as fast as F⁻². This rules out a finite magnetic residue for this normalized single mode in that limit.

## Numerical scope and replay

Restrict each eᵢ≥−h and use Fourier convolution on the first N−1 coordinates modulo P. The omitted flux values change each extremal eigenvalue by at most r^(2h+2) before periodic images. To see this, use the same nonzero spectrum of √K D² √K and restrict D², preserving every symmetry. Let M=N(F+h) and t=P−M>0. Aliases require some shift in the independent coordinates of magnitude at least t. Each is a difference of two independent two-sided geometric variables with mass c² r^|d| (|d|+C), C=(1+r²)/(1−r²). The row and column sums of image errors are at most

$$
2N c^2 r^t \left[(t+C)/(1-r)+r/(1-r)^2\right].
$$

Propagating these bounds through log(g/u) gives the final column in the logs, conditional on exact extremal values of the finite matrices. For N=2,3 use h=12,24 and P≥M+64. For N=4 use h=8,13 and P≥M+24,M+36 respectively. The largest refined absolute bound is 1.6×10⁻⁷ for N≤3, .0025 for the first N=4 mode and .0038 at π, rounded. Adding the two refined gap bounds and dividing by π/2 gives secant uncertainties below .0042 at F=0 and .00004 at F=20 from truncation and images. The coarse N=4 bounds alone are weak. Every measured gap moved by less than 1% on refinement. Residuals below 10⁻¹¹ for N≤3 or 2×10⁻⁹ for N=4 and momentum checks are numerical diagnostics. They do not certify eigenvalue ordering in floating point or bound residue error. N=2 also has a dense unwrapped calculation. The geometric convolution and symmetry arguments are analytic. No statistical error bars apply.

Use **bash replay.sh** from this folder. About 23 seconds on the scoring host, mostly the N=4 transforms. Python with NumPy 2.3.5, SciPy 1.17.0, Z3 4.15.4 and Lean 4.19.0. [ring.log](ring.log) and [four.log](four.log) include both cutoffs and Δ/(2 sin(k/2)). [Bounds.lean](Bounds.lean) proves five integer identities and bounds. [guards.py](guards.py) checks four algebraic negations by Z3 and evaluates the uniform-vector tail. Logs record axioms and solver results. Neither formal tool proves the continuum limit.

**Next falsifier.** Measure the lowest transverse energy at progressively smaller k and fixed F in a spatially extended bulk with mobile charges. Resolve relaxation of the imposed winding under screening. Stable common low-k slopes across backgrounds would restrict this suppression to the reduction or to finite momenta.
