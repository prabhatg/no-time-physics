# Can separately acceptable loops live on one gauge field?

This is a consistency test of proposed alternatives to the mass model. It also tests the preferred-direction objection to 311. These rectangles use supplied Euclidean strip scales. All normalized characters below are real parts of ensemble means. [Joint proposal](joint-plan.md) · [Protocol](sampling.md) · [Arb](rectangle.log)

## The row test

For 311's fast rate v, slow b and weight w let $h(x)=(1-w)e^{-vx}+we^{-bx}$. The extension retaining one independent draw per strip and keeping the integrated fast and slow rates per unit area fixed gives $W(R,T;\Delta)=h(R\Delta)^{T/\Delta}$. At Δ=1 the old law is reproduced. At Δ=2 this changes correlations, unlike merely grouping two independent rows, which leaves everything invariant. This distinction is a physical ambiguity in the model.

| Rep | W(1,8) | W(8,1) | Rotated/original | Force at R=4 for Δ=1 → 2 | Force at R=8 for Δ=1 → 2 |
|---|---:|---:|---:|---:|---:|
| 8 | 1.68522e−8 | 5.01094e−6 | 297.346 | 2.15449 → .007522 | .007522 → 1.27147e−10 |
| 6 | 2.32669e−9 | 2.37170e−9 | 1.01935 | 2.48478 → 2.45667 | 2.45667 → 1.00053 |

The force is $-\partial_R\log W/T=-h'/h$ at RΔ, in fundamental force units. The transverse log derivative is $-\log h/(R\Delta)$. The triplet remains exponential. No fit. Rotation alone rules out a direction-independent interpretation. The offset ratio 36 is a consequence of the reset law.

**Analytical test of a two-component repair.** Remove a common residual area exponential. Suppose a symmetric normalized loop has at fixed R a string atom $A(R)e^{-aRT}$, a>0, and a positive measure of remaining mass $1-A(R)$ with energies in a uniform $[m,M]\subset(0,\infty)$. Transpose at fixed T and send R to infinity. The loop tends to zero, forcing $A(R)\to1$ by the lower bound $e^{-MT}(1-A(R))$. For fixed $0<t<m/a$ multiply both expressions by $e^{aRt}$. The transposed excited part vanishes, hence A(t)=1. Choose t with 2t also in that interval. At any R the variable $e^{-tE}$ then has zero variance by transposition, forcing the single exponential everywhere. The bound does not cover unbounded towers, vanishing gap or arbitrary boundary factors.

An attractive single-loop tilt can fail even earlier. Weight a normalized heat law of fundamental coefficient $e^{-RT}$ by $1+\frac12 e^{-2(R+T)}\chi_8$ and renormalize. At R=1 put $g=e^{-2(1+T)}/2$. The triplet is
$(e^{-T}+g(e^{-T}+2e^{-5T/2}+5e^{-4T}))/(1+8g e^{-9T/4})$
by the product with the adjoint. The 4×4 Hankel matrix at times $4+i+j$ has quadratic form $-3.39500934\,10^{-18}$ on the coefficients of the monic polynomial with roots $e^{-1}, e^{-3}, e^{-9/2}$. Arb separates this from zero. A positive Laplace measure would integrate a nonnegative square.

## A symmetric positive marginal that cannot be subdivided

Scale both sides by a supplied length a. Put $g=\sigma a^2$, $f(x)=1-e^{-x}$, $A=RT$, $Z=(R-f(R))(T-f(T))$ and $B=A-Z$. For normalized quadratic Casimir c and nonzero-triality indicator k, use

$$W_{c,k}(R,T)=\exp[-g(cB+kZ)].$$

Each loop exists separately as SU(3) heat at gB times independent symmetric center jumps with nontrivial Fourier coefficient $e^{-gZ}$. The fundamental is exactly $e^{-gA}$. At fixed R the potential is $V=g[kR+(c-k)f(R)]$. The higher energies V+n carry Poisson weights of mean $g(c-k)(R-f(R))$. This follows by expanding the residual exponential in $e^{-T}$. The statement holds in both orientations. Arb confirms the registered Hankel checks and force limits. Force ratios are $(9/4)e^{-R}$ and $1+(3/2)e^{-R}$. Equal area at different aspect ratios gives different higher characters. Requiring exact invariance under $R\to uR,T\to T/u$ for all positive u would imply area-only dependence and any finite asymptotic potential proportional to R. Exchange symmetry alone is weaker.

**Joint test.** Full holonomy is a product of two half-loop holonomies up to conjugation and orientation. Define $Y=1-\mathrm{Re}\,\mathrm{tr}(U)/3=\|I-U\|_F^2/6$, $s=2Y/3$ in [0,1]. The lower trace endpoint −3/2 follows by minimizing $2\cos u\cos v+\cos(2u)$ over u,v. Unitary invariance and the norm triangle imply that $s\ge2/3$ for the whole requires $s\ge1/6$ for at least one half. For any common field, regardless of correlations,

$$\mathbb E L(U)\ \le\ \mathbb E H(U_1)+\mathbb E H(U_2),\qquad
L=s^3(3s-2),\quad H=s^3(259-258s).$$

L minorizes the full event. H is nonnegative and $H-1=(1-s)(6s-1)(43s^2+7s+1)$. **Correction.** The [original forecast](glue-plan.md) used 172 where 258 is required in $1+258(1-s)$. Z3 gives the counterexample s=1/6 to the old bound. All reported values use the repaired bound, checked by Lean and Z3. The first positive grid point remains T=.001.

