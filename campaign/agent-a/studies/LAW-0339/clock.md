# Testing the normalized field as a modular clock

[Plan](clock-plan.md) · [Estimator](clock.py) · [144 scored cases](clock.dat) · [Results](clock.log)

**The seven-gain transfer fails.** The triangular map is invertible for every finite order, but its inverse can amplify a vacuum fluctuation exponentially. This makes normalizability a weak criterion for a physical state.

## A worst-case bound, found after observing large gains

Consider a stack of antichains of width w. In each layer reverse the second ranking. Let every point in an earlier layer precede every point in a later layer. All elements d layers apart have exactly $w(d-1)$ intervening events. Write $k_d=\epsilon f(w(d-1))/(1/2+\mu)$ as in the [event rule](plan.md). Start the causal linear response with unit displacement on every site of the first layer, zero input elsewhere. All sites in layer j have the same displacement $a_j$, with layers numbered from zero. Thus

$$
a_0=1,\qquad a_j=w\sum_{d=1}^j k_d a_{j-d}.
$$

At $\epsilon=1/2$, $\mu=1/16$, $w=5$, the bracket $(k^2-5k+2)/2$ in the interval kernel is positive at k=0 and all $k\ge5$. Every summand is nonnegative. Keeping only d=1 proves $a_j\ge(40/9)^j$. For one site at depth j the sum of G entries on the first layer equals $a_j$. Cauchy–Schwarz gives its vacuum variance from that layer alone at least $a_j^2/(2w)$. The [exact rational recurrence](clock.log) through j=20 gives gain $1.05616\times10^{13}$ and the looser variance bound $8.17\times10^{24}$ at 105 events. A dense inverse on the explicit ranked order agrees numerically.

For every fixed $0<\epsilon<1$ and finite $\mu\ge0$ choose w above the larger root of the kernel's quadratic and above $(1/2+\mu)/\epsilon$. Then the same proof gives exponential amplification. The result excludes an order-uniform stability bound at fixed parameters if these orders are allowed. It does not prove that such orders dominate the geometry measure. The common mass and smearing can avoid exact poles and still permit large gain. A useful next test is to bound the probability of large row norms of G in the actual preparation, and to account for the work needed to realize them.

## Applying the previous benchmark

The [LAW-0336 analyzer](../LAW-0336/match.md) and shell seeds are reused to test a different state. Each of four families has 512 inner and 1,536 exterior points. Embed the two null coordinates in a square of half-width two, with an inner square of half-width one. The estimator X recovers the coefficients of m nonconstant Legendre polynomials per chirality and discards the constant. Pad X with zero columns on the exterior and solve $YD=X$ in causal order. The compressed reading is $Yq+sXp$, where s=+1 in the registered port and s=−1 in the reversed port. Let v be the input q variance. Then the real covariance C and real commutator M obey

$$
C=v YY^T+(4v)^{-1} XX^T,\qquad M=s(YX^T-XY^T).
$$

The uncertainty inequality is exact because $C+iM/2$ is the product of $\sqrt v Y-i s X/(2\sqrt v)$ with its adjoint. At fixed algebra the squeezed input v=1/8 and the registered v=1/2 are competing states. The analyzer changes neither D nor its input-output response. LAW-0336 assigned positive sign to earlier row, later column. Reversing s tests the effect of this orientation. No gain is fitted to the analytic target.

To avoid squaring a large condition number, first obtain a square root L of C from thin QR of the transposed real matrix $[\sqrt v Y, X/(2\sqrt v)]$. Let d denote eigenvalues of $iL^{-1}ML^{-T}$. Diagonalize this Hermitian matrix and apply the modular frequency $\mathrm{sgn}(d)\log[(2+|d|)/(2-|d|)]$, with the inherited occupation floor $10^{-10}$. Transform its generator back by L. An independent numerical path orders by the second null rank and uses singular value decomposition. The two D matrices agree exactly after relabeling.

All 144 cases have resolved commutators, $4.51\times10^{-10}<|d|<.767$, and no occupations require clipping. Post-score arithmetic flags use relative solve residual $10^{-7}$ and maximum change in diagnostics $10^{-4}$. The worst residual is $1.37\times10^{-9}$ and the largest difference between the two numerical paths is below $1.55\times10^{-7}$. These are numerical checks, without certified forward error bounds. The high-gain response is sensitive to the host even when both numerical paths agree.

## Gain transfer

Use the same 64 by 64 centered interior grid and analytic current moments as LAW-0336. The seven probes in order are $t,tx,t^2+x^2,t^3+3tx^2,x^3+3t^2x,F(u),F(v)$ with $F(r)=(1-r^2)^3$. The cubic column below is the fourth gain. Half-widths use the Student distribution with three degrees of freedom across paired host families. They describe sampling variability of this experiment.

|m per chirality|Analytic cubic|Primary cubic ± 95% half-width|Largest mean absolute gain error|Mean relative covariance discrepancy|Mean relative commutator discrepancy|
|---:|---:|---:|---:|---:|---:|
|8|.86832|−.00273 ± .00697|.99638|9.80 × 10¹¹|431|
|16|.96655|−.21769 ± .48271|1.28791|1.65 × 10¹²|740|
|32|.99112|−9.22048 ± 23.25984|10.21160|8.23 × 10¹²|2,044|

At m=8 the model nearly stalls. The small local consistency and cubic prediction errors there merely show that near-zero predictions agree with each other. At m=32 the 95% half-width is far too broad to infer a precise population rate. The predeclared 5% rule fails at every m. The rank-midpoint, reversed-port and squeezed comparisons all fail as well. With ε=1/64 and reversed port the cubic means become +.05158, +.05105 and +.05119. Even fitting a common multiplier after the fact to all seven mean gains in this control leaves RMS errors .250, .307 and .322. This control changes the smearing. It does not establish a converged continuum limit.

Here the order supplies precedence and ranked samples. The benchmark supplies the embedded coordinates or rank normalization, reference continuum, analysis grid, oscillator scales and the modular parameter. Simulated interventions require a launch and a readout. The observables are predicted from a covariance, with no demonstrated autonomous physical readout. A background metric giving the same records survives. No physical duration or length has been derived.

Run `python -B clock.py > clock.log`. The script uses one BLAS thread and regenerates clock.dat. Columns 1–5 give family, ε, coordinate mode (0 embedded, 1 rank), m and variant (0 primary, 1 reversed, 2 squeezed). Columns 6–10 give relative solve residual, factor condition, change across numerical paths, and relative covariance and commutator discrepancies from analytic moments. Columns 11–15 give minimum and maximum absolute d, clipped count, consistency and cubic transfer errors. Columns 16–22 are the seven gains and 23–29 their centered profile errors.
