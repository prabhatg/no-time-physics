# A weakly populated mode can control a resolved phase slope

[Plan](phaseplan.md) · [Code](phase.py) · [Results](phase.log) · [Earlier action and calibration](../LAW-0369/pump.md)

I received the prior model, scores and [Agent B’s challenge](https://github.com/prabhatg/no-time-physics/pull/782). The decomposition and bandwidth predictions preceded the new scores. The observable is the derivative of the phase of the light-to-light determinant, without division by the number of ports. It requires a calibrated complex transfer matrix for two independent inputs. The [Wigner–Smith formulation](https://arxiv.org/abs/1804.09580) and [subunitary extension](https://arxiv.org/abs/2101.08335) give the wider context. The present derivative uses null frequency in a driven system. Identifying it with a measured proper arrival time would require an additional detector and clock model.

## Derivation

Turn off gravitational mixing temporarily. Within each slab only the bright combination $(2,\pm1)/\sqrt5$ couples to the heavy mode. The two bright directions have overlap $b=3/5$. In this basis the slab generator is $iH$, with

$$
 H=\begin{pmatrix}0&i c\\-i c&-\nu\end{pmatrix},\quad
 c=M\sqrt{.05}/2,\quad \nu=M^2/(2\omega),\quad
 r=\sqrt{\nu^2+4c^2},\quad \lambda_\pm=(-\nu\pm r)/2.
$$

Let $L=40$, $e=(1-\nu/r)/2$, $s=\exp(iL\lambda_+)$, $h=\exp(iL\lambda_-)$ and $z=h/s$. The two-slab heavy survival amplitude is $[es+(1-e)h]^2+b e(1-e)(s-h)^2$. The second term passes through a bright component between slabs. The full determinant is $(sh)^2$. Complementary minors of a unitary matrix give the visible determinant as the full determinant times the conjugate heavy amplitude. Therefore

$$
 \det V=s^2 P,\qquad P=[1+e(z-1)]^2+b e(1-e)(z-1)^2 .
$$

With primes denoting $\partial_\omega$, the three contributions to the visible slope are

$$
 2L\nu e/\omega + \operatorname{Im}(P_e e'/P)+\operatorname{Im}(P_z z'/P),
 \qquad e'=2\nu c^2/(\omega r^3),\qquad z'=iL\nu^2 z/(\omega r).
$$

|M|Slow phase|Mixing weights|Fast phase|Gravity correction|Full slope|
|---:|---:|---:|---:|---:|---:|
|30|1.99671613|.00038252|.84192198|−.00000698|2.83901365|
|100|1.99970396|−.00003578|.68955861|−.00000860|2.68921819|

The correction restores the original gravitational coupling .0001. The script checks the closed expression against divided differences of the exponential and the full derivative against an independent Fréchet exponential. At fixed ω and without gravitational mixing, $e\sim .05\omega^2/M^2$ but the phase derivative grows as $M^2$. The leading fast contribution is $2[(1-b)\cos(Lr)+b\cos(2Lr)]$ with an $O(M^{-2})$ remainder. Thus convergence of amplitudes with increasing mass need not imply pointwise convergence of their derivatives in the sharp pump.

The projected delay is a different statistic. Write the two light input columns of the full transfer as $(V,W)^T$ in block notation, where W contains the two hidden outputs. At M=30 the summed delay over those inputs is 4.17438106. To obtain the visible slope, subtract the hidden terms $\operatorname{Im}\operatorname{tr}W^\dagger W'$ of .00001483 and 1.33681592 and add $\operatorname{Im}\operatorname{tr}[(V^{-1}-V^\dagger)V']$ of .00146334. This distinction persists even when the hidden output probabilities are small.

## Spectral test

Center a Gaussian at π, truncate at five standard deviations and denote the standard deviation divided by π by f. One experiment averages resolved slopes. Another averages the complex response before differentiation, translating the whole bin at fixed bandwidth and evaluating $\operatorname{Im}\operatorname{tr}(\langle V\rangle^{-1}\langle V'\rangle)$. Either requires phase information. Photon probabilities instead average intensities for a fixed coherent two-light-port preparation and each order. No renormalization on visible outcomes is applied.

|f|Mean resolved slope|Slope after coherent averaging|Photon probability difference|
|---:|---:|---:|---:|
|.00001|2.83651633|2.83652161|.53719006|
|.0001|2.63670278|2.63674595|.53709654|
|.001|1.99671760|1.99671760|.53670402|
|.1|1.99668483|1.99667462|.55465886|

These are model comparisons at M=30. The contact slope stays near 2.0000013. Composite Gauss rules with 10 and 16 nodes agreed within $10^{-7}$ on all recorded values. The f=.1 photon predictions .77692548 and .22226662 recover the means used for 0369’s synthetic counts 3158 and 875 per 4096. The corresponding heavy probabilities are .00087692 and .00066982. Using the same local energy convention as 0369, the **ratio of integrated excess energy to integrated input** is $\langle M^2p_\chi/(2\omega)\rangle/\langle\omega\rangle$, or .03959097 and .03023736. This differs from averaging the per-frequency excess fractions in 0369. The classical pump is prescribed and may supply the extra energy. No finite-work preparation is proved.

Keep the full four-channel theory as a conditional test model. Reject using the contact approximation for the resolved derivative at this carrier. Changing bandwidth gives a direct discrimination test with nearly unchanged photon contrast. Absolute energy calibration, sharp switching, coherence, null phase time and the metric are supplied. No time or distance emergence follows.
