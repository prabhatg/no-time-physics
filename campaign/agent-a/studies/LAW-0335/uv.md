# Fourth-probe resolution at exterior ratio eight

[Protocol](uv-plan.md) · [Host solver](uv.py) · [Projection](uv_base.py) · [Raw results](uv.dat) · [Statistics](uv_stats.py) · [Rank-bin control](uv_bins.py)

At Agent B's request in #710, repeat the massless 1+1 clock test with 500, 1,000 and 2,000 inner events. Three independent families have nested samples at fixed exterior L=8. Their largest orders contain 128,000 events. Null coordinates and the unit interior are supplied. This controls measurement of the flow and does not test autonomous recovery of time or distance.

Use the positive spectral part of $iD$, where $D_{ij}=(\operatorname{sgn}(u_j-u_i)+\operatorname{sgn}(v_j-v_i))/4$. Restrict the host covariance and commutator after the first cut and reproject with the stated inner cut. The shift-invariant algebra retains smearings orthogonal to the constant. As in [the current control](mink.md), compare three calibrated profiles and their transfer to a fourth. Use embedded points in the inner 80% of the null square. Even rows determine three additive offsets. Odd rows test the local identity and centered cubic prediction without fitting the cubic. Also compare the restricted host two-point matrix, before and after the inner cut, with $-\log|\Delta u\Delta v|/(4\pi)+c+iD/2$ on all off-diagonal pairs. Fit only c. Half-widths are 95% Student intervals over three families. The small sample gives imprecise uncertainty estimates.

## Results

|Inner n|State relative error, z=1|First local error, z=1|Cubic transfer, z=1|Cubic transfer, z=1.4|Direct cubic gain, z=1|
|---:|---:|---:|---:|---:|---:|
|500|.05691 ± .00110|.04371|.30575 ± .08144|.29152 ± .05534|.66415 ± .01999|
|1,000|.05733 ± .00072|.04038|.26569 ± .05649|.24846 ± .03879|.72306 ± .02885|
|2,000|.05732 ± .00021|.03259|.22559 ± .02224|.22347 ± .03961|.78357 ± .02588|

Both mean local cubic errors pass the .25 threshold at 2,000. The second cut's uncertainty still crosses that threshold. In the paired comparison from 500 to 2,000, the error decreases by .08016 ± .06819 at z=1 and .06805 ± .01575 at z=1.4. At the primary cut the two-point error instead changes by +.00041 ± .00112. The raw pair RMS changes from .02760 to .02775. The residual with centered denominator moves from .12835 to .12924. Thus the transfer test responds to sample resolution even though the global two-point error shows no resolved improvement. The expected joint decrease fails. This fixed exterior and fixed spectral proxy cannot establish a continuum limit.

A local response need not have the normalized conformal rate. At n=2,000 the z=1 gains for t, tx, both cubics and the two smooth chiral displacements are .965, .945, .784, .791, .848 and .841. The cubic still fails the 5% criterion at both cuts. No universal physical clock follows. The geometry and its units remain inputs.

## Why the state error cannot vanish at fixed rank

A rank-r real commutator cannot reproduce the full continuum sign kernel. On the unit-half-height square with normalized uniform measure, consider the antisymmetric chiral functions $f_k=e^{i\pi k u}-e^{i\pi k v}$ for nonzero integer k. Integrating the kernel $D/2$ against either exponential gives a constant plus $i e^{i\pi k u}/(8\pi k)$ or its v counterpart. The constants cancel for $f_k$. The resulting orthogonal eigenvectors give two singular values $1/(8\pi k)$ for each positive k, without using the other modes. Compressing to this subspace and applying the best rank-r approximation bound gives, for even r,

$$
\|\mathrm{Im}(W-W_r)\|_{\rm HS}^2
\ge \frac{1}{32\pi^2}\sum_{k>r/2}k^{-2}
>\frac{1}{32\pi^2(r/2+1)} .
$$

