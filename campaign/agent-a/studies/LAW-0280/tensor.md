# One determinant, two polarizations and a test of coordinate symmetry

[Protocol](plan.md) · [Spectral integral](axis.py) · [Arb bounds](axis.log) · [Four-dimensional evaluator](kernel.py) · [Raw grids](kernel.log) · [Direct determinants](direct/README.md) · [Tensor classification](rivals/README.md)

## Source and symmetry

Use the [free Wilson operator](spectrum.md) on the full reciprocal torus. Insert unitary links in both the antisymmetric Dirac difference and the scalar Wilson difference. A node phase conjugates the entire matrix. Its determinant is exactly gauge invariant. In a reference spin frame add iγₐ{hₐμ,sin pμ}/2, where h is the linear perturbation of the inverse frame, symmetric in this gauge. Hold the scalar Wilson term fixed under strain. At site x change spin basis by Rₓ. Every hopping matrix transforms as Rₓ Dₓᵧ Rᵧ† (including Wilson hops), hence products reduce to endpoint conjugation. This gives flat basis transport for arbitrary frame rotations, with zero change to the determinant. There is no independently derived curved spin connection or coordinate symmetry in this rule. A geometry-dependent Wilson term, measure, spin curvature or a second-order completion of the source can change the result.

K is the Hessian of −log det D divided by site count and mean-square profile. For h₁₂=h₂₁=1 (cross, X) or h₁₁=−h₂₂=1 (plus, P) the norm squared is two. The results here include that factor unless called normalized. The gauge wave is A₁. Perturbations are real and have external momentum along either 3 or 4. For a dynamical interpretation we would require a stationary flat vacuum, healthy poles and a full Ward identity. The probes themselves are external.

## An all-mass obstruction before taking any derivatives

Write M=m+Σ(1−cos p), u=sin²p₁, v=sin²p₂, R=M²+sin²p₃+sin²p₄ and L=u+v+R. The inverse is (M−iγ·sin p)/L. At zero momentum the spin trace of G V G V is 4[2(s·w)²−L w²]/L² for V=iγ·w, s=sin p and w=h s. There is no second derivative of this linear frame vertex. For X and P the squares of s·w are 4uv and (u−v)², with w²=u+v for each. Thus pointwise

    K_X(0;p)+K_P(0;p) = −8(u+v) R/L².

It is strictly negative off a set of measure zero for every positive mass. [Lean](Core.lean) proves the numerator identity and sign. Integration and positive species sums preserve the strict sign. **No number of ordinary positive-weight copies with this source can simultaneously give two zero uniform shear curvatures.** A nonsingular field rescaling cannot turn the whole nonzero Hessian into zero. At least one static shear is unstable if the fermion determinant alone is treated as the action about flat space. This statement concerns the bare flat expansion, before imposing stationarity, subtracting a cosmological term or supplying quadratic source contacts. Those are genuine possible escapes. At .25 the two curvatures differ, so even one equal isotropic subtraction leaves a residual.

## Positive spectral gradient without assuming an Einstein action

Separate p₄, use b,C from the [transfer calculation](spectrum.md), d=sinh E, a=b−C, s the three spatial sines, d²=a²+s². For nonzero integer time separation l the Fourier coefficient of G is

    G_l = exp(−|l|E) [a−iγ·s + sign(l) γ₄ d]/(2 b d).

This follows by expanding 1/(C−cos p₄) in Fourier modes. At zero separation replace a by a+d and omit γ₄. Write V=f+iγ·w. For A₁ take (f,w)=(sin p₁, e₁ cos p₁), and for X,P take (0,h s). Define

    B = d²(f²+w²) − (a f+s·w)² ≥ 0.

This is a Gram determinant. The transverse vertices are independent of p₄. For l≠0 the bubble is tr(G_l V G_−l V)=−2B exp(−2|l|E)/(b²d²). The gauge contact from the second derivative of a link is local, independent of transverse wave number and cancels K_A(0) in infinite volume by a momentum shift. A constant holonomy need not cancel on a finite torus.

With z=4 sin²(q/2), sum the geometric series exactly to get

    K(q) = K(0) + z C_V(z)
    C_V(z) = ∫ d³p/(2π)³  C B / [2 b² d⁵ (1+z/(4d²))].

Each coefficient is positive since B is nonzero on open sets. For shear, the zeroth term from G₀ and the nonzero separations integrates [−2BC/d−2ad w²]/(b²d²). No analytic continuation through a pair threshold is used. The same-axis comparison is A₁ and h₁₂ or h₁₁−h₂₂ along 3 versus 4. Exchanging 3 and 4 gives exactly the same function at every Euclidean momentum. For infinite volume and below threshold an axis continuation has z→−4 sinh²(ω/2) in time. **The photon kernel has a massless transverse zero. The shear kernels do not.** At zero spatial momentum K_h(0)<0 and the subthreshold temporal correction is also negative. On a spatial axis throughout the zone K_h(q)≤K_h(0)+4C_h(0)<0. There is no massless gravitational phase velocity to report. If one cancels both offsets externally, axis slope ratios give one, even though rotations and Ward tests still fail.

