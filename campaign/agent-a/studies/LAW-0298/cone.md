# Expansion driven by nested past-cone counts

[Forecast](cone-plan.md) · [standalone replay](cone.py) · [results](cone.log)

**Numerical result.** The retarded model improves the best local fit from χ² 8.559 to 5.515. After integrating the prior it loses to constant Λ by about 11.4 to 1. Switching off the influence of the first response on the second cone volume barely changes the evidence. All three forecast inequalities held. This probes one specific dynamics that associates vacuum fluctuations with counted four-volume. An imposed constant offset still supplies part of its acceleration.

## Dynamics and assumptions

Use flat FLRW with $t=\ln(1+z)$ decreasing toward the present, $F=H/(100\,\mathrm{km\,s^{-1}Mpc^{-1}})$, $M(t)=.143 e^{3t}+.0000418 e^{4t}$ and $F^2=M+\lambda$. The effective dark energy density λ is expressed as a contribution to squared dimensionless H. Draw $b\sim U(.55,.85)$, set $B=b^2-M(0)$ and impose $\lambda=B$ for $t\ge1$. Thus b is the present rate **if the response were switched off**. The actual present rate follows from the history. This choice of prior is a substantive change from conditioning on a present rate.

For an observer on one comoving worldline use the dimensionless spacetime volume inside the past light cone up to its apex T, in units of $(c/H_{100})^4$ with time in length units,

$$
V(T)=\frac{4\pi}{3}\int_T^\infty\frac{e^{-3u}}{F(u)}
\left(\int_T^u\frac{e^v}{F(v)}dv\right)^3du.
$$

The inner integral is the comoving radius. The factor outside its cube converts comoving volume to physical volume and supplies the proper-time measure. The redshift dependence, scale factor and slicing are inputs. Use a Gaussian large-count limit of centered increments $(\Delta N-\nu\Delta V)/\sqrt\nu$ at event density ν. The model assumes independent normal innovations per newly exposed shell, conditional on already realized geometry. The typical density fluctuation scales as inverse square root of four-volume, in the spirit of [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274). The following delayed feedback law is an imposed variant.

1. Compute $V=V(1)$ and draw $S_1=\sqrt V\,u_1$. Over the interval from t = 1 to .5 linearly change λ from B to $B+X$, where $X=\alpha S_1/V$.
2. Recompute $W=V(.5)$ on this realized history. Draw $S_2=S_1+\sqrt{W-V}\,u_2$. Over the interval from .5 to 0 change λ linearly to $B+Y$, where $Y=\alpha S_2/W$. The $u_i$ are independent standard normals. Thus $h=\sqrt{b^2+Y}$.
3. Assign zero likelihood to any history where $F^2\le0$. Keep those draws in the denominator. Monotonicity or the unique stationary minimum on each strictly convex segment suffices to check positivity.

The baseline response amplitude is .03. The fixed-volume rival uses B alone in calculating W while retaining the same stochastic response in the observed expansion. At $b=.67$, V = .00378345. Raising X from 0 to .08 reduces W from .06011760 to .05795428, a 3.6% change. Thus feedback is active. Conditional on b and X, the predicted mean Y is $XV/W$ and its variance is $\alpha^2(W-V)/W^2$. Measuring both a count residual and the later expansion would test this conditional law more directly than background distances do.

The coarse update times, offset, amplitude, initial cosmology and spatial homogeneity of the observer's response are supplied. No inhomogeneous evolution or causal transmission of a common response between observers has been derived. For separately conserved matter and radiation assign effective pressure $p=-\rho+\partial_t\rho/3$ to the fluctuating density. A changing pure vacuum stress by itself would violate covariant conservation. Absolute times, distance units and the density scale remain external.

## Conditional comparison

Reuse the [LAW-0297 inputs and limitations](../LAW-0297/cosmo.md). Six correlated inverse rates $h/F(z)$ come from [Riess et al., Table 6](https://arxiv.org/pdf/1710.00844#page=8), one $D_V/r_d$ at z = .295 from [DESI DR2 II, Table IV](https://doi.org/10.1103/tr6y-kpc6), and the acoustic angle from [Planck 2018 VI](https://arxiv.org/pdf/1807.06209). Retain the calibrated early physical densities, $r_d$, $r_*$ and last scattering redshift. Use independent Gaussian blocks. The joint 95% prediction ellipsoid is χ² ≤ 15.5073 for the eight entries at a prior draw. The smooth supernova compression and acoustic calibration may bias sharp changes. These summaries cannot decide a full survey or CMB perturbation comparison.

| Model | Joint prior pass fraction | Integrated likelihood / constant Λ |
|---|---:|---:|
| Constant Λ | .0174642 | 1 |
| [Earlier three-knot response](../LAW-0297/cosmo.md) | .00002393 ± .00000017 | .0006104 ± .0000024 |
| Past cone, α = .03 | .001198 ± .000051 | .08755 ± .00072 |
| Frozen volume, α = .03 | .001191 ± .000050 | .08743 ± .00072 |
| Past cone, α = .01 | .00474 ± .00021 | .3085 ± .0044 |
| Past cone, α = .09 | .000168 ± .000006 | .01237 ± .00010 |

The local optimum for the cone histories has $(b,X,Y)=(.626514,.070732,.080425)$ with χ² contributions 5.5134, .0021 and .00001. This optimizes three coordinates. The two additional innovations would cost 4 under a separate $2p$ comparison. The evidence instead averages $\exp(-\chi^2/2)$ over all normalized priors with no second penalty. The amplitude and update times were fixed in advance. Equal model odds give about 1638 to 1 against the earlier phenomenological model of count-driven evolution, conditional on its assumptions. That earlier calculation supplied a metric and a stochastic history law. It did not evolve the light-cone count. Neither loss excludes emergence generally.

## Numerical challenges

* Sample 12 independent batches of 4096 draws from a five-degree Student proposal centered at the local optimum with scale matrix $1.3^2(J^T J)^{-1}$ from the residual Jacobian. In $(b,X,Y)$ coordinates the Gaussian prior density includes the triangular Jacobian $W\sqrt{V/(W-V)}/\alpha^2$. W depends on X but not on Y. Use full prior-to-proposal weights. Nominal likelihood-weight effective size is 6724. Errors are standard errors across batches and exclude missed modes, prior choice and calibration systematics.
* Using paired draws, the feedback-minus-frozen difference in Bayes factors is .0001225 ± .000015. Their evidence ratio is only 1.0014. The small integration error does not imply observational discrimination. Direct forward draws gave 63919 positive histories and 74 joint passes among 65536 starts. Direct mean likelihood $(8.98\pm1.9)\times10^{-6}$ agrees with the weighted $(10.07\pm.08)\times10^{-6}$.
* Change variable to $x=e^{-t/2}$ for the cone. Integrate $2x/\sqrt{\omega_r+\omega_m x^2+\lambda x^8}$ for conformal radius and include $x^8$ for the volume measure. Integrate Legendre interpolants for inner radii. Independent adaptive nested quadrature agrees within $10^{-10}$ in the three volume examples. Doubling the base quadrature order from 16 to 32 changes the main ratio by less than .000001. The constant branch uses scalar quadrature over b.

A fundamental metric with independent expansion can fail this **specific** conditional response test. A fundamental metric with the same feedback and the same joint record law remains allowed. Given equal laws, every statistic has equal distribution by taking preimages of its outcome sets. This remains true for dynamics as well as kinematics.
