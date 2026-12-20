# Corrected dark probabilities for fresh patches at finite density

[Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721) · [Registration](repair-plan.md) · [Evaluator](repair.py) · [All draws](repair.log) · [Original comparison](../LAW-0339/continuum.md)

The earlier numbers .00447, .05457 and .33350 are **infinite-density values for fresh patches**. At fixed count 512 the matched predictions with mass squared one are **.003823, .042744 and .259395**. The dominant discrepancy came from comparing a kernel already at its limiting amplitude with finite orders whose mass shift was still substantial. A smaller finite-count discrepancy survives at A=4.

## Which quantity runs?

At fixed scaled area A and N patch events the earlier protocol specifies
$\epsilon=A/N$, $r=\epsilon^{-1/3}$ and $\mu=1/(2r)$. The strict triangular coupling divides the interval weight by $1/2+\mu$. Holding the dimensionless interior area $h=\Delta u\Delta v$ fixed on the rescaled square therefore gives the matched smooth operator

$$
C_{A,N}=\lambda C_A,\qquad
\lambda=\frac{1}{1+(A/N)^{1/3}},\qquad
C_A(x,y)=2A\,1_{y\prec x}\,P(Ah)e^{-Ah},
\quad P(u)=1-2u+u^2/2.
$$

The mass changes the amplitude. The exponential and the polynomial still see the same density and area. This scaling is exact for the ratio of massive and massless finite coupling matrices at fixed order. Replacing the discrete matrix by the smooth operator is an additional approximation. The discrepancy between this smooth family and its limit is generically of order $N^{-1/3}$ because the smooth determinant is differentiable in λ at 1.

Use $a=-1/2+i/4$, $g=1/2-a^2$. Form $V=C_{A,N}(I+a C_{A,N})^{-1}$ **after** applying λ. The branch with the active patch is the ket. Then $z^{-2}=\det(I+g V^T V)$ with the bilinear transpose. The port probabilities for one real field and zero incident phase are $(1\pm\mathrm{Re}\,z)/2$. This is a phase-sensitive prediction using both ports. The visibility alone gives a different statistic.

The evaluator adapts [the earlier Legendre method](../LAW-0339/refine.py). Each coefficient of the causal power expansion becomes $c_j=\lambda A(-A)^{j-1}(j+1)!$. The inverse recursion uses those coefficients at every order. Its trace correction is recomputed for each shift. An independent finite-section phase calculation fixes the square-root sign. Changes in complex z between basis sizes 22 and 26 stay below .000005 for the twelve finite matched cases. The degree 38 versus 52 checks at N=512 pass the 1e−8 gate. These are convergence diagnostics without certified error bounds.

## Fixed-count results

|A|N|Matched dark probability|Order estimate ± sampling SE|Matched complex gap|Gap using limiting amplitude|
|---:|---:|---:|---:|---:|---:|
|.25|512|.003823|.003821 ± .000022|.000006|.001601|
|1|512|.042744|.042583 ± .000176|.000341|.026733|
|4|512|.259395|.259901 ± .000358|.001126|.147308|
|.25|1024|.003944|.003929 ± .000021|.000038|.001333|
|1|1024|.044856|.044903 ± .000145|.000103|.021543|
|4|1024|.273353|.274481 ± .000285|.002268|.118215|

The two computational paths share the interval law. The finite evaluator obtains strict counts by rank prefix sums and computes the Gaussian phase from generalized eigenvalues. All nine archived complex means at N=32,128,512 reproduce to 2e−8. The N=1024 comparisons use twelve new independent permutations per A with seed 340721. The larger samples are held out from the numerical transfer, while the 512 comparison reuses known data. No coefficient was fitted. Values are averages of model probabilities, so the sampling SE covers order variation only.

The matched absolute complex gap is below .01 in all six reported cases. Each gap is below 3% of its corresponding limiting-amplitude error. The rival that replaces A everywhere by λA gives complex gaps .000110, .005041 and .042808 at 512. For A=4 at 1024 it gives .033649. This rejects a general area substitution at the registered .01 scale.

**A finite bias remains.** The A=4 imaginary residuals in units of component SE are −12.87, −6.32, −9.35 and −5.49 at N=32,128,512,1024. Real residuals exceed three SE in magnitude at 32 and 1024. No component of either smaller A case crosses this threshold. These are diagnostic standardized errors on small samples, with correlated components. The absolute gap at A=4 actually grows from 512 to 1024 in this sample.

There is a concrete reason to expect corrections. Given the two endpoints, the interior count K is binomial with N−2 draws and success probability h. Even the factor $\mathbb E[(1-\epsilon)^K]=(1-\epsilon h)^{N-2}$ differs from $e^{-Ah}$ at order $1/N$. The polynomial in K introduces further moments, intervals share interior points and the nonlinear determinant cannot be evaluated on entry means alone. A finite-size expansion of these contributions is still needed to account for the residual quantitatively.

The comparison concerns a fresh oscillator input and an isolated reference. [An interacting exterior](patch.md) changes the asymptote. The nominal scaled area and density establish no physical length or independent time standard.

Run `python -B repair.py >repair.log`. Each trial row gives A, N, zero-based draw and the real and imaginary parts of the complex overlap. The aggregate rows report the amplitude factor, Legendre and discrete results, dark probability, sampling errors, rival checks, basis change and residuals.
