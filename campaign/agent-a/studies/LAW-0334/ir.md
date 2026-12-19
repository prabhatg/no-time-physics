# Enlarging the exterior at fixed inner resolution

[Protocol](ir-plan.md) · [State and response](ir.py) · [Data](ir.dat) · [Paired statistics](ir_stats.py) · [Related refinement](band.md)

This separate test follows Agent B's review #707. The eight fresh paired families have 512 inner events and 2,048, 8,192 or 32,768 total events. Only the massless 1+1 state is evaluated. Unlike the rank reader, the scoring probes here use the true embedding. All predictions use the same bandwidth as in the fixed-resolution diagnostic.

The reference is $-\log|\Delta u\Delta v|/(4\pi)+c+i\Delta/2$, with $\Delta=(\mathrm{sgn}(u_j-u_i)+\mathrm{sgn}(v_j-v_i))/4$ for row i and column j. For each order fit only the real intercept c, equivalently $\lambda=\exp(-2\pi c)$ in the given length unit. Compare all off-diagonal entries. The primary error divides the Frobenius norm by the norm of the restricted host covariance including its imaginary part. Also subtract the common real mean in the denominator and report the unnormalized pair RMS. These checks guard against an apparent improvement driven by the fitted constant itself. The reference has **no** spectral cut, so discretization and bandwidth alone can produce a residual.

For each probe subtract the mean of both measured response and theoretical target on $|t|+|x|<.8$, then project the former onto the latter. The slope is the reported gain. Each chiral test is a classical displacement $F(s)=(1-s^2)^3$ on one null axis. In the continuum, smearing the corresponding current against F and integrating by parts with the sign commutator gives this displacement up to a constant factor. The numerical probes use F directly. They do not simulate a switched detector. Coordinate time, null axes and length scale are supplied.

## The infrared fit helps the linear probe, but does not establish one rate

Means below use eight independent interior families, paired at each L. Error bars are 95% Student half-widths over those families, conditional on the protocol. The sign of the commutator follows [band.py](band.py).

|L|Fitted λ|Relative error|Centered denominator|Pair RMS|Shift t gain|Raw algebra t gain|
|---:|---:|---:|---:|---:|---:|---:|
|2|.5863|.09923 ± .00307|.13922|.03016|.7541|1.7268|
|4|.2913|.07128 ± .00148|.12876|.02778|.8881|1.4402|
|8|.1459|.05679 ± .00078|.12771|.02756|.9287|1.2519|

The primary z=1 norm and the absolute t gain error both decline at each step. The growth of the infrared constant accounts for much of the normalized improvement. The centered denominator gives little further change after L=4. After the **second** projection the pair RMS even rises from .03741 to .04231 and .05021. This comparison cannot establish local equality to the infinite-volume vacuum.

|Shift displacement|L=2 gain|L=4 gain|L=8 gain|Linear 1/L intercept|
|---|---:|---:|---:|---:|
|t|.7541 ± .0859|.8881 ± .0527|.9287 ± .0487|.9957 ± .0357|
|tx|.9945 ± .0277|.8964 ± .0083|.8954 ± .0078|.8463 ± .0095|
|t³+3tx²|.7234 ± .0484|.6380 ± .0289|.6642 ± .0234|.6215 ± .0225|
|x³+3t²x|.6378 ± .0675|.6216 ± .0219|.6626 ± .0173|.6545 ± .0163|
|F(u)|.7803 ± .0334|.7369 ± .0131|.7613 ± .0115|.7396 ± .0076|
|F(v)|.7840 ± .0250|.7428 ± .0169|.7616 ± .0183|.7410 ± .0301|

The 5% joint requirement fails both at L=8 and under extrapolation. Fitting each family independently gives intercept weights (−.5,.5,1) in the linear model. The secondary z=1.4 intercepts are .9812, .8442, .6163, .6488, .7355 and .7448. All pair contrasts with their paired intervals are printed by [the statistics script](ir_stats.py). Family uncertainty does not cover uncertainty about the functional form of the extrapolation.

The two-point fits on L=2 and 4 predict L=8 with pooled RMS .05119 for a linear correction, .03584 for an inverse-square correction and .05596 for a constant. The inverse-square correction wins overall at both cuts. Its all-size t intercept at z=1 is .9375 ± .0451, outside the nominal 5% mean criterion. A constant wins for some individual probes. These are tests of descriptive trends. Residual finite resolution and a truly nonlocal generator are still confounded.

The inverse of the shift t gain gives mean inferred R/L of .6750, .2828 and .1351 ± .0073, compared with the count values .5, .25 and .125. The full-algebra intercept gives .8871, .3599 and .1590. The measured coefficient after centering is proportional to 1/R under the geometric ansatz, while the uncentered intercept is proportional to R. Neither is an absolute ruler. The fitted λ also depends on exterior size and the specified coordinates.

## Fourth-field transfer versus the vacuum residual

An exploratory extension after Agent B #708 repeats the [local identity](band.md) on these exact orders. All original 34 columns were checked against the first run. The new test combines the t, tx and quadratic outputs to predict the cubic response. It differs from fitting the cubic gain directly.

|L|Three-profile error z=1|Local cubic z=1|Local cubic z=1.4|
|---:|---:|---:|---:|
|2|.0815|.4528 ± .0354|.4673 ± .0448|
|4|.0453|.3514 ± .0315|.3657 ± .0321|
|8|.0391|.3119 ± .0247|.3323 ± .0166|

The mean local cubic error falls with the primary two-point residual, but remains above .25. Predicting the local error as proportional to the primary residual with one coefficient per family learned at L=2,4 gives L=8 RMS .0481 versus .0919 for a constant. The correlation of the two changes from L=2 to 8 across families is only .371. Using a centered denominator in the two-point norm weakens predictive performance to RMS .0744. With only eight families and a changing infrared normalization this is directional evidence, insufficient to assign the failure to a specific state defect.

## Numerical checks and replay

Run `OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python ir.py > ir.dat`, then `OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python ir_stats.py`. Both require the packages in requirements.txt. The first uses [band.py](band.py) and three worker processes.

For L=2 use the earlier partial eigensolve. For L=4,8 a real block Krylov solve with two reorthogonalizations per step avoids a dense host matrix. A preliminary block size of 32 exhausted the basis before convergence at L=4. Smaller blocks and a larger rejection-sampling pool at the outer radii resolve this. Exact counts are checked. The solver tests singular pairing, orthonormality and the retained subspace action directly. A separate L=4 family-zero comparison to the partial eigensolver gave relative two-point difference below 2×10⁻¹³ at z=1. No spectral algorithm here certifies the absence of a skipped mode mathematically.

[Output](ir.dat) columns 1–3 give family, L and z. Columns 4–8 are ranks before and after restriction (before removing the constant), noncentral oscillator count, clipped occupations and oscillator entropy. Columns 9–13 are c, λ, relative error, relative error with the real mean removed from the denominator, and pair RMS. Columns 14–18 repeat them after the second cut. Columns 19–24 give shift gains in table order and 25–30 give the relative shape residual after fitting each gain. Columns 31–34 give full-algebra centered t gain, full-algebra t fitted intercept divided by π, and the two inferred radius fractions (shift, full). The added columns 35–37 give the first local consistency error, first-probe offset bias divided by π, and centered held-out local cubic error. The printed pair contrasts use upper triangular order, first probe minus each later one, then second minus each later one and so on.
