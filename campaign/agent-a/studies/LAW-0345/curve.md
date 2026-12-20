# Scalar curvature, elapsed time and length from the same cone readings

[Agent B #731](https://github.com/prabhatg/no-time-physics/pull/731) · [Forecast](curve-plan.md) · [Evaluator](curve.py) · [All distributions](curve.log)

## What is minimally sufficient?

Assume a smooth positive spatially flat FLRW scale factor a, comoving immediate echoes of fixed unknown comoving half-width d, and the [calibrated direct conformal cone](../LAW-0344/rays.md) with independent Poisson records of intensity κ. Use $c=1$ and scalar convention $R=6a''/a^3$ with conformal derivatives. Supply the apparatus and causal comparisons for gating each return. The abstract tree alone lacks them. Let x be the center of one round trip. Integrate the direct cone backward from the receiver to the reflection slice, with the source volume factor, to obtain
$$
Y(x,d)^2=2\mathbb E[N]/κ=2d^2\int_0^1(1-u)\,a(x+du)^3/a(x+d)\,du.
$$

**In de Sitter** set $a(x)=a(0)/(1-Ha(0)x)$ and $q=Ha(0)d<1/3$ for expanding histories. The integral $2\int_0^1(1-u)(1-qu)^{-3}du=1/(1-q)$ cancels the receiver denominator. Hence $Y_j=Y(jd,d)=L/(1-jq)$, $j=-2,0,2$. Two means are necessary and sufficient in this two-parameter family. One return fixes a length and leaves H free. The center and preceding return give $q=(Y_0/Y_{-2}-1)/2$. The tested reader uses both outer counts to estimate the signed trend,
$$
L=Y_0,\quad q=\frac{Y_2-Y_{-2}}{2(Y_2+Y_{-2})},\quad
D=2L\,\mathrm{atanh}(q)/q,\quad R=12(q/L)^2.
$$
D is proper duration on the emitter rail, L the intrinsic length at reflection. Use the continuous limit at zero. The count reader substitutes $\sqrt{2N/κ}$, assigning zero to undefined ratios. It uses no H or elapsed-time gate. The evaluator reports lengths and durations in units $H^{-1}$ and scalar curvature in units $12H^2$ of the reference model.

**For general smooth flat slices** expand the same cone. Averaging u and its square gives 1/3 and 1/6, respectively. Thus
$$
Y(x,d)=d a(x)+d^3\left[\frac{a'(x)^2}{4a(x)}-\frac{a''(x)}8\right]+O(d^4).
$$
The cubic correction cancels to leading order in the symmetric second difference. One scalar statistic at shrinking widths suffices,
$$
R=\lim_{d\to0}\frac32\frac{Y_2-2Y_0+Y_{-2}}{Y_0^3}.
$$
The bias is $O(d^2)$ for smooth profiles. Three equally spaced totals are minimal for a single-width linear second-difference numerator. Nulling the unknown constant and linear terms with two distinct offsets forces both weights zero. This minimality holds only in that class. Even **one** type of cone mean measured across a continuum of nested sizes can supply the needed derivatives. For example $M(d)=Y(2d,d)/d$ has coefficients $a,2a',15a''/8+a'^2/(4a)$ up to second order about zero, with unknown common comoving scale absorbed by a coordinate rescaling. It needs a common reference event and known size ratios. Neither procedure determines general anisotropic curvature. A bulk Benincasa–Dowker scalar would use interval layers inaccessible to these three direct counts. The [prior bulk-volume comparison](../LAW-0344/geometry.md) tested another one-sided estimator. The present stencil refers to the central reflection and reads retrospectively after the last return.

Taking an ever smaller diamond at fixed intensity fails. The absolute fluctuation of Y at large count is about $1/\sqrt{2κ}$. One needs $κL^6 R^2\gg1$ to resolve a nonzero scalar with this stencil. Bias and noise thus have opposite dependence on width.

## Tests, including the failures

Synthetic $H=6\times10^9$ GeV, $\ell=7.5\times10^{-25}$ m, $m=6.445\times10^8$ GeV give $H\ell/(\hbar c)=22.805$. The tested separations are all **below** this candidate length. The model supplies the independent flux density $κ/H^2=409600$ in natural units, multiplied by the dose column. If instead $κ=1/\ell^2$, the central expectation at q=.1 falls to about $9.6\times10^{-6}$. Neither dense measurements nor validity of the direct-cone approximation below ℓ follow from that length. These are conditional instruments.

Relative RMS in percent over 8192 independent count triples per row, with 95% Monte Carlo half-widths, signed quantiles and individual failure counts in the [log](curve.log). No count was empty. All cases retained.

|q or control|Dose|Duration|Length|Scalar using dS|Scalar using stencil|
|---|---:|---:|---:|---:|---:|
|.02|1|5.51|5.51|265|4643|
|.10|1|1.105|1.105|8.00|37.43|
|.25|1|.444|.444|1.37|33.64|
|.02|10⁶|.00563|.00563|.195|4.28|
|.10|10⁶|.00111|.00111|.00790|4.17|
|.25|10⁶|.00044|.00044|.00137|33.33|
|Flat|1|1.115|1.115|.269 absolute|34.50 absolute|
|Earlier flux twin|1|4.02|6.63|100|100|
|Earlier flux twin|10⁶|3.865|6.542|100|100|

At .10 the de Sitter scalar passes the 10% RMS gate while 1688 individual orders exceed 10%. The limiting stencil ratio in de Sitter is $1/(1-4q^2)$, explaining the persistent .25 failure. The [earlier rival](../LAW-0344/rays.md) still has exactly the flat cone means on the reference apparatus. In reference units its true scalar is +1135.54. The population stencil returns zero, then −102.99 at quarter width, then +1135.53 after eleven halvings at infinite dose. This rival is outside de Sitter. The [new equal-duration rival](clocks.md) even defeats full echo timing. D and L thus remain separate tests. A fundamental metric can supply every record above.
