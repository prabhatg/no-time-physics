# Can a reheating plasma change the radio prediction?

**CONDITIONAL.** Yes. Two rates matter. Elastic collisions can be fast while directional energy loss stays slow. Even if a daughter radiates almost as in vacuum, the plasma itself can emit comparable gravitational power. Applying the equilibrium response and an isolated particle signal to the same interval without checking correlations risks double counting.

**VERIFIED method.** This independent physical check shares the LAW-0171 assumptions and central inputs but no numerical code with the parent. See [pre-score design](protocol.md), [calculation](thermal.py), [numerical enclosures](thermal.log). Run bash replay.sh with the parent dependencies. Arb intervals cover arithmetic at the specified numbers. The one-loop extrapolation, soft-kick cutoff variation, relaxation closure and parity-frequency test are exploratory. Their model uncertainties exceed the rounding errors by orders of magnitude.

## The daughter retains a direction

**CONDITIONAL setup.** Use natural units and reduced M. Reconstruct sudden reheating at $\Gamma=m^3/(48\pi M^2)$ for $m=3.17269660190\times10^{13}$ GeV. With $h_*^2=\pi^2g/90$, $g=g_s=106.75$, $T_R=\sqrt{M\Gamma/h_*}=5.042\times10^9$ GeV. The conserved comoving scale $\Theta=a_RT_R=T_{\gamma0}(3.91/g_s)^{1/3}$ gives $u=k/T_R=2\pi\hbar f/\Theta=.00094618$ at 17.845 MHz and physical emission energy $k=4.77\times10^6$ GeV. Each Higgs primary starts at $p=m/2=3146 T_R$. Use a pre-existing, equilibrated bath as a diagnostic. A strictly instantaneous decay of all particles into empty space would not provide this bath during formation.

