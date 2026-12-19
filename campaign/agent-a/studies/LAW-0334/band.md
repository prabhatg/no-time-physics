# Fixing the spectral scale does not restore the fourth response at these counts

[Protocol](band-plan.md) · [Numerical reader](band.py) · [Per-case data](band.dat) · [Independent spectral check and statistics](band_stats.py)

## What changes

The previous 1+1 test varied both sample density and effective bandwidth. Here the retained singular values of the causal commutator satisfy $s/n\ge z/(64\pi)$ on the inner diamond, and $s/n\ge Lz/(64\pi)$ on the host. Both use the **inner** count n for integration. The host volume grows as $L^2$ and a fixed wavelength corresponds to a mode number proportional to L in the high-mode inverse-frequency approximation. This choice holds the intended wavelength cutoff fixed under refinement. It does not imply equal rank or a hard frequency cutoff. The geometry, null half-height one, uniform sampling prior, region flags and massless state rule are supplied.

The commutator is half the signed precedence matrix. Retain both signs after the host cut, compress the real covariance and commutator to the interior, and truncate again. Drop smearings with a constant component by restricting to the perpendicular subspace. In whitened covariance coordinates each noncentral eigenvalue d of the Hermitian commutator gives occupation $1/|d|-1/2$. The modular frequency magnitude is log of one plus reciprocal occupation. No occupation hit the numerical floor in any case. The single central direction is fixed.

The reader uses past minus future counts divided by n for time. Incomparable pairs are ordered by the leading eigenvector of their graph Laplacian. The difference of their two orientation counts divided by n gives space up to reflection. The reconstructed two null orders recover all causal comparisons. Six independent families are nested in n and L. The same events underlie both thresholds and both coordinate choices.

## Locality and independent coordinates

Write a,b,c,d for the responses to $t,tx,t^2+x^2,t^3+3tx^2$. Every common local first-order velocity field gives

$$
tc-2xb-2(t^2-x^2)a=0,\qquad d=3(t^2-x^2)a+6xb.
$$

Three additive constants are fitted to the first identity on even rows inside $|t|+|x|<.8$. Odd rows test that identity and the centered fourth prediction with no new shape parameter. The first error divides by the joint norm of the three geometric terms. The second divides by the centered geometric cubic norm. The denominators differ. A conformal velocity $\pi(1-t^2-x^2,-2tx)$ passes with artificial constant offsets. Adding a nonconstant $tx$ defect to the first response triggers the failure control.

|Inner n|L|Three profiles, z=1|Held-out cubic, z=1|Held-out cubic, z=1.4|
|---:|---:|---:|---:|---:|
|256|4|.0532|.4047|.3930|
|512|4|.0506|.3577|.3529|
|1024|2|.0859|.4239|.4471|
|1024|3|.0516|.3358|.3409|
|1024|4|.0436|.3059|.3048|

At n=1024 and L=4 the three-profile error is .0436 ± .0072 at z=1 and .0488 ± .0063 at z=1.4. Both pass .10. **The cubic fails .25 at both thresholds**, .3059 ± .0427 and .3048 ± .0441. The true-coordinate control still gives .3023 and .3007. Half-widths use the two-sided 95% Student multiplier for six hosts. At z=1 the paired cubic reduction is .0988 ± .0404 for n=256 to 1024 at L=4 and .1180 ± .0621 for L=2 to 4 at n=1024. This measurable improvement prevents concluding a nonzero limiting error.

At the same primary setting, the four normalized coefficients are (.891, .890, .904, .840) and (.871, .860, .910, .846). The first two are magnitudes with the expected minus sign reversed for the coefficients of squared space and time in the first response. The others are the linear space and time coefficients in the second and third responses. All use the geometric normalization. Only the third coefficient passes the ±.10 mean criterion at both cuts. Direct centered errors are (.231, .086, .137, .310) and (.260, .086, .140, .302). Unlike the cubic transfer, these direct tests compare to a specified geometric field.

Temporal and spatial RMS at n=1024 are .01925 ± .00877 and .01933 ± .00767, respectively. All individual coordinate errors remain below .05. These are normalized coordinate estimates given the entire order. Neither supplies an autonomous duration or a physical length. A fundamental metric with the same records is allowed. No extension from this regulated 1+1 diagnostic to a four-dimensional gravitational field is assumed.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python band.py > band.dat` and `OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python band_stats.py`. The calculation adapts LAW-0333's rank, Gaussian and locality routines. An additional direct complex eigendecomposition and Cholesky calculation for n=256, j=0, L=2 checks both thresholds against the numerical oracle to absolute and relative tolerance 1e−7. That check shares probe scoring and sample construction.

The 216 numeric rows use one-based columns 1–5 for n, family j, L, z and coordinate oracle flag. Columns 6–8 hold failed ordered comparisons and rank time and space RMS. Columns 9–13 hold host and inner ranks before shift, positive noncentral count, floor hits and oscillator entropy in nats. Columns 14–17 give normalized coefficients, 18–21 direct centered errors, 22 three-profile error, 23 inferred first-response mean bias divided by π, and 24 held-out local cubic error.
