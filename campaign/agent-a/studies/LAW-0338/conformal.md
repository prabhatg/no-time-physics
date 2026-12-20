# Does the same order operator supply a Weyl response?

[Design](conformal-plan.md) · [Code](conformal.py) · [Interval output](conformal.log) · [Paired batches](conformal.dat)

**The registered transfer fails.** One apparent match in the phase at eight events reverses under the second shape test. The geometric prior can have nonzero changes in every mean interval count while its normalization stays exactly constant. A central charge cannot be read from those changes alone.

## Two shapes and two signatures

Sprinkle a fixed number of independent events into the unit null square. Set $y=2u-1$, $f(u)=2(1-y^2)y$, $g(u)=(1-y^2)(5y^2-1)$. With $r=\pm1$ use

$$
h_r=f(u)g(v)+r g(u)f(v),\qquad e^{2\sigma}=1+t h_r.
$$

Both marginals stay uniform, the total area stays fixed, and the boundary has $\sigma=0$. The analysis is about the response of a prescribed density at fixed n. Sorting by u and retaining only the v-permutation discards absolute coordinates. A pure null reparametrization with normalized density $p(u)q(v)$ gives independent marginal ranks, hence exactly the same permutation law for every choice of p and q. No order statistic can see such a change. With access to the supplied coordinates the positive-control derivative of mean h at zero equals $\int h^2=8192/33075$.

