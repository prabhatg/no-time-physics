# Which signals transfer to an experiment?

## Counting the wrong events

[Forecast](calibration-plan.md) · [Synthetic experiment](calibration.py) · [Results](calibration.log)

Use the [parent thresholds](../LAW-0299/response.md) with b=.67, α=.03, imposed $X=\pm.25$, standardized innovation U and independent noise ε. For $C=(4U+\epsilon)/\sqrt{17}$ keep $|C|\le3$. Reconstruct the local proper-time conversion $1/F(.25)$ and transverse angular distance $e^{-.5}\int_{.25}^{.5} e^v/F(v)\,dv$ separately in the parent's calibrated units. One success occurs when the log threshold minus the measured log reading has the sign of XC. Thresholds use the conditional median of the frozen-volume model. Allow log error with standard deviation .01 plus gain drift $\gamma\,{\rm sign}(X)C$. By the Gaussian density maximum, each success probability moves by at most $|\gamma|E[|C|\mid{\rm kept}]/(.01\sqrt{2\pi})$. Charge this uncertainty to both the larger of the frozen and independent nulls and the feedback signal. The combined allowance uses less than 10% of the contrast.

| Observable | Sufficient gain bound per counter unit | Retained n | Reject at successes | Worst size | Power |
|---|---|---|---|---|---|
| Clock | 60 ppm | 5859 | 3191 | 2.83 × 10⁻⁷ | .90039 |
| Distance | 30 ppm | 29178 | 15456 | 2.87 × 10⁻⁷ | .90006 |

Numerical, one preselected endpoint, conditional on valid calibration and independent trials. Separate Gaussian standards at the same scatter need sums of squared counters at least 694445 and 2777778 for five-sigma slope half-widths of the quoted size. A joint guarantee must budget calibration failure too. [Optical clock ratios](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18) can resolve much smaller local fractional effects. That comparison supplies neither the cosmological counter nor control over correlated astrophysical errors. The DESI ratio used here has .075/7.942 fractional error and is a different observable. None of the inputs provides independent histories with both tags and standards.

**Failed transfer, exploratory.** At fixed α, unit-weight thinning has $f=(.03/A)^2$ with $A=8\pi/3$. By Poisson splitting the correlation between standardized total and active counts is $\sqrt f$. If C measures total events, the feedback correlation with C becomes .00347407. Replaying the same thresholds at two resolutions gives clock and distance success probabilities .510043 and .514151 versus independent .510013 and .514126. Both contrasts are smaller than the systematic allowances. Weighting all events by $\sqrt f$ instead preserves the original correlation and fits the same expansion summaries. Thus identifying what the sensor counts matters more here than increasing sample size.

## The X resonance

[Prediction](window-plan.md) · [Thermal integral](window.py) · [Results](window.log)

Use [the same gauged X](../LAW-0299/x.md), $X=5(B-L)-4Y$, charge-four condensate $v/\sqrt2$, three light Dirac partners, negligible kinetic mixing and no extra light states. The surviving generator includes the weak center. $M=4gv$, $\Gamma/M=d=244g^2/(24\pi)$. Use a massless classical bath in radiation domination with fixed $g_*=112$. The ordinary fermion charge-square sum is 165, plus four from the Higgs doublet. Including all three partner channels gives 244 for the width. In GeV take $P=1.2209\times10^{19}$ and
$$T_c^3=\frac{256\pi^3\,1.66\sqrt{112}\,v^4}{2\cdot25\cdot169P}.$$
For $x=M/T$, integrate the massless two-body kernel with $z=\sqrt{s}/T$ and running absorptive width,
$$R=\frac{\Gamma_{\rm chem}}{H}=(T/T_c)^3\frac1{384}
\int_0^\infty \frac{z^6 K_1(z)\,dz}{(1-z^2/x^2)^2+d^2 z^4/x^4}.$$
The $z^6$ power follows from the invariant flux and cross section proportional to s. The integral without the denominator is 384. For an initially empty population with kinetic shape imposed, $dy/d\log x=R(1-y^2)$, hence $y=\tanh D$, $D=\int R\,d\log x$. At D=3 the number fraction is .99505. This approximate closure cannot guarantee a thermal momentum distribution.

**Interval check.** For $10^{11}\le v\le10^{14}$ and $.03\le g\le.1$ starting at M/2, restrict $2\le x\le12$ and $x\le z\le x\sqrt{1+d}$. The denominator is at most $d^2[1+(1+d)^2]$, the interval width is $xd/(1+\sqrt{1+d})$ and $K_1(z)\ge K_{1/2}(z)=\sqrt{\pi/(2z)}e^{-z}$ by the integral representation. Bound the remaining factor proportional to $g/v$ by its minimum. The Arb lower sum of width .1 gives $D>7.48$. The numerical integral resolves both sides of the pole to z=85, comparing 28 and 44 nodes per panel, and appends a contact tail at x=10⁵. These are vacuum cross sections. Thermal masses, reheating dynamics, quantum statistics and entropy release remain systematics.

| v, GeV | g | Minimum start T for D=3, GeV | Decoupling T, GeV | Critical string Gμ |
|---|---|---|---|---|
| 10¹¹ | .1 | 1.05 × 10⁹ | 5.11 × 10⁸ | 2.11 × 10⁻¹⁶ |
| 10¹³ | .1 | 3.16 × 10¹¹ | 2.06 × 10¹¹ | 2.11 × 10⁻¹² |
| 10¹⁴ | .1 | 4.35 × 10¹² | 2.86 × 10¹² | 2.11 × 10⁻¹⁰ |
| 10¹⁴ | .03 | 1.62 × 10¹² | 1.02 × 10¹² | 2.11 × 10⁻¹⁰ |

At the high .1 point the full charged contact estimate is $5.13\times10^{12}$ GeV. The simpler unit-coefficient rate in B uses a different normalization. The resonance moves the last crossing to M/13.98. At $g=.001$, $v=10^{14}$, even M/2 gives only D=2.13. A colder start also spoils some forecasts.

**Observational interpretation.** For early thermal spectra and Standard Model entropy dilution CMB-S4 would test $\Delta N_{\rm eff}=3(10.75/106.75)^{4/3}=.14055$. The early ruler and radiation in the count likelihood must be refitted before combining these hypotheses. The lightest pole in the rectangle is $1.2\times10^{10}$ GeV, beyond direct LHC dilepton production. Exact residual order four forbids ordinary neutrinoless double beta decay in LEGEND-1000 and nEXO. None of X, the unstable scalar, the light partners or counting supplies a required cold relic.

Critical strings give $G\mu=\pi(v/P)^2$. A favorable [network template](https://doi.org/10.1007/s10714-022-03027-x) puts $10^{-16}$–$10^{-15}$ near LISA sensitivity and $10^{-10}$ in pulsar-timing territory. NANOGrav, EPTA and IPTA could constrain the high end conditional on string formation and loop radiation. The minimum temperature for the particle calculation can lie far below the breaking scale. A hot broken phase alone does not ensure a post-inflationary network. Without its history and loop distribution no strain amplitude, guaranteed detection or stable dark matter abundance follows.
