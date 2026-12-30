# Independent audit · Neutral mesons and the first contact

I used the [decision record](gate.md), the archived LAW-0491 weak-sector audit and the cited papers. I had no lead evaluator or scores. [weakcheck.py](weakcheck.py) uses the standard library and compares a complex three-state propagation to the closed expressions. The entrance alternatives and oscillation bound below are exploratory.

## Conditional prediction

Use equal widths, negligible CP violation, flavor-specific tags, no phase-dependent survival and the antisymmetric neutral pair from the $\Upsilon(4S)$. In units of the decay weight let the contact weight be $r=4x/\pi$ and $p=r/(1+r)$. The number of contacts before decay is geometric with zero allowed. Let E mean an empty cell, F a cell that already emitted, and P a cell holding its mark. An opening contact sends E to F with amplitude multiplier i or to P with multiplier 1, with equal probability. The closing contact returns F directly to E and sends P to E with multiplier i. This is a random phase update on the mass basis. It assumes the splitting, flavor rotation, decay weights and initial pair. It does not supply a microscopic interaction that makes the phase changes or carries the labels away.

Conditioning on the first contact or decay, the expected phase at decay starting from each state is

$$
G_F=1-p+pG_E,\quad G_P=1-p+ipG_E,\quad
G_E=1-p+\tfrac p2(iG_F+G_P)
=\frac{(1-p)[1+p(1+i)/2]}{1-ip^2}.
$$

Independent histories on the two sides give the same-flavor fraction among accepted tags $\chi=(1-|G_E|^2)/2$ for the frozen launch. Independent exponential contacts and decay clocks give exactly this same embedded sequence. Its integrated law has no absolute duration information.