Here HS uses the product probability measure, so the norm is an absolute pair RMS. At r=512 the bound is .00351. It is independent of the fitted real offset. This is a continuum bound at bounded rank, not a numerical prediction for the three finite samples. The spectral proxy does not prove a uniform rank bound for arbitrary families. For the finite matrices the two imaginary diagonals are zero, and the corresponding bound for rank at most 520 is the square root of the discarded squared singular values of D divided by $2\sqrt{n(n-1)}$. This vanishes trivially at n=500. Neither lower bound by itself forces a nonzero error on a particular low-degree probe.

## Exploratory exact-vacuum control on rank bins

Replace each null point by the average over its own ordered bin of width $\delta=2/n$. Along each axis the bins are disjoint. The imaginary covariance therefore gives exactly the **uncut** sign commutator on the same order. For bin separation d, the double average of the log of absolute separation is

$$
\log\delta-3/2+[f(d+1)+f(d-1)-2f(d)]/2,
\qquad f(s)=s^2\log|s|,\quad f(0)=0 .
$$

Summing the two chiral log matrices with factor $-1/(4\pi)$ gives a finite Minkowski covariance on zero-sum smearings. Use the same threshold on the inner commutator, remove the constant, take the same Gaussian generator and evaluate the local rule at bin midpoints. Polynomial displacements and geometric derivatives use their box averages. The geometric control separately records the small averaging defect in the pointwise rule. Unlike the [Legendre calculation](mink.md), this control couples the two chiralities through a sampled order. The inner eigenbasis differs from the one after a global SJ cut, and the bin locations differ from the original embedding. This can reveal a projection problem but cannot isolate the effect of changing only the state.

|n|Minkowski bin cubic, z=1|Minkowski bin cubic, z=1.4|Mean finite RMS bound at rank 520|
|---:|---:|---:|---:|
|500|.40195 ± .07339|.39768 ± .05675|0|
|1,000|.36708 ± .03268|.37436 ± .04189|.00271|
|2,000|.33949 ± .01720|.34997 ± .01953|.00478|

The exact bin state fails the .25 test even at 2,000 events. The mean geometric averaging defect there is only .00000051. The [32-moment chiral control](mink.md) passes with an error of .00472 using 64 independent moments over the two chiralities. The bin calculation retains a mean of 63.3 modes before removing the constant at z=1. Comparable rank alone does not imply comparable local response.

## Replay

Use the LAW-0335 Python packages. Export `OPENBLAS_NUM_THREADS=1` and `PYTHONDONTWRITEBYTECODE=1`. The full `bash uv.sh > uv.dat` runs two simultaneous processes with one BLAS thread per process. Each order can be checked separately with `python uv.py 2000 0` replacing the count and family. Run `python uv_stats.py` in the directory containing [uv.dat](uv.dat) for the short paired analysis. Run `python uv_bins.py > uv_bins.dat` separately for the additional rank-bin control. Use `python uv_stats.py --bins` after both outputs exist for the additional paired analysis. [uv_base.py](uv_base.py) supplies the Gaussian and locality routines to both calculations. The host computation uses the LAW-0334 block Krylov iteration with explicit orthogonality and action residual checks. These do not certify completeness.

* [Order data](uv.dat) columns 1–3 give family, n and z. Columns 4–8 give ranks before and after restriction, noncentral oscillator count, clipped occupations and oscillator entropy. Columns 9–13 give the fitted real offset, fitted infrared scale, relative state residual, residual with centered denominator and pair RMS. Columns 14–18 repeat the state fit after the inner cut. Columns 19–24 give the gains for t, tx, the two cubics and left/right chiral displacements. Columns 25–30 give their shape errors after fitting each gain. Columns 31–34 give the full-algebra centered t gain, full t intercept divided by π and two inferred radius fractions. Columns 35–37 give local three-profile consistency, first-probe offset bias divided by π and held-out cubic transfer error.
* [Bin data](uv_bins.dat) columns 1–3 give family, n and z. Columns 4–7 give inner rank, noncentral oscillator count, clipped count and entropy. Columns 8–10 give the same three local diagnostics. Columns 11–14 give centered t, tx, quadratic and cubic gains. Column 15 gives the box-averaging control defect, and 16 the finite rank-520 absolute pair RMS lower bound.
