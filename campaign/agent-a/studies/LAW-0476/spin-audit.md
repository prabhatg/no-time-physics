# Independent comparison of spin channels

This review uses terrestrial static source gradients and the supported-laboratory frame of LAW-0456. The assumed P- and T-odd coupling is $H_i=k_i\hbar\boldsymbol{\sigma}\cdot\mathbf g/c$. A CP-odd background or mass phase gradient is an extra physical input. Universal ordinary gravitational redshift alone gives no such static splitting. LAW-0457's wall gives zero for support at the center of energy. Keep its conditional pinned benchmark separate. The signed difference is a half-difference of projections after magnetic and rotation subtraction, with signs fixed by calibrated injection. [Calculations](spin.py) and [results](spin.log).

## Published measurement

[Zhang et al., PRL 130, 201401 (2023), Eqs. 4–7](https://arxiv.org/pdf/2303.10352) report a magnitude 3.1 ± 65.4 nHz in the Schmidt neutron convention using Xe-129 and Xe-131. No Xe–H or Xe–He reversal data are inferred from this number. Take $F=g/(\pi c)=10.4123822$ nHz at $g=9.80665$ m/s². The instrument weights are $K_i=f_p^i k_p+f_n^i k_n$ and $\rho=-3.37337$. For the isovector benchmark $k_p=-k_n=0.6377$, compare $a=F(K_{129}-\rho K_{131})/(1+0.2\rho)$ to this summary.

The five [Kimball Table IV](https://arxiv.org/pdf/1407.2671#page=6) Schmidt and detailed shell transfers give magnitudes from 0.973 to 6.640 nHz. With a Gaussian latent signed observation folded about zero, the likelihood ratio is $\exp[-a^2/(2s^2)]\cosh(ya/s^2)$, yielding 0.99487 to 0.99989 against zero. The near-canceling final shell row would need about 132-fold smaller standard error for a nominal 1.96-SD displacement. This re-expression of the same experiment is a check only. The five projections are alternatives and cannot be multiplied as independent observations.

## Xenon cancellation

Define $d_H=F(K_{129}-r_H k_p)$ and $d_{He}=F(K_{129}-r_{He} K_{He})$, with the frozen design values $r_H=-11.777/42.577$, $r_{He}=11.777/32.434$, $K_{He}=0.87k_n-0.03k_p$. The difference

$$d_H-d_{He}=F(r_{He}K_{He}-r_H k_p)$$

is independent of the xenon matrix element if the nuclear response is identical in the gas and the liquid. Its predicted value is −0.33327 nHz for the isovector benchmark, +3.02800 nHz for equal +1/2 couplings, and −0.17420 nHz for the opposite pinned values ±1/3. The other two quark transfers from LAW-0456 give −0.15251 and −0.20525 nHz. This comparison is a diagnostic from the same data, with no additional independent likelihood. A difference of environmental xenon shifts, an unmeasured shielded ratio, or a terrestrial axial source coupled to species can counterfeit it. Use blind calibration and separate contrast covariance. This channel alone cannot determine both nuclear signs.

## Additional transfer for a laboratory feasibility check

[Zhang et al.](https://arxiv.org/pdf/2509.13486#page=4) report 0.58 nHz resolution at six hours for $\nu_{Ne}-(\gamma_{Ne}/\gamma_{He})\nu_{He}$ in a Ramsey comagnetometer. Their residual after Earth rotation subtraction is of order 100 nHz and limited by orientation uncertainty. The published [2026 paper](https://doi.org/10.1103/wqqq-s2bz) rounds the six-hour sensitivity to 0.6 nHz. A frequency resolution is not a bound on a gravitational signal.

For a separate forecast use the [Rosenzweig et al. Tables I and II](https://sites.physics.bgu.ac.il/katsye/wp-content/uploads/sites/36/2024/07/2312.05894.pdf) neutron/proton fractions (0.196, 0.013) for Ne-21 and (0.87, −0.027) for He-3 and a ratio 0.337/3.24. The neon transfer is a mirror-nucleus estimate. These are a fresh design convention, without changing the frozen helium value in the Xe comparisons. The vertical isovector target is −0.59561 nHz versus +0.63160 nHz for the common half-slope and 0 under ordinary gravity. Sign calibration and nuclear transfer are necessary.

Randomize complete up/down reversal blocks. Accumulate 240 live hours equally divided between orientations. If white scaling survives reversals and the device reaches total bounded bias ≤0.040 nHz, then the half-difference has forecast SD 0.09171 nHz. A two-sided 1% test against zero uses absolute cutoff 0.27623 nHz with projected power at least 0.99884 for the stated isovector point. The 100 nHz residual scale is 2,500 times the required bias. At the worst angular derivative, 0.040 nHz is only 3.85 microradians of axis error. Require an independent angular reference, quadrupolar and density scans, sham reversals, and stability checks spanning the entire campaign. Suspend inference if either the bias or noise gate fails. This design remains outside the primary family until qualified.
