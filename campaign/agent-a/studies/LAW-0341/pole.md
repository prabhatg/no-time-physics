# The minimal smeared retarded inverse fails a localized stability test

[Plan](pole-plan.md) · [Acb certificate](pole.py) · [Output](pole.log) · [Prior operator convention](../LAW-0340/four.md)

**A localized source and a localized detector can excite an exponentially growing mean response, at any fixed spatial separation.** The growth rate in late-time limsup for the massless case is at least $0.37559833/k$ with light speed one. At any fixed finite delay the single-order reading converges in mean square to the same response as the spacing tends to zero at fixed k. These two limits give an obstruction to uniform stability. They do not give the relative standard deviation at a particular delay and a fixed physical spacing.

[Aslanbeigi, Saravani and Sorkin, Fig. 3 and §3.5](https://arxiv.org/pdf/1403.1622) already reported a numerical unstable pair for the minimal operator. I certify a pair, extend it to an interval of masses, and test whether spatial and temporal localization can remove its effect. I do not certify the total number of poles. The result applies to the **minimal** four-dimensional list. The [stable approximants](../LAW-0340/family.md), the independent link prescription, and a change of contour or imposed future condition are separate proposals.

## Why the inverse of the mean occurs here

Put $β=4/\sqrt6$, $ρ=\ell^{-4}$, $ε=(\ell/k)^4$, $M=m^2 k^2/β$, and use the [bilinear convention](conformal.md) with kinetic operator $-B+m^2$. At each event solve
$$
(1+M)φ_x-\sum_{y\prec x} ε c(N_{yx})φ_y= k^2 J_x/β.
$$
Use compact smooth external source J, no incoming field, and a compact smooth translated detector g measuring $ρ^{-1}\sum_x g(x)φ_x$. The source values are injected at order events. All fields, coordinates, clocks, profiles, smearing and normalization are prescribed. In particular the detector has temporal extent and spatial extent. Use unconditioned Poisson sampling on the causal hull of the experiment.

The finite inverse is a sum over strict chains. Given the inserted chain vertices, **consecutive open intervals are disjoint**, with no chain vertex inside. Thus the mean product of their deterministic binomially averaged scores is the product of the Poisson means $W(s)=e^{-s}(1-9s+8s^2-4s^3/3)$, with s equal to the respective four-volume divided by $k^4$. The factorial identity for each ordered chain supplies ρ per vertex. This cancels the detector normalization, leaving $ρε=k^{-4}$ per step. Hence the exact mean of the reading is the ordinary continuum pairing of g with the causal inverse of the mean equation. Its interaction kernel is
$$
h_k(x)=k^{-4}\mathbf 1_{x\succ0} W(\alpha\tau^4/k^4),\qquad \alpha=π/24,
$$
with proper duration τ. This argument fails for a fixed total count or an additional geometry weight. It does not assume that *different* chains are independent.

Absolute convergence on any bounded experiment follows by bounding each c by $b_{\max}=16$. A chain of j vertices in a hull containing N events has at most $\binom Nj$ choices. Summing the absolute bound on the terms gives at most $C(N/ρ)\exp(C' N/ρ)$ with constants depending on k, profiles and the fixed domain. Its moments of any fixed order are uniformly bounded as $ρ\to\infty$, by the Poisson generating function. The continuum series has the analogous factorial bound.

**Single-order refinement.** At fixed k and fixed finite experiment, each fixed-length chain sum converges in mean square to its continuum integral. To see this, expand its second moment by pairs of chains. Choices sharing at least one vertex contribute $O(ρ^{-1})$ at fixed length by the factorial identity and the uniform c bound. With distinct vertices, the remaining interval counts divided by ρ converge jointly in probability to the corresponding volumes, even if the intervals overlap. The finitely many extra inserted points cause $O(1/ρ)$ shifts. For such counts the thinning polynomials $c(N)$ converge to W by the binomial-to-Poisson limit. Dominated convergence gives the square of the limiting integral. Finally truncate $N/ρ$ at a large constant using the uniform higher moments. Below this cutoff the tail over chain lengths tends uniformly to zero by the exponential series. This passes convergence to the full retarded observable. No rate uniform in the duration or in $k\to0$ is implied.

## Certifying the mode

Use dimensionless time and spatial coordinates scaled by k. Let q be the Laplace variable with $\mathrm{Re}\,q>0$, p a real spatial Fourier momentum, $s=q^2+|p|^2$. The interaction transform on the principal slit plane is
$$
H(s)=\frac{4π}{\sqrt{s}}\int_0^\infty \tau^2 W(\alpha\tau^4) K_1(\tau\sqrt s)\,d\tau,
\qquad d(s)=1+M-H(s).
$$
For real positive q this follows by integrating over timelike hyperboloids, or the cited ASS transform. Analytic continuation gives the right half-plane formula. The causal inverse has transform proportional to $1/d(s)$ initially for sufficiently large real part of q. The weighted absolute kernel is integrable and tends to zero in norm as that real part tends to infinity. Thus this inverse exists there by its convergent Neumann series. Zeros farther left in the right half-plane are potential instabilities.

For reproducibility the following series avoids integration near a highly oscillatory contour. Define $x=(n+2)/2$, $P(x)=-(2x-1)(2x-2)(2x-3)/6$, and $L_n=[\psi(n+1)+\psi(n+2)]/2$ for the digamma function. Expanding the integer-order Bessel function gives
$$
H(s)=\sum_{n\ge0}
\frac{π\Gamma(x)\alpha^{-x}s^n}{2\,4^n n!(n+1)!}
\left[\frac{P'(x)+(\psi(x)-\log\alpha)P(x)}4
+P(x)\left(\tfrac12\log s-\log 2-L_n\right)\right].
$$
Indeed the $1/y$ term of $K_1(y)$ integrates to zero by the first null moment. The remaining terms are $(y/2)^{2n+1}[\log(y/2)-L_n]/(n!(n+1)!)$. Integrating powers of τ and differentiating for the logarithm yields the formula. On bounded s away from the cut the absolutely summed integrand is dominated by the quartic exponential times at most an exponential in τ and integrable powers and logarithms.

The [script](pole.py) uses 240-bit Acb arithmetic about the exact decimal center printed in its source, approximately
$$
c=-25.38404131011269985+3.79522481694363569i.
$$
On the closed unit disk about c, $23<|s|<28$ and $|\log s|<8$. For n≥120 a bound on a term is its positive prefactor with $|s|$ replaced by 28 times $10(n+2)^4$. This uses $|P|\le(n+1)^3$, $|P'|\le(n+1)^2$, and the digamma recurrence or monotonicity between consecutive integers. The majorant ratio two indices apart is
$$
\frac{49 x}{\alpha(n+1)(n+2)^2(n+3)}
\left(\frac{n+4}{n+2}\right)^4
\le\frac{98}{\alpha(n+1)^3}<10^{-3}.
$$
Summing the two tails bounds the remainder by $1.03\times10^{-153}$. With the first 120 terms, compute Taylor coefficients $A_j$ of the truncated massless denominator through degree 20 by translating the powers and expanding the principal logarithm. The exact denominator at M=0 has modulus below $1.083\times10^6$ on the unit disk by the absolute coefficient bound in the script. Cauchy's estimate adds at most the tail bound divided by $1-r$ for the finite Taylor coefficients and $1.083\times10^6 r^{21}/(1-r)$ for the remaining degrees at radius r.

|Disk radius in s|Allowed M|Upper bound on remainder after subtracting linear term|Lower bound on linear modulus|
|---:|---:|---:|---:|
|10⁻³²|0|7.28 × 10⁻⁴³|1.800 × 10⁻³³|
|.05|0 to .008|.008044|.009004|

The remainder includes the constant and maximum mass shift. Rouché's theorem gives one simple zero in each stated disk, plus its conjugate. For M=0 the principal square root is enclosed at $q=0.375598331440610089+5.052238653972481360 i$ to within $10^{-17}$. In the larger disk $\mathrm{Re}\,q>.37$, by bounding the square-root derivative. The first numerical guess was informed by the published figure. The [final arithmetic](pole.log) is independent of its plot resolution.

## Why smooth finite detectors retain a growing contribution

Take any two smooth compact spatial profiles of nonzero integral, translated to any fixed separation. Use a smooth compact pulse and a smooth finite delay window. Choose their time transforms nonzero in the open right half-plane. One explicit choice of either profile is the law of $\sum_{j\ge1}U_j$, independent uniforms on $[0,a2^{-j}]$. It is supported on [0,a]. Its Fourier transform decays faster than every inverse power by retaining arbitrarily many initial factors, giving a smooth density. The product of Laplace factors $(1-e^{-q a2^{-j}})/(q a2^{-j})$ converges locally uniformly with summable deviations from one. Every factor is nonzero off the imaginary axis, and so is the product. Time reflection or translation preserves this property. The use of an infinite convolution here defines a single deterministic smooth test function.

Let $q_*$ be a rightmost zero of $d(q^2)$ in the open right half-plane. Such a zero exists. For each positive lower bound on $\operatorname{Re}q$, $H(q^2)$ is the Laplace transform of the spatially integrated interaction kernel. It tends to zero at infinity there by exponential domination for large real part and uniform Fourier decay for bounded real part (a compact family in $L^1$). Thus there are only finitely many zeros to the right of any such bound. The certificate implies $\operatorname{Re}q_*\ge.37559833$ at M=0. It is unnecessary to assume the certified pair is rightmost.

For real p, $\operatorname{Re}\sqrt{q^2+|p|^2}$ strictly increases with $|p|^2$ when $\operatorname{Re}q>0$. Consequently no p contributes a singularity to the right of $q_*$ and only p=0 can be singular at $q_*$. After angular integration the delay transform of the mean detector response is proportional to the nonzero temporal factors times
$$
\int_0^\infty \frac{p^2 B(p)}{d(q^2+p^2)}\,dp.
$$
Here p denotes radial momentum and B the angular mean of the spatial Fourier product including the separation phase. B is rapidly decreasing, even and analytic near zero, with $B(0)\ne0$. The portion away from zero is analytic near $q_*$ by the strict increase and the uniform high-frequency bound. This expression agrees with the causal response in its convergent half-plane and continues it to $\operatorname{Re}q>\operatorname{Re}q_*$.

Write $w=q^2-q_*^2$. If the zero has multiplicity j, the local integrand has leading singular part proportional to $B(0)p^2/(w+p^2)^j$. Approach along positive w. For j=1, integrating to a fixed small cutoff b gives $b-\sqrt w\arctan(b/\sqrt w)$, with a nonzero square-root coefficient. The $O(p^2)$ correction in B has bounded first derivative after integration in this case. For j≥2, scaling $p=\sqrt w\,v$ yields a nonzero leading term proportional to $w^{3/2-j}\int_0^\infty v^2(1+v^2)^{-j}dv$. All lower poles and higher powers of p have smaller singular order. No cancellation by the spatial separation, time pulse or analytic remainder is possible.

Thus the transform is nonanalytic at $q_*$. A response bounded eventually by $C e^{bt/k}$ for $b<\operatorname{Re}q_*$ would have a Laplace transform analytic past that point. Restoring physical time T in c=1 units and writing $\Phi(T)$ for the detector record gives
$$
\limsup_{T\to\infty}\frac{k}{T}\log |\mathbb E\Phi(T)|\ \ge\ \operatorname{Re}q_*.
$$
Changing the fixed amplitude unit inside the logarithm has no effect. At fixed k, for each finite bound C there is therefore a fixed finite delay for which $\Pr(|\Phi|>C)\to1$ as $\ell/k\to0$, by the mean-square refinement above. That conclusion orders the two limits deliberately. It does not establish typical long-time growth at fixed spacing, estimate a laboratory time of onset or rule out relative noise below 10⁻³ on a given pulse. A protocol orthogonal to the unstable sector, a different kernel or a nonretarded contour needs separate analysis. A scalar output filter linear in s with a real coefficient cannot cancel a nonreal conjugate pair.

Run python -B pole.py and redirect stdout to pole.log. The numerical certificate covers only the simple-zero disks and resulting Laplace poles. The chain, localization and limit arguments are analytical. The source, detector timing, separation, density and background metric were supplied throughout.
