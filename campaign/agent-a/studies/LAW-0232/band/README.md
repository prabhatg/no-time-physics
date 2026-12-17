# Can spectral engineering restore weak photon conversion?

[Design](plan.md) · [Algebra and checks](fit.py) · [Output](fit.log) · [Parent normalization](../../LAW-0231/cutoff/README.md)

**A same-site obstruction survives arbitrary extra positive poles. A split channel can evade it.** This is an independent attack using the public parent calibration and partial wave, with no new experimental information.

## A shape bound independent of pole count

Use collision energy squared x in μ² and the Born convention from the parent for two distinct Maxwell fields sharing a metric site. No new tensor contacts, no direct interactions and no extra exchanges. With massive squared masses z>0 and nonnegative diagonal residues w,

    a₂(x)=G x F(x)/10,         F(x)=1+Σ w x/(x−z).

The calibrated moments satisfy Σ w f(z)=g² P and Σ w h(z)=g² H with f=3z/[(4z+1)(z+1)], h=3z/[(16z+1)(4z+1)]. Use P=.443923313481635, H=.0296930900839314 and g²=13.2910390806844. On 1≤x≤2 and away from poles,

    z/(x−z)² ≥ 4 f(z)/3 − 6 h(z).
    −F′(x) ≥ g² (4P/3−6H) = C ≈ 5.49902402.

Z3 excludes any violation of the first line after clearing denominators. For a direct proof, z≥2 implies z/(x−z)²≥1/z≥4f/3. For z<2 the right side is nonpositive up to z=7/23. Above that point, z/(x−z)²≥z/max((1−z)²,(2−z)²). Where the farther endpoint is x=2, clearing denominators gives the positive factor 6z³+94z²−73z+19, since 94z²−73z+19 has negative discriminant. Where x=1 is farther and 1.5≤z<2, again z/(x−1)²≥1/z.

Suppose no intervening pole and |a₂|≤A everywhere. Then C≤F(1)−F(2)≤15A/G. At G=3.39927 this forces A≥1.24617, exceeding 1/2. A positive-residue pole in the interval also prevents uniformly small bare Born amplitudes, but near that pole resummation is needed. No conclusion about fully dressed amplitudes follows.

**Finite resolution.** Average a₂ against any normalized nonnegative weights supported separately on [1,1.1] and [1.9,2]. Continuity gives representatives x₁,x₂ attaining each average. Then .8C ≤ F(x₁)−F(x₂) ≤ (10A/G)(1+1/1.9) for A the larger absolute average. Thus A≥.97975 for pole-free coverage. An RMS reading cannot be smaller than the magnitude of its own mean. This requires signed phase-calibrated amplitude or isolated partial-wave intensity access, plus controlled spectral tails. If a pole lies in the intervening gap the derivative argument cannot cross it. Broad portions outside the band, regulator functions and extra local counterterms can change the result. The bound weakens linearly with G. It is a necessary failure of a particular perturbative description, not a physical prediction of a probability greater than one.

## Split rival with the same two calibrations

The sign condition is unavailable on a cross-site amplitude. Connect four sites in a line with shares (p,r,r,p), r=.5−p, and link coefficients (ps,κ,ps), κ=.00001. Use the same graph kinetic and mass conventions as in [LAW-0230](../../LAW-0230/gravity.md). Identical probe species sit at opposite ends. Probe gains and coupling normalizations stay fixed. Let q denote Euclidean squared momentum, B=rq+s/2 and D=qB+2κ(q+s). Direct inversion of qΠ+L gives the reduced diagonal U and opposite-end Y, each including the factor q,

    Y(q) = κs²/(BD)
    U(q) = (rq+ps)/(pB) − Y(q).

Positive shares and springs give positive semidefinite residue matrices after canonical normalization, despite signed cross residues. Both U(0) and Y(0) are 1 for κ>0. At fixed nonzero q, Y tends to zero as κ vanishes. At zero bridge the graph disconnects and the common soft calibration is lost. Taking q to zero first matters.

The moments are [U(1)−U(1/4)]/g² and [U(1/4)−U(1/16)]/(4g²). Clear their denominators, eliminate p, isolate a real root of the degree-13 factor for s, then express p by the linear subresultant. Both polynomial remainders vanish modulo that factor. Arb excludes zero denominators, encloses the root and verifies p∈(.0085474,.0085475), s∈(13.12079,13.12080). Exact substitution into the path inverse checks the rational kernels. The third reading [U(1/16)−U(1/64)]/(16g²)=.00189678971 misses the parent's central J by +.352% approximately. The unfitted test is exploratory and the residual has no measured uncertainty here.

Z3 excludes a denominator sign change and |G x Y(−x)/10|≥.00002 throughout 1≤x≤2 for this whole parameter box. At x=1,2 the split amplitudes are −.00001589 and −.00001881. At G=10⁻¹² they become −4.67×10⁻¹⁸ and −5.53×10⁻¹⁸. The corresponding inherited same-site amplitudes −2.49 and −12.42 fail if two Maxwell species are available on one end. This last comparison changes the placement. The split model has **no demonstrated full weak scattering matrix**.

The added site buys a light tensor at squared mass .0000400, with two heavy squared masses close to 13.349. The cross transfer is already .03846 at q=.001. A finite long-baseline calibration can therefore exclude the bridge even when its formal soft charge passes. Another test is the fixed-mode graph exponent seven instead of the parent five. The high-q coefficient is κs²/r² multiplying q⁻³. A causal low-pass filter with transfer (1+z/Λ)⁻ⁿ in Laplace frequency z raises the time onset power by n under convolution. Only common filter orders cancel in a ratio, and the resulting earliest regime lies above the nominal bandwidth. A matched finite-band response is safer than extrapolating to infinite energy. Both collision duration and wavelength use external asymptotic units. This study supplies no independent clock or ruler.
