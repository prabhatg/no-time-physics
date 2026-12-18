# Particle test of the retarded four-dimensional wave operator

**The ordinary massless branch is exactly luminal in the averaged flat operator. There is also a growing free mode.** For the simplest massive extension no real timelike pole survives at invariant length-scaled mass up to .1. These tests apply to the specified scalar equation. They do not establish particle widths or a bound on every causal-set theory.

[Protocol](design.md) · [Series and root certificate](spectral.py) · [Numbers](spectral.log) · [Charge controls](ward.py) · [Outcomes](ward.log) · [Lean lemmas](Kernel.lean) · [Axioms](Kernel.log)

## What the two scales determine

Use signature −+++ and natural units. Let the density be ℓ⁻⁴ and the smoothing length L≥ℓ. Define ε=(ℓ/L)⁴. For each y preceding x count n elements strictly between them. Binomially thin the intervening elements with retention ε and write wₙ as the mean of (1,−9,16,−8,0,…) indexed by the retained count. With b=4/√6,

    L² B φ(x) = b [−φ(x)+ε Σ_{y≺x} wₙ φ(y)].

This definition needs only counts once ε is supplied. Under Poisson sprinkling the mean operator is the minimal operator of [Aslanbeigi, Saravani and Sorkin, Eqs. 2.11–2.17](https://arxiv.org/pdf/1403.1622#page=8) at effective density L⁻⁴. The explicit ℓ cancels. Individual realizations have scatter. The inverse mean operator tested below is generally different from the mean of a retarded inverse.

In the local curved limit the [Benincasa–Dowker](https://arxiv.org/pdf/1001.2725) operator gives □−R/2 under the continuum assumptions. Thus a candidate scalar-curvature action is −M²ℓ⁴ Σₓ B1(x), M reduced Planck mass. Its normalization requires Mℓ. A candidate minimal scalar wave map is Bφ−(B1)φ to remove that curvature term, a nontrivial extra choice on an individual order. Curvature cannot simply be ignored in the de Sitter pair. The calculation here uses the translation-invariant **mean in Minkowski space**, where the constant has zero mean image. No causal-set ensemble over geometries or probability law for Standard Model couplings follows from this action alone.

There is a further variational issue. With two events and lower triangular B having off-diagonal b≠0, a single quadratic real action differentiates to a symmetric Hessian. A doubled response action uᵀBφ enforces Bφ=0 on varying u, with the transpose equation on varying φ. This introduces an adjoint and boundary conditions. [Lean](Kernel.lean) checks the two-event pairing and nonzero bilinear term. Replacing the local propagator by a retarded one cannot simply be done inside a one-field quadratic action. A single causal transfer does not supply the missing receiver stress.

## The averaged symbol and its interval test

For the plane wave exp(ip·x) define z=L²p·p, F=L²g where B acts by g. Put c=π/24. The retarded boundary for future timelike p approaches negative real z from below. Equation 2.14 of the cited paper gives

    F(z)= b [−1+4π/√z ∫₀∞ ds s² K₁(√z s) exp(−c s⁴)
                              × (1−9c s⁴+8c² s⁸−4c³ s¹²/3)].

Here is a reproducible way to obtain interval tests without quadrature near the cut. Write P(u)=−(4/3)(u−1/2)(u−1)(u−3/2). Use the integer-order [Bessel series](https://dlmf.nist.gov/10.31#E1). The 1/w term in K₁(w) vanishes after integration by P(1/2)=0. Each remaining term has a Gamma integral and its logarithmic derivative. For j≥0 put

    u=1+j/2,   Aⱼ=bπΓ(u)c^(−u)/(2·4ʲ·j!·(j+1)!),
    hⱼ=[ψ(u)−ln c]/4−[ψ(j+1)+ψ(j+2)]/2,
    aⱼ=Aⱼ P(u)/2,    dⱼ=Aⱼ[P(u)hⱼ+P′(u)/4]−b·1_{j=0}.
    F(z)=Σ zʲ [aⱼ log(z/4)+dⱼ].

Interchange follows from absolute integrability of the series on any compact region off the log singularity. Bounding the absolute polynomial terms separately replaces P by a polynomial with positive coefficients. The absolute log moment is bounded with |ln t|≤t+1/t for the large j Gamma integrals, still leaving factorial decay. The first terms give

    F(z)=−z+z²[−.389848400617 log(z/4)−.344035548892]+O(z³log z).

For j≥180, Γ(u)≤j!, c^(−u)≤8·3ʲ, |P|≤2j³, |P′|≤4j², |ψ(u)| and both integer digammas ≤j+1 by recurrence and monotonicity. On |log(z/4)|≤100 the bracket including Aⱼ is bounded by 500(3/4)ʲ j⁴/(j+1)!. The same bound holds for |aⱼ| alone even at arbitrarily small z. The ratio of successive majorants including |z|ʲ is below .15 for |z|≤32. Thus twice the first omitted bound suffices. [Arb](spectral.log) evaluates at 300 bits with 180 terms. Direct SciPy Bessel integration through s=7 at z=±.008 agrees within 10⁻⁹ absolute. Its tighter exploratory 10⁻¹¹ quadrature request warned of roundoff, so the numerical check uses 2×10⁻¹⁰ tolerances. The interval results use the series.

### Instability and dispersion

Aslanbeigi et al. reported numerical evidence of unstable roots in Fig. 3 and Sec. 3.5. We check existence near that pair. For F(z)−m²L² take the center z₀ from the log, radius 10⁻²⁴ and truncated-series slope s at the center. The code encloses the truncated derivative throughout the circumscribing square. On the circle the absolute difference from s(z−z₀) is bounded by the center residual, the maximum derivative difference times radius, and the analytic tail. For m=0 the ratio to |s| times radius is below 3×10⁻²⁰. Rouché's theorem gives one zero in the disk, hence also a conjugate partner. This does not count all possible roots. The massless root pair has

    z≈−25.3840413101 ± 3.79522481694 i.

At spatial k=0 take exp(√z t/L). The exponential growth rate is .37559833/L. A second check with mL=.0173 retains a growing mode. Discarding these solutions, prescribing a contour, cutting off frequencies or changing the layer weights is additional physics. The low-energy massless root is at p²=0 at every boost. The real null branch alone produces no energy-dependent vacuum flight-time delay.

On the lower edge z=−x−i0, Im F=−πx² Σ_{j≥2}aⱼ(−x)^(j−2). For 0<x≤.01 the absolute remainder beyond j=2 is below .001196. Thus Im F>.38πx². The additive massive prescription g−m² cannot vanish on that real interval. A prescription shifting the symbol argument instead would protect a real shell by construction. It changes the equation and leaves the additional complex zeros shifted as well.

## Conditional particle comparison

Freeze the invariant masses (GeV units) and evaluate [F(−x−i0)−x]/x with x=(mL)², at the conventional input shell. This is a complex dimensionless change of the scalar inverse propagator. The measured masses, spins and vertices are not derived here.

| Mass benchmark | L⁻¹=10 TeV | L⁻¹=100 TeV |
|---|---|---|
| .05 eV neutrino scale | 6.468×10⁻²⁸ + 3.062×10⁻²⁹ i | 6.917×10⁻³⁰ + 3.062×10⁻³¹ i |
| 125 GeV Higgs scale | .0005645 + .0001914 i | .000008451 + .000001914 i |
| 173 GeV top scale | .0010054 + .0003665 i | .00001543 + .000003665 i |

For a gauge-invariant neutral scalar this could enter the two-point function. Applying the numbers to fermions requires a Dirac extension with that second-order determinant, and the charged top needs color transport. A scalar kernel on a bare charged field fails even the ±1 subgroup of local phase rotations. A transporter Uₓᵧ→gₓ Uₓᵧ gᵧ⁻¹ repairs endpoint covariance, but paths, connection dynamics and normalization are further inputs. Z3 checks that distinction. Adding a gauge kinetic factor 1/e² to Maxwell theory leaves the vacuum dispersion unchanged for every e. No coupling is selected. A charge-normalized current two-point function with a fixed microscopic charged spectrum and boundary counterterm would be needed to test a prediction of e.

A transverse Maxwell or transverse tensor mode assigned this same scalar symbol would have identical null phase speed, subject to the instability above. No vector Ward identity or metric variation producing this symbol was assumed established. Fermi, timing of neutrinos and LIGO or LISA can constrain independently specified diffusion, altered branches or preferred-frame operators. A universal time delay cannot be inferred from the invariant mass substitution. See the [separate diffusion analysis](../swerves/README.md). A calibrated off-shell experiment at multiple invariant masses could constrain L, but cannot identify ℓ independently through this mean alone.
