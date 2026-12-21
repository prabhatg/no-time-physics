# Independent audit of mass thresholds in LAW-0374

**What survives.** Varying all fermion masses at fixed high-scale gauge couplings changes light-quark masses relative to confinement. The leading estimate of the confinement response alone can look surprisingly stable even when that relative slope shifts appreciably. Holding the Thomson charge fixed imposes another boundary condition. These statements concern an imposed matter theory in Einstein units, with no spacetime reconstruction in the calculation.

## What is held fixed

Let $D=\partial/\partial\sigma$, with $\sigma=d\phi/M$ and fixed reduced Planck scale $M$. Multiply fermion mass parameters at a **fixed** high subtraction point by $e^\sigma$. For the strong calculation these are six-flavour running masses in a mass-independent QCD scheme with fixed $\alpha_s$ there. Electroweak effects are switched off in that calculation. Write $L_n=D\ln\Lambda_n$ and $s_n=D\ln\widehat m_n$ for the common slope of active renormalization-group invariant (RGI) quark masses. Thus $(L_6,s_6)=(0,1)$. Quark pole masses are unnecessary and have long-distance ambiguities.

Continuous one-loop matching of $\alpha_s^{-1}=b_n\ln(\mu/\Lambda_n)/(2\pi)$ with $b_n=11-2n/3$ at $T_t,T_b,T_c$ gives

$$
\Lambda_3^9=\Lambda_6^7 (T_t T_b T_c)^{2/3},
\qquad L_3=\frac79 L_6+\frac{2}{27}\sum_Q D\ln T_Q.
$$

The value $2/9$ requires setting all three crossing slopes to unity. That is a leading approximation. For dynamical crossings $T_Q=\bar m_{Q,h}(T_Q)$ from $h$ to $l=h-1$ active flavours, define $a=\alpha_{s,h}(T_Q)$, $\beta_n=-\partial a_n/\partial\ln\mu$, $\gamma_n=-\partial\ln\bar m_n/\partial\ln\mu$. Match $a_l=F(a)$ and $\bar m_l=Z(a)\bar m_h$ for surviving quarks. Evaluate each beta and gamma function on its own side. The moving crossing has $Da=\beta_h(L_h-\tau)$, so

$$
\tau=D\ln T_Q=\frac{s_h+\gamma_h L_h}{1+\gamma_h},\qquad
L_l=\tau-F'(a)\frac{\beta_h}{\beta_l}(\tau-L_h),
$$

$$
s_l=\tau+\gamma_l(\tau-L_l)+(\ln Z)'(a)\beta_h(L_h-\tau).
$$

Here all surviving flavours share the heavy flavour's incoming slope. For continuous matching the difference $s_h-L_h$ gets multiplied by $(1+\gamma_l)\beta_h/[(1+\gamma_h)\beta_l]$, positive in the perturbative regime. This also explains why one-loop mass running alone can move $L_3$ without moving $s_3-L_3$ when the one-loop gamma is flavour independent.

A universal matter compensator carrying **all** matter scales, including the strong transmutation scale, has $(L_6,s_6)=(1,1)$. Each matching preserves that pair. At fixed subtraction energy it requires $D\alpha_s=\beta_6$ and $D\ln\bar m=1+\gamma_6$. Equivalently, keep dimensionless data fixed at a co-moving subtraction point and shift masses there with the point. Relative matter scales then do not change. Masses relative to a separately fixed Planck mass can still change.

## Reproduction and failed forecast

Run `python -B running.py` (SciPy 1.17.0). The log reports synthetic inputs from the frozen plan. Order 0 uses one-loop beta with mass running disabled. Orders 1 and 2 evolve both functions through the indicated loop order, with

$$
\beta_n=b_n a^2/(2\pi)+(102-38n/3)a^3/(8\pi^2),\qquad
\gamma_n=2a/\pi+(404/3-40n/9)(a/(4\pi))^2 .
$$

The optional finite terms at the running crossing are $F=a[1+(11/72)(a/\pi)^2]$, $Z=1+(89/432)(a/\pi)^2$ in modified minimal subtraction. The last row is a sensitivity test. Higher running orders would be needed for consistent precision at that order. Each row independently calibrates the unshifted UV masses to the same three crossing locations.

| $\alpha_s(1\,\mathrm{TeV})=0.089$ | $L_3$ | $s_3$ | $D\ln(\widehat m_3/\Lambda_3)$ |
|---|---:|---:|---:|
| Prescribed unit slopes | 0.222222 | 1 | 0.777778 |
| One loop | 0.197542 | 0.975320 | 0.777778 |
| Two loops, continuous | 0.222057 | 0.962654 | 0.740597 |
| Two loops, finite terms | 0.220410 | 0.960983 | 0.740572 |

