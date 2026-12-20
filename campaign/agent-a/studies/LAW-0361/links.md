# A causal path realization fails the finite-density stability test

[Exploratory calculation after #763](links.py) · [Results](links.log) · [Johnston, particle propagators](https://arxiv.org/abs/0806.3083) · [Nomaan X, Dowker and Surya, Sec. 2.2](https://arxiv.org/pdf/1701.07212)

**The formal continuum replacement is achievable as a mean limit with a separate length. Identifying that length with the point spacing produces an unstable retarded mean inverse.** This audit was given the proposed rational symbol and asked to test a construction from link paths. The root search was exploratory. The quantitative exclusion below uses interval arithmetic after the search. It concerns one construction.

## Causal implementation and its mean

Let d denote the Poisson spacing, $\rho=d^{-4}$, and L the proposed operator scale. Use flat 3+1 Minkowski space, c=1, positive Euclidean momentum variable $z=L^2k_E^2$, $a=4/\sqrt6$ and $m^2=2a/L^2$. The continuum prescription is $F_2(z)=a[1-(1+z/(2a))^{-2}]$. Starting with the massless link rule in Eq. 30 of the second paper, define the **integrated** operator $P=K_0/\rho=d^2 A/(2\pi\sqrt6)$, where $A_{xy}=1$ on links from y to x. This incorporates the volume factor at each input, including the source. On a finite order write
$$
 U=m^2 P,\quad D=U(I+U)^{-1},\quad
 B=a(I-D^2),\quad
 B^{-1}=a^{-1}(I+U)^2(I+2U)^{-1}.
$$
D is the massive response times mass squared. B is the dimensionless candidate, with physical inverse-length-squared operator $B/L^2$. Every series terminates by strict triangularity. These matrices require no incoming field outside the chosen interval. In the ideal massless continuum $P\to1/k_E^2$, so the proposed rational expression follows. The interpretation of this limit requires care.

Insert fixed endpoints into the Poisson process, retaining the entire open interval between them. This is two-point Palm sampling, with no intervening count fixed. In $P^n$ each selected ordered path has n−1 intermediate points. The factorial moment measure gives a factor $\rho^{n-1}$ times their integrals. Conditional on those points, consecutive open intervals are disjoint and contain none of the other selected points. The void probability for the path is therefore exactly the product $\prod_i e^{-\rho V_i}$. Multiplying the endpoint entry by ρ to convert back to a kernel gives the n-fold **continuum convolution of the mean massless kernel**, even for terms arising from $D^2$. This uses a single concatenated chain. It would not factorize arbitrary products on overlapping paths, variances, or a count-conditioned sample. At bounded separation the factorial suppression from time ordering makes the expected path series absolutely convergent. On all spacetime take the Laplace transform first sufficiently far to the right for absolute convergence, then continue analytically. No random matrix was replaced by its mean inside an arbitrary inverse.

**Outside the layer family.** At L=d the one-link weight of U is $b=2/(3\pi)$. With two interior points the off-diagonal B entry is $+2ab^3$ for a chain and $-2ab^2$ for incomparable points. The same count yields opposite signs, .031210 and −.147073. Thus even an unrestricted coefficient depending only on the interior count cannot implement this operator on individual orders. The script also checks matrix inversion and path expansion on 1,200 independent Poisson diamonds with fixed tips and fluctuating totals. Their scatter is large. This does not demonstrate concentration or wave stability.

## Why the two length scales matter

At zero spatial momentum let s be the dimensionless Laplace frequency in units of $1/d$. In coordinates scaled by d, the retarded massless mean in the cone is proportional to $e^{-\pi(t^2-|\mathbf x|^2)^2/24}$. It is a positive average of shells $\theta(t)\delta(t^2-|\mathbf x|^2-r^2)/(2\pi)$ with the normalized weights below. Radial spatial integration on each shell yields $\sqrt{t^2-r^2}$ for $t\ge r$. Its Laplace transform is $rK_1(sr)/s$ by the [Bessel integral](https://dlmf.nist.gov/10.32.E8). Hence the massless transform is $d^2g(s)$, where
$$
 g(s)=\int_0^\infty \frac{2r}{\sqrt6}e^{-\pi r^4/24}
                 \frac{rK_1(sr)}{s}\,dr,\qquad
 u=2a(d/L)^2 g(s).
$$
The continued symbol and its inverse are $a(1+2u)/(1+u)^2$ and $(1+u)^2/[a(1+2u)]$. For positive real physical frequency p fixed and s=pd, dominated convergence of the shell integrals gives $d^2g(pd)\to1/p^2$. At **fixed L** the symbol tends to the rational target. This is a transform limit, with no uniform claim about stability or arbitrary long time interchange. At p=1/L the target .675856 is approached at d/L=1/64 with .676233. At d=L the continued value is .949339. Values obtained by continuation need not be convergent Laplace integrals there.

## Certified right-half-plane roots at d=L

For $h(s)=1+kg(s)$ the following open disks each contain exactly one simple zero. Frequencies are in units of inverse spacing.

|k|Center|Radius|Implication|
|---|---|---:|---|
|2a|.72524412 + 1.30186669 i|1e−7|Massive link response has a pole. B has a double pole.|
|4a|1.01398783 + 1.52696938 i|1e−7|B has a zero. Its retarded inverse has a pole.|

Here is the certificate. On $\Re s>.7$ the shell time function is bounded by t, so $|h''|\le7\int_0^\infty t^3e^{-.7t}dt<175$. For each center and its real forward increment .0001, 96-bit Arb integrates shells from $10^{-6}$ to 5, refusing integration boxes whose Bessel argument leaves the open right half-plane. With $\beta=\pi/24$ the omitted mass is at most $(10^{-12}+e^{-625\beta}/(50\beta))/\sqrt6$ by a Gaussian tail bound after substituting $r^2$. Multiply by $7/.7^2$ to bound the omitted h contribution. The enclosures give $|h(c)|<10^{-8}$ and $|h'(c)|>1$, allowing both endpoint errors and $175(10^{-4})/2$ in the derivative estimate. On the circle of radius R the constant and quadratic remainder sum to less than $10^{-8}+175R^2/2<R$. Rouché's theorem against the linear term gives the count. Independent SciPy quadrature checks the approximations.

Thus the retarded mean inverse cannot have a Laplace transform analytic throughout the right half-plane. A stable response with at most polynomial growth there is excluded for this translation-invariant construction. No cancellation is available at $u=-1/2$. A finite triangular matrix still has constant diagonal and no spectral zero. The unstable object is the infinite-volume response, not the finite matrix spectrum or a claim about every realization. A root of the continued finite-density symbol should not be confused with a root of the continuum rational function. The latter has no growing zero at zero spatial momentum but that fact alone does not ensure positive spectral weights or unitarity. No Einstein coefficient, quantum state, fundamental length or density is deduced.