For a one-real-scalar reference, [Codello, Eq. 16](https://arxiv.org/pdf/1004.2171) with the metric exponent $2\sigma$ implies the flat Euclidean bulk term $+\int|\nabla\sigma|^2/(24\pi)$ in log Z. Here that is an extra comparison using u,v as orthogonal axes. In Lorentzian null coordinates the signed gradient contraction with volume factor is $-2\sigma_u\sigma_v$. Use it as a **conditional** action benchmark for the phase and also test the opposite sign. The quadratic coefficients in t are

$$
E=\frac{\int f'^2\int g^2+\int g'^2\int f^2}{48\pi}=.1084034031,\qquad
P_r=-\frac{r(\int f'g)^2}{24\pi}=-r\,.04434684673.
$$

Mass, boundary Green function, measure on null boundaries, regulator and analytic continuation have not been derived. Neither formula asserts that the absolute value of a finite indefinite determinant must have the Euclidean anomaly. In particular a global Fresnel signature is piecewise constant for a continuously varying nonsingular matrix of fixed size.

## Exact rank integration

At t=0 condition on permutation p. The two ordered samples $U_i,V_j$ are independent sets of uniform order statistics, indexed from 1. Relative to the uniform permutation law, the probability multiplier is

$$
W_p(t)=\mathbb E\left[\prod_i(1+t h_r(U_i,V_{p_i}))\right].
$$

Its linear and quadratic coefficients are sums over single sites and unordered distinct pairs. For $i\le j$ use $\mathbb E[U_i^a U_j^b]=(i)_a(j+a)_b/(n+1)_{a+b}$ with rising factorials, by conditioning on $U_j$. Each coordinate needs degree at most eight. One common denominator $(n+1)_8^2$ suffices. All coefficients were summed as integers before division. They sum to zero over permutations at both positive orders, as required by normalization.

For $H_k$ the interval histogram, set $w_k=2^{-k}(1-2k+\binom k2)$ and $S=2n-2\sum_k w_k H_k$. Use the symmetric operator M with diagonal −9/16 and comparable off-diagonal $w_k/4$. The three responses are the mean of $-\frac12\log|\det M|$, the graph control $-\frac12\log T$ with one pin per component and the unwrapped phase $\pi\,\mathrm{signature}(M)/4$. M can be indefinite. Its magnitude gives a positive surrogate weight and its phase enters a distinct oscillatory prescription.

For every permutation at n=4,6,8, scale M by $2^n$, compute an integer characteristic polynomial, and count positive roots by sign changes. This is exact because all roots are real and none are zero here. Adding one unit to a Laplacian diagonal per connected component gives the product of its tree counts. Group terms by histogram, determinant magnitude, tree count and signature. The log and ratio calculations use 144-bit Arb/Acb enclosures. The enclosures cover arithmetic for these finite inputs only.

## Score

Values are coefficients of $t^2$, half the second derivative. Each cell gives the + and − shapes in that order, at zero gravity inverse temperature. Linear terms vanish. The transformation $(u,v)\mapsto(1-u,1-v)$ reverses the order, preserves these observables and sends $h_r$ to its negative.

|n|M magnitude log|Graph log|Fresnel phase|
|---:|---:|---:|---:|
|4|−.000508 / −.002897|−.000317 / .002658|0 / 0|
|6|−.013015 / −.010056|.016884 / .033224|.030314 / −.010179|
|8|−.070612 / .003175|.063042 / .100570|.044796 / −.019651|
|Reference|.108403 / .108403|.108403 / .108403|−.044347 / .044347|

No model passes both shapes and sizes 6 and 8 within the 20% bands. With the opposite phase convention .044796 looks close for one shape but the other misses by more than half. The score sums squared errors in units of those bands across the four comparisons, with penalty 2 per fitted scale. Supplied unit-scale scores are 152.95, 34.35 and 261.73 respectively, or 25.10 with reversed phase sign. Retrospective best single scales −.209, .493 and −.592 yield penalized scores 8.85, 10.63 and 10.42. This is a tolerance diagnostic, not a likelihood.

## Bare gravity and the cancellation hypothesis

Let $Z_0(t)=\sum_p W_p(t)e^{-\beta S_p}/n!$. The output also reports each conditional mean with this weight and the extra log of the matter-weighted sum relative to $Z_0$. The latter averages weights before taking the log, retaining the complex phase for the Fresnel comparison. These differ from the mean logarithms above.

|n=8 observable|β=0, + / −|β=.10, + / −|
|---|---:|---:|
|Mean links|−.096615 / −.209223|.005184 / −.197486|
|Mean action|.102270 / .804442|−.166149 / .685148|
|Bare log Z|0 / 0|.002166 / −.074428|
|Additional M log Z|−.070086 / −.006920|−.093891 / .008406|
|Additional graph log Z|.078899 / .087668|.055609 / .085671|
|Additional complex log Z, imaginary part|.034295 / −.017538|.043203 / −.033369|

At zero β the bare log Z vanishes identically by normalization even though the action responds. Indeed $\partial_\beta\log Z_0=-\langle S\rangle$ gives a derivative in the independent temperature parameter. Dividing the β=.10 bare coefficients by E gives .020 and −.687. A single scalar coefficient cannot explain these two values. No exact bare cancellation occurs in the tested sums. More generally multiplying every geometry weight by the same external $e^{\lambda t^2}$ shifts the coefficient by λ while leaving *all* normalized order statistics unchanged. An absolute normalization, physical field state and continuum prescription are necessary. Inferring a bare central charge from sampled interval means alone would assume what is being tested.

## Larger size checks and the singularity

Twelve independent batches of 40 common draws at each size pair $t=0,\pm.4$ by inverting the conditional CDF of v. The finite even response is the average at ±.4 minus the zero reading divided by $.4^2$. The 80-point-per-axis numerical gradient reference at this amplitude is .117403 for the magnitude and $\mp.047569$ for the phase. The marked linear response lies between .2468 and .2509 across all six combinations, consistent with the expected .24768 within nominal 95% batch intervals.

The [singular witness](singular.py) gives an exact obstruction for every n≥21. Every specific permutation has positive probability at these amplitudes. The unregularized log-magnitude expectation diverges even though none of these random draws found a near-zero eigenvalue at the registered threshold. The raw M and phase diagnostics in the log must not be used as evidence of a finite unregularized integral.

After learning of the witness, I retained all draws and added $-\frac14\sum_\lambda\log(\lambda^2+\delta^2)$ at δ=.01 and .5. This changes the theory. At n=160 the .5 regulator gives .43994 ± .11579 and .48071 ± .13862 against .11740, with nominal 95% Student half-widths over independent batches. The graph gives 2.790 ± 1.232 and 2.833 ± 1.340. The .01 regulator is too noisy to decide. No local continuum coefficient is established. Degree growth alone would not prove that every rescaled graph operator fails.

Run `python -B conformal.py >conformal.log` with the study dependencies. The batch file columns are n, shape, finite difference order, batch, action, links, M magnitude log, graph log, phase, .01 and .5 damped logs and marked control. The 144 rows preserve the independent statistical units. No sampler time was used. The square, null axes and spatial scale are supplied. An equal-record metric remains allowed.
