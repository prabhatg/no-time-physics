# Vacuum, gravity normalization and nuclear comparison

[Design](growth-plan.md) · [Volume quadrature](vacuum.py) · [Intervals](vacuum.log)

## Does birth noise set today's vacuum?

This is a **conditional background calculation**. None of the grown samples passed the geometry gate. Use the alternative of a Poisson-sampled continuum, here a prescribed flat matter plus Λ past cone for the low-redshift comparison. It is not a growth prediction. The observer follows the same comoving worldline at each epoch. Use $c=1$, $E=H/H_0$, $E^2=.315a^{-3}+.685$ as a benchmark, neglect radiation, and take a=1 today. For $u=\sqrt a$ put $f(u)=2/\sqrt{.315+.685u^6}$ and $u_z=(1+z)^{-1/2}$. Then
$$
 V(z)H_0^4=\frac{4\pi}{3}\int_0^{u_z} u^8 f(u)
 \left[\int_u^{u_z} f(v)\,dv\right]^3du .
$$
This is the proper four-volume of the past light cone. The inner integral is a conformal distance. Monotone rectangular bounds use the opposite endpoints for increasing $u^8$ and decreasing f and remaining distance. The [Arb log](vacuum.log) retains both resolutions, 4096 and 32768 cells.

At unit four-density in chosen Planck units $N(V)\sim{\rm Poisson}(V)$. Hypothesize $\Lambda=(N-V)/V$, or an independent zero-mean unit-variance action kick per event with the same covariance. The conversion to gravitational Λ is an assumption. For physical density ρ and coefficient g per centered count the rms is $|g|\sqrt{\rho/V}$. The benchmark sets $|g|\sqrt\rho=1$. With spacing $\ell_{\rm P}/3$ and the *same* Planck-area g, the amplitude would be nine times larger. One can keep amplitude one by taking $g=\ell^2$. A random count alone selects neither rule.

For nested earlier and later cones with volumes $V_i<V_j$, the covariance of their Λ values is $1/V_j$. For a compensated Poisson process conditional on today's count, the earlier count is binomial with fraction $V_i/V_0$. The conditional mean Λ is today's value and the variance is $(1+\Lambda_0)(1/V_i-1/V_0)$ in unit-density units. We drop the tiny fractional count shift and use the large-count Gaussian limit, exact for a Brownian numerator. Conditioning on the observed positive sign and amplitude spends that datum. No positive mean or cancellation of an arbitrary bare constant follows.

|Epoch|Reference volume in units $H_0^{-4}$|Conditional SD of $E^2$|
|---|---:|---:|
|Today|.12301–.12315|0 by conditioning|
|z=.5|.01995–.01998|2.1587–2.1600|
|z=1|.00440–.00442|4.9283–4.9305|

The **unconditional** rms today is 1.38673–1.38738 times $3(.685)H_0^2$, within the factor-two gate. This only tests scale. The centered model effectively assumes the subtraction of an extensive vacuum term. It has no mechanism to remove the 119–124-order offset in [LAW-0346](../LAW-0346/species.md). With conserved matter and a pure vacuum tensor, the Bianchi identity requires constant Λ. A time-dependent realization needs exchange, additional stress, or modified equations. Negative total $E^2$ has appreciable probability in the fixed-background Gaussian diagnostic. Dropping such histories changes the law.

### Two-redshift stress test

[DESI DR2 results II, BAO measurements table](https://air.unimi.it/bitstream/2434/1190136/2/2503.14738v3_redu.pdf#page=14) ([arXiv](https://arxiv.org/abs/2503.14738)) gives $D_H/r_d=21.863\pm.425$ at .510 and $17.641\pm.193$ at .934. Assume the same sound horizon and neglect cross-bin covariance only for this precision comparison. The squared ratio R is 1.53594 ± .06852 by first-order propagation. The fixed reference gives 1.67483. For $E_2^2-R E_1^2$ the reference mean is .24578 and the observational error scale is .12125, using reference $E_1^2$. The nested increments give variance $b-a+(1-R)^2a$ where a,b are conditional variances of $E_1^2,E_2^2$. The predicted intrinsic SD is **4.076–4.079**. Reducing it to the error scale would require amplitude about .030 or smaller, spoiling the nominal rms scale. This compares scatter to precision. It is not a 34-sigma exclusion of a stochastic realization. It ignores expansion feedback, bin windows, selection and likelihood covariance.

A supernova distance is an integral over an admissible positive expansion history. There is no conserved stochastic expansion law here to fit. [A published test](https://arxiv.org/abs/2307.13743) finds some successful supernova seeds for its Model 1 and substantial CMB difficulties. It uses its own process and initialization. We transfer no posterior or significance. The next test needs a conserved stochastic source and joint distance and radial likelihood including failed histories. A homogeneous vacuum fluctuation has no derived pressureless clustering component, halo spectrum or dark abundance.

## Species and strong interaction

Carry the [heat-kernel normalization](../LAW-0346/species.md). The minimal Standard Model comparison gives $C=1$ versus $4\pi/3$. Four extra minimally coupled real scalars give 5, three give 4. No integer contribution closes that exact target. One new scalar would have to satisfy $1-6\xi=4\pi/3-1$, hence $\xi=(2-4\pi/3)/6\approx-.36480$. This is a tuned coefficient under the sharp convention, without a mass or stability prediction. Z3 uses the specified decimal target only. With a variable common regulator the normalization must be reconsidered. No microscopic value of G or ℏ is obtained.

For SU(3), $C_2(b,c)=(b^2+bc+c^2+3b+3c)/3$. The sextet (2,0) and triplet (1,0) give 10/3 and 4/3. Their ratio is 5/2. The [previous 2D two-species flux law](../LAW-0346/casimir.md) predicts 2, a 20% deficit. [Bali, hep-lat/0006022](https://arxiv.org/abs/hep-lat/0006022) reports that continuum-extrapolated static potentials in four-dimensional pure SU(3) respect Casimir scaling within 5% up to about 1 fm. Therefore promoting 2 directly to that intermediate-distance **potential ratio** fails the stated comparison. A fitted string slope, an energy after static self-energy subtraction and an asymptotic tension are distinct. The measurement does not exclude a two-dimensional model in its own domain. Screening invalidates permanent Casimir scaling at long distances. There is no derivation of dynamical-quark QCD or nuclei.
