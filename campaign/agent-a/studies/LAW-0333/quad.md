# A finite-diamond control with no sprinkling noise

The [quadrature](quad.py) uses the same state prescription, thresholds, displacements and fits as the order study. It was implemented independently using the parent covariance formulas and the shared protocol, without seeing the random-order scores. It uses both null coordinates throughout. This is a deterministic continuum **approximation** with finite host, double spectral cut and frequency regularization.

## Reduction and normalization

On a midpoint tensor grid with $M=Lm$ bins along each null axis, let $S_{ij}=\operatorname{sgn}(j-i)$ and let $J$ have all entries one. The matrix is

$$
\Delta=\frac{n}{4m^2}(S\otimes J+J\otimes S).
$$

The weight is $N/M^2=n/m^2$ with $N=L^2 n$. A within-bin tie has zero average sign by exchange of the two integration points. The tensor sum maps into functions of the form $g(u)+h(v)$ and kills products of two zero-mean functions. A Helmert basis splits the range enclosure into a constant plus symmetric sums, and antisymmetric differences. For a unit one-dimensional contrast $q$ use $(q_i\pm q_j)/\sqrt{2M}$. Each parity block sees the corresponding one-dimensional sign matrix times $M/4$ before applying the weight. In the even block the constant row and column acquire a factor $\sqrt{2}$ each. Restriction takes central bins and re-expands in the inner basis. The executable checks these formulas by explicit tensor multiplication at $M=12,m=8$.

After the host cut, restrict $|i\Delta|/2$ and the cut commutator, then retain the prescribed inner commutator modes. Only the even sector has a constant component. In the shift-invariant variant use the kernel of the retained basis's constant row before Cholesky whitening. A one-dimensional center remains, gets frequency zero, and contributes no oscillator entropy. This convention omits any classical entropy of the center. The odd sector is identical in the two variants by symmetry. The odd observable $tx$ therefore tests the exterior independently of this shift prescription.

## Results

[Rows](quad.dat) at $m=256$, $n=1024$, $z=1$ for the shift-invariant algebra. Ideal curvatures and rates equal one after the indicated sign change. The last four columns are centered relative RMS errors.

|L|−aₓₓ coefficient|−aₜₜ coefficient|bₓ|cₜ|Linear|Odd|Quadratic|Cubic|
|---|---|---|---|---|---|---|---|---|
|1.5|.783|.783|1.540|1.036|.229|.423|.058|.220|
|2|.785|.785|1.231|.936|.226|.177|.083|.060|
|3|.864|.864|1.084|.933|.158|.061|.068|.038|

Here aₓₓ and aₜₜ denote the coefficients multiplying the squared coordinates, without the factor two of a second derivative. At $L=3$ all four RMS margins pass. Both curvatures still miss the ±.10 coefficient tolerance at both cuts, with magnitude .875 at $z=1.4$. For comparison, at $z=1$ the full algebra gives a linear centered RMS of 1.140, curvature magnitude 2.139 and intercept 1.787. Centering the full flow cannot reproduce the restricted flow. A shift-restricted intercept has no invariant interpretation.

Changing $m$ from 128 to 256 over all cases changes the linear curvature by at most .0129, the leading odd and quadratic rates by .0213 and .0061, and any centered relative RMS by .0183. Retained inner rank changes by as many as 14 and the mixed cubic coefficient in the odd fit moves by up to .0814. These are observed changes, with no bound on extrapolation error. The remaining mismatch can occur even without order reconstruction error. This test leaves the finite state, spectral projection and clipping effects entangled.

## Numeric row format

Run `OPENBLAS_NUM_THREADS=1 python quad.py > quad.dat`. Columns are one-based.

|Columns|Quantities|
|---|---|
|1–5|Inner bins m, exterior factor L, equivalent inner count n, threshold z, shift flag (1 restricted)|
|6–10|Host rank, inner rank before shift, positive noncentral modes, occupations below floor, noncentral entropy in nats|
|11–13|Linear probe coefficients in 1, x², t² divided by π|
|14–17|Odd probe coefficients in 1, x, x³, xt² divided by π|
|18–21|Quadratic probe coefficients in 1, t, t³, tx² divided by 2π|
|22–24|Centered relative RMS for linear, odd, quadratic|
|25–27|Raw relative RMS in the same order, included as a convention-dependent diagnostic for restricted outputs|
|28|Centered relative RMS on the cubic challenge|