The forecast of a separation greater than 0.001 from $2/9$ **failed** for continuous two-loop matching. The optional finite terms cross that cutoff. The test records both outcomes. Crossing, confinement and RGI slopes agree to $10^{-6}$ with two shifted ODE solves using new mass crossings at each displacement and a common 1 GeV evaluation point. This checks the implementation. Perturbative truncation near charm, inverse-heavy-mass effects, mixed interactions and physical input uncertainties remain. In pure leading-power three-flavour QCD a nucleon response takes the form $L_3+\sum_q f_{Tq}(s_3-L_3)$ with $f_{Tq}=\partial\ln m_N/\partial\ln\widehat m_q$ at fixed confinement and other RGI masses. The corresponding leading chiral mass-squared slope is $s_3+L_3$.

## Electromagnetic boundary test

The UV condition on QCD alone says nothing about the UV electroweak slopes. For this test define $A_U=1/\alpha_Y+1/\alpha_2$ at $\mu_U$ in ordinary hypercharge normalization. At leading logarithmic order with Standard Model charged content, put $u=D\ln\mu_U$, $\alpha_0=\alpha(0)$, $w=D\ln M_W$. Then

$$
D\ln\alpha_0 = -\alpha_0 D A_U + \frac{\alpha_0}{2\pi}\left(B-\frac{11}3 u\right),
$$

$$
B=\frac43\sum_{e,\mu,\tau} \tau_\ell
 +\frac{16}{9}(\tau_t+\tau_c)+\frac49\tau_b
 -7w+\frac83 L_3 + \Delta_{\rm had}.
$$

This follows from each charged threshold contributing $b_j\ln(\mu_U/T_j)/(2\pi)$ to inverse charge. Dirac fermions carry $b_j=4N_c Q^2/3$. The broken electroweak charged vector sector including its gauge completion gives $-7$. The charges sum to $11/3$ including the light sector. A fixed vev and varying Yukawas allow $w=0$ at tree level, while a moving vev at fixed Yukawas gives $w=1$. A UV mass rule by itself leaves this open.

Approximating the light-quark polarisation by a single scale proportional to confinement sets $\Delta_{\rm had}=0$. A second check retains leading chiral logarithms below that scale. The charged pion and kaon each count as one complex scalar of weight $1/3$. Their leading strong masses obey $m_P^2\propto\Lambda_3(\widehat m_i+\widehat m_j)$, ignoring electromagnetic mass splittings. Add only the running **below** confinement,

$$
\Delta_{\rm had}^{\rm log} = \frac13(\tau_\pi-L_3)+\frac13(\tau_K-L_3)=\frac{s_3-L_3}3.
$$

For fixed UV couplings and point, unit elementary fermion slopes and $(L_3,s_3)=(2/9,1)$, the following are illustrative sensitivities per unit $\sigma$.

| Weak slope | Confinement proxy | Including leading chiral logs |
|---|---:|---:|
| 1 | 0.001850 | 0.002151 |
| 0 | 0.009980 | 0.010281 |

For $w=1$ the two brackets $B$ are $43/27$ and $50/27$. The latter exactly reproduces the three-light, three-heavy coefficient of Fradette et al., equation (8), in their zero-momentum Higgs-mixing limit.

Finite hadronic matching depends on light-quark mass ratios, with strange-quark effects especially important. A quantitative result requires this response of the hadronic vacuum polarization as well as mixed QCD and electroweak matching. The two columns give no rigorous error interval. In particular, insertion of the higher-order strong slopes alone would give incomplete corrections.

Holding $\alpha_0$ fixed requires $D A_U=(B-11u/3)/(2\pi)$ at this order. At fixed $\mu_U$ this generally requires a correlated UV gauge response, a compensating contribution or a special cancellation. A matter compensator with all threshold slopes and $u$ equal to one passes at fixed $A_U$. For any of these choices an actual variation per unit $\phi/M$ carries an additional factor $d$.

## Prior work and scope

* [ALPHA Collaboration, section 3](https://arxiv.org/abs/1809.03383) develops the heavy-quark mass scaling function and tests perturbative decoupling in a simplified theory. [Chetyrkin, Kühn and Steinhauser](https://arxiv.org/abs/hep-ph/0004189) supply running and finite decoupling conventions.
* [Dent, equations (11)–(13)](https://arxiv.org/abs/hep-ph/0305026) directly anticipates the electromagnetic threshold sum and confinement approximation. [Fradette et al., Phys. Rev. D 99, 075004, equation (8) and Appendix A](https://doi.org/10.1103/PhysRevD.99.075004) discusses the weak contribution and the light-meson ambiguity in a scalar decay calculation. [Gasser and Leutwyler](https://doi.org/10.1016/0550-3213(85)90492-4) give the three-flavour chiral framework.
* This is an application and numerical audit of known threshold physics. No boundary condition here follows from order counts, and the test cannot discriminate a fundamental metric reproducing the same records.