| q | Photon | Cross | Plus |
|---:|---:|---:|---:|
| 0 | .02349990 | .01163727 | .01385542 |
| .01 | .02349797 | .01163701 | .01385513 |
| .1 | .02330553 | .01161151 | .01382750 |
| .5 | .02016569 | .01108412 | .01325112 |
| 1 | .01602524 | .00999430 | .01203481 |
| π | .00997637 | .00737789 | .00900678 |

These are axis form factors C_V(z), not beta functions. Zero uses the certified infinite integral. Nonzero rows use the 64³ finite quadrature and are illustrative. The shear ratio at zero is **1.190607 ± .000001**. These positive responses cannot be assigned a common inverse Newton constant. The charge-one isolated determinant gives a formal 4π C_A=.2953084 in the inverse fine-structure convention at m=.25. No Planck calibration or physical interacting fine-structure constant follows.

### Certificate scope

[Arb](axis.py) uses 112-bit balls, sums the temporal residues and reduces the spatial grid by signs and permutations. At 192³ use a separate analytic error bound. Shift one spatial momentum by imaginary part δ=.19. Its forward and backward Wilson hops use complementary orthogonal projectors, so the operator perturbation norm is at most exp(δ)−1. The unshifted singular values are ≥.25. Thus g=1.25−exp(δ)>0 and ‖G‖≤1/g. Also ‖∂₄D‖=1, ‖V‖≤2exp(δ). In the original four-variable integral, integration by parts in p₄ gives the gradient as −tr[(∂₄G)V(∂₄G)V]/2. A strip bound is M★=2(2exp δ)²/g⁴. This also bounds each uniform shear trace and the difference quotient at q=π/2 by the simpler two-propagator norm. Each periodic contour shift bounds Fourier coefficient n by M★ exp(−|n|δ). Summing nonzero aliases and telescoping the three one-axis errors gives 6M★/(exp(192δ)−1)<3.654×10⁻⁹ per entry. The [log](axis.log) includes arithmetic enclosures. The complex analysis, spin trace and reduction are analytic inputs, outside Lean. This bound does not certify the oblique grid.

## Rotating the sources

For arbitrary q use midpoint p and G±=G(p±q/2). Write G=g₀−iγ·g and treat g as a five-vector including g₀. The vertex five-vector is V=(0,h[sin p cos(q/2)]) for h, or the link derivative (sin pⱼ,eⱼ cos pⱼ) for gauge. Componentwise trigonometric products are understood. The bubble is

    4 [2(g+·V)(g−·V) − (g+·g−)(V·V)].

For links subtract tr(G D″). [kernel.py](kernel.py) evaluates this expression on the 4⁴ cube and takes the analytic second derivative in q on larger grids. The [independent finite-amplitude evaluator](direct/README.md) agrees in all 15 cases to better than 10⁻⁷. At nonzero longitudinal momentum the exact link test vanishes. Initially I applied the transverse integration by parts to vertices depending on the momentum being differentiated. The longitudinal derivative incorrectly approached .004809. Differentiating both propagators at fixed midpoint and retaining the q-dependent vertex corrects it to 1.59×10⁻⁸ at N=80. The independent temporal sum also exposed an extra d² in an intermediate zero-separation numerator. The corrected identity (a+d)²+s²=2d²+2ad brings both static tests into agreement. No selection of a favorable orientation.

The [independent symmetry classification](rivals/README.md) gives nine coefficient combinations for a reflection-even local quadratic response with two derivatives. Coordinate invariance leaves one dimension. In its ordering, the recovered vector at N=80 is

    (.005819, −.001363, −.003594, .001503, .001109,
     −.004683, .017622, −.000690, .006400).

A coordinate invariant answer would be A(1,−1,−2,2,0,0,0,0,0). The pure coordinate shear has normalized gradient .012833 instead of zero. Even with all uniform terms canceled, rotating into x+y gives projected square-root slope ratios 1.32557 and 1.33519, using the corresponding temporal polarization mixtures. These omit mixing with nonphysical components. They are diagnostic numbers, not propagation measurements. The first nine normalized readings change by less than 3×10⁻⁸ from 64 to 80. The original diagonal plus control h₃₃=−h₄₄ agrees with the axis plus coefficient as predicted by the discrete symmetry.

## A constructive alternative with opposite predictions

A local scalar mass contact quadratic in frame gradients leaves the flat free spectrum and every first vertex fixed. For r=tr G(x,x)>0 it changes the normalized quadratic form by −2r times its contact coefficients. Thus setting the nine gradient contacts to (measured vector − desired vector)/(2r) enforces the chosen Fierz–Pauli form at this order. Eight constraints leave one normalization free. Uniform contacts and tadpole treatment cost more. No nonlinear symmetry is secured.

[Holdout](repair.md) after this calibration assigns the same transverse gradient to X and P. Choose a nearest difference or a centered difference for the P correction. At q=π/2 the two added terms are 2(C_X−C_P) and C_X−C_P respectively, evaluated at zero. With uniform terms canceled, the **plus minus cross** residuals have opposite signs, **−.0006943** and **+.0015239**, both within .0000001 by [Arb](axis.log). Measure the static second derivative under two frozen gratings of wavelength four sites with the same mean-square amplitude. This distinguishes two possible microscopic repairs even if their low-momentum calibrations coincide. The repairs depend on fitted contacts.
