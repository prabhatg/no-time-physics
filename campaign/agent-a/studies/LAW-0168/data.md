# What the six bins can and cannot distinguish

**VERIFIED conservation in the homogeneous projection.** Let J be vacuum plus *added* radiation R in today's critical units after subtracting separately conserved reference matter and radiation. For nonnegative deposition dL from vacuum,
$$
dV=-dL,\qquad d(a^4R)=a^4dL,\qquad
\frac{dJ}{d\ln(1+z)}=4R,\qquad 1+w_{\rm eff}=\frac{4R}{3J}.
$$
The jumps cancel exactly. A positive J cannot peak or cross −1. This conclusion covers any distribution of event energies under those assumptions. A pure evolving vacuum alone is not the conserved source. A different matter subtraction, inhomogeneous light propagation or negative enthalpy could change an inferred w. No CPL reconstruction is made.

**CONDITIONAL generating rule.** First arrivals $t_i$ in scale factor have CDF $1-e^{-x(a)}$ on the prescribed history, with an atom for no arrival. Use
$$
L_{\rm lost}(a)=N^{-1}\sum_{t_i\le a}[1-(t_i/a)^4],\quad
J=C-bL_{\rm lost},\quad C=D_0+b\,E[L_{\rm lost}(1)],\quad D_0=.69991.
$$
The mean comoving heat per b is $\int a^4e^{-x}dx$. The numerical reference gives present x=.129109667, hit probability .1211224, heat .06078809 b and loss .06033434 b. [Monotone balls](packets.log) independently enclose x and the hit rate. Without the additional constant, C=b and mean J=.939666 b. The calibration supplies the missing vacuum energy. The one-worldline projection uses a homogeneous radiation dilution equation for each path. It cannot propagate local momentum or turn a single inhomogeneous universe into a sample of homogeneous surveys.

**VERIFIED score definition.** Same [Table IV inputs](desi.txt) from [DESI DR2 II](https://arxiv.org/pdf/2503.14738), z=.510,.706,.934,1.321,1.484,2.330. With $E^2=.3/a^3+.00009/a^4+J$, use $F_i=E_i\int_0^{z_i}dz/E$. The six terms are $(M_i-F_i H_i)^2/[\sigma_{M,i}^2+F_i^2\sigma_{H,i}^2-2F_i c_i\sigma_{M,i}\sigma_{H,i}]$ where M,H denote the two distance ratios and c their reported correlation. The test discards absolute scale, inter-bin covariance and growth. It is a retrospective diagnostic. The [frozen design](protocol.md) compares against the same trapezoid grid as constant J. Its scores are 6.21634, 6.21655 and 6.21656 at 8,32 and 128 panels per interval.

**VERIFIED sample counts.** Denominator 32,768 in each cell. All live. “Joint” means J today in [.6,.8] and score ≤ matched flat. Other counts are marginal. Columns after Joint use 128 panels. [All rows](membrane.log) · [second evaluator and exact binomial confidence limits](validate.log) · [packed decisions](membrane.b64).

| b | N | Joint 8 / 32 / 128 | In band | ≤flat | ≤12 | within .01 | median Δscore |
|---|---:|---|---:|---:|---:|---:|---:|
| .69991 | 1 | 317 / 192 / 190 | 29478 | 1318 | 30997 | 19 | +.45094 |
| .69991 | 4096 | 32768 / 32768 / 32768 | 32768 | 32768 | 32768 | 0 | −.49045 |
| .0069991 | 1 | 32518 / 32521 / 32521 | 32768 | 32521 | 32768 | 29793 | −.000428 |
| .0069991 | 4096 | 32768 / 32768 / 32768 | 32768 | 32768 | 32768 | 32768 | −.005862 |
| .0000069991 | 1 | 32553 / 32553 / 32553 | 32768 | 32553 | 32768 | 32768 | −4.80×10⁻⁷ |
| .0000069991 | 4096 | 32768 / 32768 / 32768 | 32768 | 32768 | 32768 | 32768 | −5.87×10⁻⁶ |

**VERIFIED limitations.** Zero peaks at all grids. Strong single-channel fine joint frequency .580%, marginal 95% interval [.501%,.668%]. The coarse quadrature materially overcounts. Each 32768/32768 has marginal 95% lower limit .999887. Rows share paths and errors across amplitudes and grids. 28,734 single-channel histories had no event. The full large-b improvement at 4096 exceeds the numerical linear anisotropy screen. All the small-b, many-channel comparisons are essentially ties. A lower score is insufficient for detection.

**CONDITIONAL feedback challenge.** [Exploratory mean results](mean.log) iterate the causal moments differentially on the changing *mean* expansion, retaining the original intercept. For largest b the 128-panel shift moves from −.49102 to −.47261 and present mean $1+w$ from .08105 to .07885. Holding the calibration while halving the speed gives +.30628 with feedback. This changes the sign. No pathwise perturbed Einstein solution is assumed.

## Collapse and the small-number subtraction

**VERIFIED conditional bound.** In the late integrable [packet approximation](jps/README.md), set $S=\xi\Omega_b/H_*$, $a_i=1/1100$. Prior accumulated vacuum enters the offset. The additional radiation starts at zero. At fixed reference E,
$$
\bar R=Sa^{-4}\int_{a_i}^a du/E(u),\qquad
\bar J-D_0=S\left[\int_a^1(u^{-4}-1)du/E(u)+(a^{-4}-1)\int_{a_i}^a du/E(u)\right].
$$
The leading heat today is .5325 S. In one present comoving Hubble cube the centered cumulative injection martingale W has terminal variance $\beta\int_{a_i}^1 da/(a^7 E)\le8\beta\,1100^6$. Doob's maximal inequality for $W^2$ gives probability below $5.9\times10^{-32}$ of exceeding $10^{-30}$ in absolute value even at the historical trial. Integration by parts in $a^{-4}\int u^4dW$ bounds the heat error by twice that threshold and J error by three times. All grids and endpoints are covered at once for each trial.

**VERIFIED enclosures.** [Arb script](packets.py) uses 180-bit outward balls, 65,536 cells and monotone integrands. It inflates J at every node and differences the score using common denominators. Across all three grids, with probability at least $1-5.9\times10^{-32}$ per nonzero trial, the historical Δscore is in $[-9.45,-9.35]10^{-14}$ and the lower one in $[-9.45,-9.35]10^{-18}$. Both pass the band, flat, ≤12 and tie screens on that event. The zero trial ties identically with probability one. Peak probability is zero by monotonicity. These are signed, matched-grid bounds. They do not bound observational systematics or include coherent heating. The [early-onset audit](jps/README.md) retains the historical rate failure and the much larger early integrated shift. The late projection never restores that rate to viability.