**CONDITIONAL electroweak input.** Run $g_Y=.35830,g_2=.64779$ from 173.34 GeV with $d g^{-2}/d\ln\mu=-b/(8\pi^2)$, $b=(41/6,-19/6)$ and $\mu=\pi T$ [Buttazzo et al., Table 3 and Appendix B](https://arxiv.org/abs/1307.3536). Thus $g_Y^2=.1612,g_2^2=.3207$ at reheating. Use the soft collision kernel [Caron-Huot, Eqs. 1 and 10](https://arxiv.org/abs/0811.1603), generalized at leading order with the Higgs quadratic charges $C=(1/4,3/4)$ and $m_D^2=11g_i^2T^2/6$. For transfer q,
$$
\frac{d\Gamma_i}{d^2q/(2\pi)^2}=\frac{C_i g_i^2 T m_{Di}^2}{q^2(q^2+m_{Di}^2)},\qquad
\hat q(Q)=\sum_i \frac{C_i g_i^2 T m_{Di}^2}{4\pi}\ln(1+Q^2/m_{Di}^2).
$$
Integrate the kick rate only over $Q/2<q<Q$ to avoid counting arbitrarily soft contacts. Hard transfers, top Yukawa channels, species conversion and the full shower are missing. Extending the soft expression through $Q=T$ or $2T$ is a sensitivity test. The reported rates are proxies, without a systematic error band.

**CONDITIONAL.** For a graviton at angle cosine μ, phase accumulates as $k(1-\mu)t$ on a lightlike leg. Use $1/k$ for broad angles, and compare with diffusion $\gamma_\theta=\hat q/p^2$ and a hard gauge splitting proxy $\gamma_{\rm split}=\alpha_2\sqrt{\hat q/p}$, following [Mukaida and Yamada, Eqs. 2.8–2.11](https://arxiv.org/abs/2208.11708). The latter omits daughter Casimir changes and uses a characteristic hard energy p. For nearly collinear neutral emission the diffusion formation scale is instead $\sim1/\sqrt{k\gamma_\theta}$ if the initial line lasts that long. The computed transverse-traceless soft factor in a two-body massless decay has no collinear pole in power per solid angle.

| Q/T | kicks per $1/k$ in band | $\gamma_\theta/k$ | $\gamma_{\rm split}/k$ | $\gamma_{\rm split}/H_R$ |
|---:|---:|---:|---:|---:|
|.5|26.19|4.88e−7|.0325|4341|
|1|16.88|1.34e−6|.0539|7204|
|2|7.22|2.74e−6|.0770|10287|

**REFUTED in this diagnostic.** Many elastic contacts by themselves imply isotropization within one broad-angle formation time. The estimated collinear diffusion formation time at $Q=T$ is $863/k$, much longer than the hard splitting time $18.5/k$. A collinear splitting conserves the directional stress at zero opening angle. It takes a cascade and angular relaxation to erase the jet. Neither the elastic rate nor a first split alone gives the stress decay rate. [Mukaida and Tsuji, abstract](https://arxiv.org/abs/2609.01480) already report an infrared turnover from linear to cubic GW energy per logarithmic interval and a separate hard-soft scattering component. **UNRESOLVED** is the scale of that turnover in this specific reheating history.

## Independent thermal contribution after reheating

**VERIFIED algebra.** [Ghiglieri and Laine, Eqs. 4.1, 6.1–6.2 and Fig. 2](https://arxiv.org/abs/1504.02569) give emission $16 k^3 \eta T/(\pi m_{\rm Pl}^2)$ in the hydrodynamic regime. Since $m_{\rm Pl}^2=8\pi M^2$, the source per log k is $2u^3 T^7\hat\eta/(\pi^2M^2)$ with $\hat\eta=\eta/T^3$. This agrees with integrating $4 T^4\hat\eta/M^2$ over $d^3k/(2\pi)^3$ [Ringwald et al., Eqs. 2.4–2.6](https://arxiv.org/abs/2011.04731). Redshift with $a^4$, integrate $|dt|=M\,dT/(h_* T^3)$ from 160 GeV to $T_R$ and divide by $\rho_{c0}=3 M^2(\hbar H_0)^2$. Allow a dimensionless finite frequency factor R multiplying the shear result,
$$
\Omega_{\rm th}=\frac{2 u^3 \Theta^4}{\pi^2 M h_* \rho_{c0}} \int_{160}^{T_R}\hat\eta(T)R(T,u)\,dT .
$$
This includes only post-reheating equilibrium emission above the electroweak crossover. Dividing by LAW-0171 isolated decays with emitted fraction per log interval $[m^2/(8\pi^2 M^2)] (k/m)(1-2k/m)^2$ eliminates the critical density and redshift prefactor,
$$
\frac{\Omega_{\rm th}}{\Omega_{\rm iso}}
=\frac{16 M u^2(1-160/T_R)}{3h_*^3m(1-2k/m)^2}\langle\hat\eta R\rangle_T .
$$
The average is uniform in temperature. Frequencies are cyclic. The one-sided strain power ratio is identical.

**CONDITIONAL challenge.** At 17.845 MHz $\Omega_{\rm iso}=1.14433\times10^{-23}$ and parity needs $\langle\hat\eta R\rangle=109.30$. The hydrodynamic extrapolation at $\hat\eta=100$ to 400 gives a ratio .915 to 3.660. The prior expectation that this source is small therefore fails for the upper benchmarks. At the right-lepton estimate $\hat\eta=16/[g_Y^4\ln(5T/m_{DY})]=277.45$ frozen at $T_R$, the ratio is 2.538. **UNRESOLVED** is the actual lightlike shear spectral density. Here $u/\alpha_Y^2=5.75$, outside the hydrodynamic guideline. The [hard leading-order result](https://arxiv.org/abs/2004.11392) is also outside its region at this small k.

**CONDITIONAL exploratory closure.** Let $\rho_a/T^4=\pi^2g_a/30$ and $\tau=15\eta/(4\rho_a)$ in a single massless relaxation approximation. The stress tensor transverse angular projection yields the normalized response
$$
R(w)=\frac{15}{16}\int_{-1}^1\frac{(1-\mu^2)^2\,d\mu}{1+w^2(1-\mu)^2},\qquad w=uT\tau .
$$
The denominator comes from streaming plus relaxation on a light ray. The tensor sector has no monopole or dipole. The DC coefficient follows by isotropic fourth-moment averaging and integration by parts in momentum. At fixed shear the predicted ratio is 2.536 if all species participate at the same rate, 1.910 for $g_a=5.25$ (three right-handed charged Weyl species including antiparticles). This is an ambiguity in the transfer with the same viscosity.

**VERIFIED within the right-lepton closure.** Running the viscosity over temperature with the same one-loop input gives ratios 1.93508–1.93540 at 17.845 MHz and 4.8082–4.8093 at 35.69 MHz. There is one parity crossing between 11.9 and 12.0 MHz. Each angular contribution $u^2/[1+u^2d^2]$ increases strictly, as does the inverse recoil factor below the decay edge. For the 4096 temperature bins, shear decreases monotonically since the hypercharge logarithm stays above 1/4, while R increases. Products of opposite endpoints enclose each bin. The code checks this interval algebra, positivity and strict frequency growth with Z3. These widths measure integration error only. **UNRESOLVED** are infrared stress relaxation from the full scattering operator, nonthermal prehistory, and overlap with the hard signal. The proposed crossing is a comparison of source components. A total radio power observation alone cannot disentangle them.