[Belle II, p. 6 and Eqs. 9–10](https://arxiv.org/pdf/2302.12791) gives $\tau=1.499\pm.013\pm.008$ ps and $\omega=.516\pm.008\pm.005$ rad/ps with statistical correlation −.29. This gives $x=\omega\tau=.773484\pm.014675$ for uncorrelated systematics. [CLEO, Tables I–III](https://arxiv.org/pdf/hep-ex/0005013) gives $\chi=.198\pm.013\pm.014$ after tag and background corrections. Use Gaussian summary errors, independent experiments and first-order propagation. In each row the spread of the observed fraction minus the model prediction is $\sqrt{\sigma_\chi^2+[\chi'(x)\sigma_x]^2}$. Power uses a two-sided .0125 test with true mean given by smooth mixing at fixed central x.

| Start and mapping | χ | CLEO residual in combined errors | Power against smooth |
|---|---:|---:|---:|
| Smooth $x^2/[2(1+x^2)]$ | .18716 | +.55 | .0125 |
| E, frozen | .30623 | −5.59 | .99987 |
| F, frozen weight | .18442 | +.70 | .0134 |
| P, frozen weight | .39133 | −10.03 | ≈1 |
| Stationary independent $(E,F,P)=(.5,.25,.25)$ | .30943 | −5.75 | .99993 |
| E, slow spectral frequency | .32393 | −6.50 | ≈1 |
| F, slow spectral frequency | .20595 | −.41 | .0627 |

At the frozen weight the two-sided p is $2.32\times10^{-8}$ under these assumptions. The linearized profile log likelihood advantage of smooth over fresh is 15.45. Sweeping the systematic correlation over $[-1,1]$ moves the fresh residual from −5.61 to −5.56. Acceptance, mistags, background and fit-model effects beyond those included in the summaries are open.

**A boundary rival survives.** Launch just before a compulsory silent closing contact (F), with no past phase credited to the meson. This requires a special initial internal state. It preserves the long-run mean and gap correlations. A mixture with independent F probability .91055 and E otherwise matches the CLEO center. For a fresh start, changing the weight alone needs a multiplier .51762. Neither change was part of the frozen test.

**Historical cross-checks.** [PDG listing, p. 187, notes 2 and 4](https://pdg.lbl.gov/2023/listings/rpp2023-list-B-zero.pdf#page=187) gives the measured ratios $\chi/(1-\chi)$ from ARGUS. The 1992 lepton analysis gives $.206\pm.070$ and the 1994 lepton–pion tags $.194\pm.062\pm.054$. Against the fresh ratio .44140 the conditional residuals are −3.35 and −3.00 respectively. The older analysis used assumptions about production and charged lifetimes. The two ARGUS samples can overlap. [Belle II 2021](https://arxiv.org/abs/2106.00482) measured $.187\pm.010\pm.019$ for the integrated fraction, with potential overlap with the frequency input. No pooling or independence claim. The [2026 HFLAV global fit](https://hflav-eos.web.cern.ch/hflav-eos/osc/PDG_2026/) also folds conventional time-dependent physics into its combined value.

## A calibration-independent shape test in the timed embedding

Write s for mean contacts in a true exposure, assume independent Poisson contacts on the two sides and let $u=e^{i\pi/4}$, $c=1/\sqrt2$, $a=(1+c)/2$, $b=(1-c)/2$. At exactly $2j$ and $2j+1$ contacts, E has gains $i^j$ and $i^j(1+i)/2$ respectively. Poisson averaging and one-contact conditioning give

$$
L=a e^{(u-1)s},\quad M=b e^{(-u-1)s},\quad D=(L-M-ce^{-s})/u,
\quad f_E=L+M,\quad f_F=e^{-s}+D,\quad f_P=e^{-s}+iD .
$$

Thus the long-time angular frequency in lifetime units is $r/\sqrt2$, the initial E phase slope is $r/2$ and the mean unwrapped stationary angle is $r\pi/4$. Only the last is calibrated by the gate. Matching the first to x instead sets $r=\sqrt2 x$. No single cosine fits all three conventions. Belle II estimated x with an ordinary oscillation template, so none of these transfers replaces fitting the data under the candidate.

**For any two nonnegative exposures and any mixture of entrance states the opposite-minus-same flavor asymmetry is at least −.535**, provided post-launch contacts are independent conditional on those entrances and exposures, with identical quarter-turn orientation before conjugating the second side.

* Above $s=2.2$ each gain has modulus at most $a e^{-(1-c)s}+b e^{-(1+c)s}+c e^{-s}\le.529887$. For F and P the remaining coefficient of $e^{-s}$ has modulus c.
* Below 2.2, zero contacts contribute one, one contact has nonnegative real part, and subsequent terms have real part at least −1. Hence $\operatorname{Re} f\ge(2+s)e^{-s}-1\ge-.534627$. The imaginary part is nonnegative. For E and F, the two-contact imaginary contribution before the common exponential factor is at least $s^2/4$, with no negative terms through four contacts. For P the one-contact contribution is s, with no negative terms through three. The exponential tails starting at orders 5 and 4 are .65429 or less and 1.63035 or less at 2.2. These lie below $2.2^2/4$ and 2.2, and their ratios to the respective powers increase with s.
* If either side is late, use its modulus and unity for the other. If both are early the imaginary parts multiply positively and the real parts multiply to at least −.534627. This bounds $\operatorname{Re}(f_i(s_1)\overline{f_j(s_2)})$ and every positive average, including correlated initial mixtures.

[Belle, Table I](https://arxiv.org/pdf/quant-ph/0702267) reports −.961 ± .077 and −.974 ± .080 at 5–6 and 6–7 ps. One-sided upper endpoints allowing .0125 across 11 bins are −.726 and −.730 under Gaussian errors. Both challenge even the F escape **if** the corrected bins estimate the physical asymmetry without additional bias. Belle regularized its unfolding and studied bias on other models. This inverse operation need not preserve the bound. A detector-level test should predict both flavor yields before reconstruction, then include background, timing resolution, tag errors and unequal selection. No detector-level exclusion follows here. A shared source of contacts, an intervention selected by internal phase, or a non-Poisson exposure map also lies outside this bound.