[Fourth-moment code](glue.py) · [Enclosures](glue.log). Expand $s=(6-\chi_3-\bar\chi_3)/9$ by fundamental and conjugate tensor products. For pure heat the first k−1 derivatives and constant of $\mathbb E s^k$ vanish for k=3,4, checked by exact integer sums of multiplicities times Casimir powers. A center jump has s=1 and probability $\frac23(1-e^{-gZ})$. Mixed corrections are $O(BZ+Z^2)$ at fixed g. Thus both expectations start at $2gZ/3+O(T^3)$ since $B=O(T),Z=O(T^2)$. At R=1 the full-minus-halves gap is

$$g e^{-1}T^2/6+O(T^3).$$

It is strictly positive for sufficiently thin rectangles for every fixed g>0. At g=1,T=.001 the gap is $2.14207153\,10^{-8}$, certified. Heat, center and a fixed mixture with both times proportional to area gave no positive gaps. This rules out **the whole proposed family of marginals** as one ordinary SU(3) link law on arbitrarily fine tilings. A finite cutoff could hide the contradiction.

**Only three representations.** [Follow-up](three-plan.md) · [Arb](three.log). Write $y=2\,\mathrm{Im}\,\mathrm{tr}(U)/(3\sqrt3)$. For three eigenangles summing to zero, the imaginary trace has magnitude four times the absolute product of their half-angle sines. Since $s=(4/9)\sum\sin^2(\theta_j/2)$, AM–GM gives $y^2\le s^3$. Use $L=3y^2-2s^2$ and $H=43s^2-42y^2$. The same event bounds hold since $43s^2-42s^3-1=(1-s)(6s-1)(7s+1)$. Lean checks the threshold algebra given the trace bound. With t,h,u the normalized triplet, octet and sextet means,

$$\mathbb E s^2=\tfrac49[1-2t+(1+8h+6u+3t)/18],\qquad
\mathbb E y^2=2(1+8h-6u-3t)/27.$$

These identities use $3\otimes\bar3$ and $3\otimes3$. At R=T=1 and g=.0001 the gap is $3.67019235\,10^{-6}$. Errors bounded simultaneously by ε in all six normalized means move this gap by at most $(11198/81)\epsilon$. A common systematic error of order $3\,10^{-8}$ could mask it. Eleven of 35 points violate the bound. The test is inconclusive at g=1. Neither the three-channel nor fourth-moment result excludes other models with the same static energies but different finite rectangles.

## A common-field rival that pays a measurable price

The mathematical reviewer proposed two independent families of SU(3) Brownian lines. Take white noise along each axis with transverse covariance $e^{-|\Delta|}$, rate d=.975, fundamental generator squares summing to I. Give the other axis a statistically exchanged copy. Add independent center flux with each sign of jump at rate b/3 per area, b=.025. The covariance is positive by the stationary Ornstein–Uhlenbeck construction. Any finite set of axis-aligned measurements shares the same increments and center cells. Correlations between bounded distant laboratories decay because in one direction the Gaussian covariance decays, in the other the supports separate, and disjoint center cells are independent. Coordinate axes and a correlation length are supplied.

For parallel transport on two vertical lines separated by R, covariance $z=e^{-R}$ splits the generator into independent and common parts. On $r\otimes\bar r$ the decay rates are $d[c_r(1-z)+c_s z/2]$ for irreducible s, by squaring the simultaneous generators on the common part. Contract the horizontal endpoints in the Hilbert–Schmidt inner product. Expanding the horizontal holonomy in orthonormal Gaussian chaos, opposite sides have cross factor $e^{-nT}$ at degree n by the Gaussian generating function. The resulting weights are squared norms of the projected horizontal coefficients divided by dimension, all nonnegative. Degree zero has singlet weight $e^{-d c_r R}$, giving

$$V_r=b k_rR+d c_r(1-e^{-R}).$$

This establishes rectangle transfer positivity, leaving full reflection positivity of the theory open. For the triplet let $C(x,y)=e^{-dx(1-e^{-y})}$ and $D(x,y)=C(x,y)e^{-9dx e^{-y}/8}$. Contracting the singlet and traceless projectors gives $e^{-bRT}[CC'-8(C-D)(C'-D')/9]$ with prime exchanging arguments. In particular the equal-area aspect effect is real.

[Sampler](crossed.py) · [Batch sums, squares, means and standard errors](crossed.log). Each row below has 4096 independent trials at 32 steps per half edge. The same tests at 8 steps are retained. In all 32,768 trials subdivision by transported matrix products, link unitarity, determinant, conjugation and reversed traces passed within 10⁻⁸. The comparison tolerance for sampled means was six empirical SE plus .02 divided by steps, a diagnostic without a joint coverage claim.

| R,T | Continuum triplet | Sample ± one SE |
|---|---:|---:|
| 1,1 | .256463 | .258879 ± .003975 |
| 2,.5 | .283173 | .286588 ± .003980 |
| .5,2 | .283173 | .276320 ± .004023 |
| .5,.5 | .628939 | .627402 ± .002778 |

With b+d=1, matching the short octet ratio within 5% requires d≥.95. This leaves at most 5% of the original fundamental slope at long distance. Adding an independent center field to restore exact fundamental slope would require a mismatch rate $h(R)=R-d(1-e^{-R})$. On three parallel lines, a mismatch across both spans needs at least one mismatch across the halves. Taking a thin strip requires $h(2R)\le2h(R)$, violated by $d(1-e^{-R})^2$ (Lean). At R=20 even the finite mismatch test needs thinner strips, failing to detect it at T=.01 and succeeding at .001. The rival has common links and a large-distance triplet string. It remains a pure-gauge comparison and fails the dynamical-matter target.
