# Can two gravitational probes distinguish the stress channels?

[Transfer calculation](detector.py) · [Mode checks](detector.log) · [Stochastic gravity](https://arxiv.org/abs/gr-qc/0307032) · [Clock compass](https://arxiv.org/abs/1805.10673)

This exploratory audit considers the induced, symmetrized two-point function in linearized Einstein gravity around flat space. Ignore graviton self-noise, vacuum polarization in the response, nonlinearities and backreaction of the apparatus. The test is for a calibrated apparatus resolving a **timelike** Fourier bin. A single local broadband variance cannot perform it.

## A retarded response and a projection

Set c=ℏ=1, signature (−+++), $p_μ=(-ω,0,0,k)$, $s=ω^2-k^2>0$, $u=k^2/s$ and $g=8π G$. A conserved stress fluctuation T has only spatial components $τ_{ij}$ in the pair rest frame. Write $t=\mathrm{tr}\,τ$. The de Donder retarded solution with zero incoming homogeneous field is

$$
h_{μν}=-2g\frac{T_{μν}-η_{μν}t/2}{(ω+i0)^2-k^2}.
$$

The measured quantity is $E_{ij}=R_{0i0j}$ with free relative acceleration $-E_{ij}x^j$. A pure linear gauge perturbation drops out of the Riemann tensor. Inserting the boosted stress gives

$$
K=\sum_i E_{ii}=R_{00}=g(T_{00}+t/2)=g(uτ_{zz}+t/2),
\qquad E_{zz}=g(-τ_{zz}+t/2).
$$

Even with $k=0$ and $T_{00}=0$, a fluctuating trace gravitates. Define two combinations after orienting the third axis along the measured wavevector,

$$
D=K+u E_{zz}=g(1+u)t/2,\qquad
H=(E_{xx}-E_{yy})/\sqrt2=-g(1+u)(τ_{xx}-τ_{yy})/\sqrt2.
$$

At fixed p let A and B denote the spectral power per orthonormal traceless rest component and per normalized trace $t/\sqrt3$, respectively. These use the same Fourier convention for both, including any common phase-space factor. Isotropy in the pair rest frame gives

$$
P_K=g^2[2u^2 A+(u+3/2)^2 B]/3,\quad
P_{DH}=0,\qquad
\frac{P_D}{P_H}=\frac{3B}{4A}\quad(A>0).
$$

Thus the scalar fraction can be inferred without the normalization of G. This requires equal Einstein response in both channels. Independent spin-dependent form factors would multiply the ratio by their squared relative gain. At the free three-site twisted threshold, for $0<s<4m_0^2$ with $m_0$ the lightest scalar mass, only the massless Dirac mode of that sector contributes. Its traceless stress gives D zero and H nonzero. A conformally improved massless scalar also gives zero D, so the null alone does not identify the particle. A trace anomaly, a material source or a different occupied state needs a separate calculation.

## Two instruments sharing the same curvature

Use a freely falling, nonrotating central worldline and three orthogonal arms of length a. In Fermi coordinates the held clock at the end of arm i has fractional rate relative to the center $a^2 E_{ii}/2$ to leading order. Comparison requires transferring the records. Assume known path delays and $|ω|a,|k|a\ll1$. With a trailing gate of duration d the gain for $e^{-iωt}$ is $Y=(a^2/2)e^{iωd/2}\sin(ωd/2)/(ωd/2)$. The phase is obtained by multiplying the averaged fractional shift by $2πν d$ for carrier frequency ν in cycles per unit time. Independent phase calibration, gate and synchronization are supplied.

A separate material ruler responds through its axial fractional deformation x. Assume an isolated driven mode $\ddot x+γ\dot x+Ω^2 x=-E_{ii}$ with known damping and a causal readout pole b. The stationary gain is $X=-1/[(Ω^2-ω^2-iγω)(1-iω/b)]$. A leading local proper displacement is assumed, with curvature corrections to the metrology negligible for short arms. In the low-frequency limit positive curvature compresses the arm while increasing the held clock's relative rate. Comparing the same axis on both channels gives X/Y only where there is a signal. Comparing D from clocks to H from rods gives $(P_D^{\rm clock}/P_H^{\rm rod})|X/Y|^2=3B/(4A)$ after calibrated noise removal.

The code takes unit pair mass, a=.001, d=.7, Ω=3, γ=.3, b=2, and u=0,3,15. It tests conservation, all six symmetric rest sources and four pure gauge directions. For B/A=.4 the naive K-to-H ratio varies from .30 to .728, whereas the corrected D-to-H power ratio remains .30. The code checks the leading local model only. Response zeros smaller than $10^{-24}$ in the ratio table are printed as zero. The first clock null at ω=8.976 leaves a nonzero rod response. Record this as missing clock information. A 1% error in $1+u$ leaks $2(0.01)^2/3$ of the H power into D for a purely traceless source. Near the light cone the reconstruction becomes ill-conditioned. Finite bins require mode-by-mode projection or a full convolution with the known resolution and angular acceptance. This array also requires an independently located network or a prepared spatial mode to measure k.

## A rival that defeats the calibration

For the same tidal channel and gain vector $v=(Y,X)$, correlated support motion or readout injection with covariance proportional to $vv^†$ can replace part of the signal. Signal plus common background powers 4+1 and 2+3 produce identical auto and cross spectra. Without independent monitoring of the support and drive this degeneracy survives ideal precision. Uncorrelated thermal, shot and electronics noise adds further calibration costs. A causal quantum instrument needs the ordered detector response and its own noise, including the pump. A symmetrized vacuum spectrum alone does not guarantee excitation of a ground-state detector.

The local E readings require a supplied metric response, conventional proper time, physical arm lengths, clocks, alignment, an energy reservoir for readout and a material transfer law. Neither absolute duration nor length emerges here. A fundamental metric reproducing the same records remains allowed.
