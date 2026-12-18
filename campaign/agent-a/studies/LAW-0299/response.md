# Does an earlier count change the next expansion response?

[Forecast](response-plan.md) · [standalone calculation](response.py) · [results](response.log)

**Conditional design, no new observations.** Randomized synthetic histories distinguish two dynamics nearly tied on [eight background summaries](../LAW-0298/cone.md). With independent 1% log errors and the specified counter, 3288 clock readings or 8327 transverse distances suffice for 90% power at one-sided five-sigma size against frozen volume. A 0.5% counter-dependent drift can counterfeit the clock effect. No instrument measuring microscopic spacetime counts has been demonstrated.

## Analytical prediction

Use $t=\ln(1+z)$, decreasing toward the present. In the flat model set $F=H/H_{100}$, $H_{100}=100$ km/s/Mpc, $m=.143$, $r=.0000418$, $b=.67$, $B=b^2-m-r$, $\alpha=.03$. Write $F^2=m e^{3t}+r e^{4t}+\lambda$. Hold λ at B for $t\ge1$, interpolate to $B+X$ at .5, then to $B+Y$ at zero. Denote the past four-volume in units $(c/H_{100})^4$ by

$$
V(T)=\frac{4\pi}3\int_T^\infty\frac{e^{-3u}}{F(u)}
\left(\int_T^u\frac{e^v}{F(v)}dv\right)^3du.
$$

Fix $V=V(1)$ and $W_X=V(.5)$ evaluated on the realized early history. At fixed b, increasing X increases F throughout the interior of the affected interval. Both positive radius and proper-time weights then decrease, so $W_X$ strictly decreases. Frozen volume uses $W_0$ in generating Y even when $X\ne0$. Its measured expansion still depends on both X and Y.

Use the parent Gaussian large-count limit. Draw a standardized new-shell innovation U, independent of the first response X. This corresponds to centering a count by its conditional expectation and dividing by its conditional standard deviation. With $W=W_X$ or $W_0$, accumulation from the earlier cone gives

$$
Y=\mu+\beta U,\qquad \mu=XV/W,\qquad \beta=\alpha\sqrt{W-V}/W.
$$

The derivative of $\beta^2$ with respect to W is $\alpha^2(2V-W)/W^3$. Therefore increasing X increases the slope while $W>2V$. The reversal at $W=2V$ limits extrapolation. Use an independently calibrated counter $C=(4U+\epsilon)/\sqrt{17}$ for independent standard Gaussian ε. Then $Y|C,X$ is Gaussian with mean $\mu+4\beta C/\sqrt{17}$ and standard deviation $\beta/\sqrt{17}$. The predicted slope is dimensionless. Counter standardization must use independent ensembles at fixed X, since normalizing by a volume reconstructed from the same expansion would leak the outcome into the purported predictor. If the underlying sensor cannot infer the innovation under both models, its raw count law must be modeled instead.

| Early X | Feedback W | Slope of Y on C | Frozen slope |
|---|---:|---:|---:|
| −.25 | .0687512 | .107901 | .114906 |
| +.25 | .0540139 | .120763 | .114906 |

Here $V=.00378345$ and $W_0=.0601176$. A third rival draws Y with the feedback marginal conditional on X but independently of C, giving slope zero. Holding the counter calibration fixed across X matters. A changing sensor gain or correlated noise can also produce a slope difference.

## Two independent measurement proposals

Draw $s=\pm1$ with equal probability independently for each conditional history and supply $X=s/4$. Admit $|C|\le3$ before observing the later response, retaining probability .9973002. Use the frozen conditional median $y_*=XV/W_0+4\beta_0 C/\sqrt{17}$. Test the binary event

$$
s\,\mathrm{sign}(C)\,\mathrm{sign}(Y-y_*)>0.
$$

The ideal frozen rate is exactly one half. Choose **one** primary measurement before data collection, each referring to an observer at $t=.25$.

* The local clock measures $T=H_{100}|d\tau/dt|=1/F(.25)$ using a separately calibrated infinitesimal redshift interval.
* A transverse ruler at $t=.5$ gives angular diameter distance $D=(H_{100}/c)D_A=e^{-.5}\int_{.25}^{.5} e^v/F(v)\,dv$.

Both decrease strictly in Y during valid expansion, with different kernels. Replace the sign of $Y-y_*$ by the sign of log threshold reading minus log measured reading. Impose additive standard deviation .01 in each log reading, independent Gaussian noise. The predictions use supplied redshift, FLRW kinematics, time unit and material ruler. At positive X and C = 1 the two feedback conditional medians shift from the frozen thresholds by −0.238% in T and −0.104% in D. Absolute units emerge from neither test.

If expansion fails before measurement, score it as below $y_*$ in Y without deleting the trial. On the accepted domain the threshold always reaches measurement. For $Y<0$ the derivative of $F^2$ in t is positive from .25 to .5 under the chosen X values. For $Y\ge0$ the minimum matter contribution plus the smallest interpolated λ is positive. Thus this failure is an unambiguous low-Y outcome. Retain trials irrespective of whether they could reach today. In practice missing records of failed histories would be a serious selection problem.

## Numerical likelihood and readout control

| Model | Ideal sign probability | Clock | Transverse |
|---|---:|---:|---:|
| Frozen volume | .500000 | .500030 | .499959 |
| Feedback | .570241 | .554781 | .534388 |
| Independent counter | .508973 | .510013 | .514126 |
| Frozen with clock artifact | .500000 | .596487 | .499959 |

The statistic uses the **frozen** conditional threshold. The independent-counter row need not give exactly one half. The artifact adds $-.005sC$ to the log clock response. It overwhelms the intended contrast. Use blinded mock counters before timestamping, injected counter swaps and independent transverse calibration. A separate nuisance model is necessary if both instruments share this error.

For K successes in n independent accepted trials, the table gives upper-tail binomial rejection designs. Each protects its chosen null at size below $2.866516\times10^{-7}$ with feedback power above .90. The second pair controls the larger success probability across frozen and independent laws. Neither pair protects against the injected artifact.

| Null | Channel | n | Reject at K ≥ | Size | Power |
|---|---|---:|---:|---:|---:|
| Frozen | Clock | 3288 | 1788 | 2.797 × 10⁻⁷ | .90054 |
| Frozen | Transverse | 8327 | 4392 | 2.781 × 10⁻⁷ | .90003 |
| Frozen or independent | Clock | 4914 | 2682 | 2.769 × 10⁻⁷ | .90018 |
| Frozen or independent | Transverse | 23993 | 12723 | 2.842 × 10⁻⁷ | .90011 |

These numbers use fixed responses and no fitted parameters. Success fraction variance is $p(1-p)/n$. Quadrature integrates conditional Gaussian probabilities over the truncated C range and the remaining standard normal from −9 to 9, omitting probability below $3\times10^{-19}$. Doubling the quadrature orders from 32 to 64 on each counter half and 128 to 256 on the residual reproduces the displayed rates. The independent nested cone integration uses $x=e^{-t/2}$. These are numerical checks, without interval certification. A fitted response amplitude or artifact gain would each add 2 to a $2p$ penalty and require new threshold calibration.

Repeated **conditional histories** at two specified X values are an imposed experimental resource. Finite-width bins, uncertain early response or overlapping astronomical cones require a selection and covariance model. The proposal is directly implementable as a simulator discriminator. There is no assumption of thousands of independent observable universes. A fundamental metric with the same joint count and geometry dynamics reproduces every outcome, as does any common cause yielding the same conditional laws. This test can reject specific independent or frozen response laws. It cannot identify which microscopic ontology realized them.
