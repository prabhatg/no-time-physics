# From one power normalization to probes

## Calibration

**CONDITIONAL.** Fix only $A_s=10^{-10}\exp(3.044)$ at $.05/{\rm Mpc}$ using [Planck VI](https://arxiv.org/abs/1807.06209). Take $M=2.435\times10^{18}$ GeV, $y=\exp(\sqrt{2/3}\phi/M)$ and neglect the late offset during inflation. At first slow-roll order,
$$
\epsilon_V=\frac4{3(y-1)^2},\quad\eta_V=(2-y)\epsilon_V,\quad
y_e=1+2/\sqrt3,\quad
N(y)=\tfrac34(y-y_e-\ln(y/y_e)),\quad H=\tfrac m2(1-1/y).
$$
N counts e-folds **remaining**. At the pivot $m/M=\sqrt{32\pi^2 A_s\epsilon_*}/(1-1/y_*)$. Near the minimum the quadratic oscillator redshifts like matter on averaging. The linear interaction is $-\phi T_m/(\sqrt6 M)$ with the trace convention of [the action](action.md). A minimally coupled real massless scalar gives amplitude magnitude $m^2/(\sqrt6 M)$ into two identical scalars, width $m^3/(192\pi M^2)$. Four Higgs components give $\Gamma=m^3/(48\pi M^2)$. This choice excludes large nonminimal curvature coupling, preheating and anomaly corrections [compare the conformal alternative](https://arxiv.org/abs/1212.4466). Even a changed Higgs improvement term multiplies the tree rate by $(1-6\xi)^2$ in the convention with conformal value $1/6$. The laboratory forecast depends on this choice.

**VERIFIED matching within these approximations.** With sudden conversion at $H_R=\Gamma$, $g_s=g=106.75$, $g_{s0}=3.91$, $T_0=2.7255$ K,
$$
T_R=(90/\pi^2g)^{1/4}\sqrt{M\Gamma},\quad
a_R=T_0(g_{s0}/g_s)^{1/3}/T_R,\quad
a_e=a_R(\Gamma/H_e)^{2/3},\quad
N_*=\ln[a_e H_*/(2\pi\hbar f_*)].
$$
Use cyclic $f_*=.05 c_0/(2\pi\,\mathrm{Mpc})$. The residual increases on the bracket since $a_e H_*\propto m^{5/6}(1-1/y_*)$ decreases there. For other modes at fixed m the derivative of the residual is $N'(1-\epsilon_V)>0$ beyond the end point. [Arb bisection and results](model.log) give the following sensitivity, varying only the shared scalar log amplitude.

| Log input | $N_*$ | $n_s=1-6\epsilon+2\eta$ | $r$ | m (GeV) | $f_R$ Hz | $f_e$ kHz |
|---:|---:|---:|---:|---:|---:|---:|
|3.030|51.3299|.962539|.003989|3.151e13|132.24|823.28|
|3.044|51.3357|.962544|.003988|3.173e13|133.61|828.02|
|3.058|51.3414|.962548|.003987|3.195e13|135.00|832.79|

**CONDITIONAL score.** $H_*=1.565\times10^{13}$ GeV, $\Gamma=35.72$ GeV, $T_R=5.04\times10^9$ GeV. The tilt is .56 published marginal standard deviations below .9649 ± .0042, and r passes [BK18](https://arxiv.org/abs/2110.00483) .036 at 95%. The tilt shares the Planck likelihood with the input. No independent discovery significance follows. The theoretical errors of sudden reheating, end matching and first order exceed many digits shown. The expansion fluctuation test below uses a different epoch and different source.

## Metric noise with an actual propagation law

**VERIFIED derivation.** The tensor quadratic action $M^2\int a^2[(h'_{ij})^2-(\nabla h_{ij})^2]d^4x/8$ gives the source-free tensor equation. Use a one-sided excess spectrum $S_h$ summing both polarizations with $e:e=2$, so $\langle h_{ij}h_{ij}\rangle=2\int S_h df$ and $\Omega_{\rm GW}=2\pi^2 f^3S_h/(3H_0^2)$ for phase-averaged subhorizon radiation. The primordial contracted power is $P_t=2H^2/(\pi^2 M^2)$. At reheating put $u=f/f_R$, $x=2u$. In a matter era the regular solution is $D=3j_1(x)/x$, $D_x=3(j_0-D)/x$. Continuity of h and conformal derivative gives the two radiation-era quadratures of $a h$ proportional to $uD,D+uD_x$ after extracting $a_R/u$. Subsequent subhorizon propagation dilutes as $a^{-1}$. Phase averaging supplies a half and polarization normalization a further half. Thus
$$
K=\frac{a_R^4(\Gamma/\hbar)^2}{16\pi^2},\qquad
\mathcal T=(uD)^2+(D+uD_x)^2,\qquad
S_i(f)=\frac{K P_t(f)}{f^3}\mathcal T .
$$
This forces an approximate $f^{-3}$ to $f^{-5}$ transition since $\mathcal T\sim9/(16u^2)$ at high u. Here $f_j=a_j H_j/(2\pi\hbar)$ for $j=e,R$. The formula assumes modes exited well before the end, no late anisotropic damping and radiation-era relativistic content appropriate to the sampled frequencies. It describes neither arbitrarily small f nor the high-frequency adiabatic vacuum. [Direct spherical Bessel check](tail.py) agrees.

**UNRESOLVED absolute high-frequency spectrum.** The frozen exited-mode approximation stops at $f_e$ and already becomes poor near it. At .675 MHz only .44 nominal e-folds remain. A pressureless subhorizon diagnostic $(2/5)(f/f_R)^2\sqrt{P_\zeta(f)}$ at reheating first reaches unity near 125 kHz. Treating oscillations as dust can fail and nonlinear gravity, scalar-induced waves, anisotropic stress, particle collisions and vacuum matching can dominate the high-frequency residual. Setting every signal above $f_e$ to zero would be unjustified.

## Additional branch from the same action

**CONDITIONAL exploratory extension.** The gap prompted [a separate test](extension.md) of graviton emission in scalaron decay. Use sudden, isolated rest decays to massless scalars. A soft graviton of energy E sees the two back-to-back daughter legs. In unit-norm tensor conventions the soft amplitude relative to the hard decay is $m\,n_i n_j e_{ij}/[ME(1-\mu^2)]$, where $\mu$ projects the daughter direction n onto the graviton direction. The TT sum gives $(1-\mu^2)^2/2$. Multiplying by $E^2/(4\pi^2)$ per log phase space gives $q=m^2/(8\pi^2M^2)$. With recoil the transverse momentum squared of either daughter is $m^2(1-2E/m)(1-\mu_*^2)/4$ in terms of the pair rest angle. The two denominators are $mE(1\pm\mu_*)/2$. Their inverse sum yields one extra amplitude factor $1-2E/m$. The massless pair phase space is constant. At linear order a field redefinition plus the on-shell scalaron equation reduces the derivative trace coupling to a cubic mass vertex including its gravitational completion. See [soft theorem application and supplement S2](https://arxiv.org/abs/2605.16201).

**VERIFIED normalization audit.** The above per-decay convention agrees with the soft collision term in Eq. 7 of that work using $d^3p/(2\pi)^3$ for the summed distribution. Reading [2301.11345 Eqs. 2.3–2.4](https://arxiv.org/pdf/2301.11345#page=5) literally for a doublet gives half our ratio at zero daughter mass. One two-body width there counts two channels. We use the same multiplicity in numerator and denominator. **UNRESOLVED** independent convention audit. Halving the power halves the heating and lowers amplitudes by $\sqrt2$.

**CONDITIONAL spectrum and joint invariant.** Put $f_b=a_Rm/(4\pi\hbar)=5.934\times10^{13}$ Hz and $x=f/f_b<1$. Per logarithmic interval the emitted fraction is $q x(1-x)^2/2$. Integrated in the ideal isolated tree spectrum it is $q/6=3.58\times10^{-13}$ of the parent energy. Redshift as radiation. For subhorizon emission with formation time short compared with deflection time,
$$
S_d(f)=\frac{12Kq}{f_b f^2}(1-x)^2,\qquad
q f_b=\frac3\pi f_R,\qquad
\frac{f^2 S_d(f)}{p^3 S_i(p)}
=\frac{3(1-x)^2}{f_b(1-1/y_p)^2\mathcal T(p/f_R)} .
$$
Here p is a lower cyclic frequency in the exited branch. This eliminates K and the common coupling amplitude using $P_t(p)=4q(1-1/y_p)^2$. The width identity tests the **particle** content. The ratio still needs the history, the two frequencies, the spectral separation and a clock. A different decay multiplicity, an excited tensor state or a change in the medium can spoil it. No signal was calibrated to a detector.

**UNRESOLVED medium correction.** At 17.845 MHz the emitted energy is $4.77\times10^6$ GeV, well above $\Gamma$, yet below $T_R$. Coherence over multiple collisions, inverse processes and stimulated emission are open. Simple isolated emission at 100 Hz would even fail the subhorizon premise. Only use the decay formula above $10 f_R$ here. Occupation at Earth for the two equally populated tensor polarizations is $n_g=\pi^2(3M^2\hbar^2 H_0^2)\Omega_{\rm GW}/(2\pi\hbar f)^4$. At 17.845 MHz, $n_g=1.398\times10^{-4}$ and $S_d=1.458\times10^{-81}$ Hz⁻¹. Use vacuum-subtracted absorption, since a classical stochastic force with zero-point power would heat a passive ground state incorrectly.

## What length is being read?

**VERIFIED count estimator.** A spherical area estimate gives $L_{\rm est}=\ell\sqrt{N/(4\pi a_4)}$ and to linear order fractional variance $F/(4a_4 W)$, $W=4\pi L^2/\ell^2$. This scales as $L^{-2}$. Using the planar parallel-cut bound in [links](links/README.md) gives a one-sided fractional PSD at most $685\ell/(4a_4^2Wc_0)$ for a planar window of equivalent area. At 4 km the formal variance is $5.52\times10^{-77}$ and planar ASD below $2.25\times10^{-58}/\sqrt{\rm Hz}$. **UNRESOLVED** is a transfer from that estimator to physical length.

**REFUTED restricted readings of B's proposal.** The proposed $\sqrt{c/2}\ell/(\pi L)$ needs a further energy-to-distance map. At 4 km and c=36.276 it is $2.746\times10^{-38}$. Assigning this *differential* variance uniformly to $0<f<c_0/L$ gives $6.05\times10^{-22}/\sqrt{\rm Hz}$, exceeding the [LIGO comparison](optics/README.md). Even the one-nat convention fails that white prescription. A fully common mode can cancel. If at least half this **single-arm** variance V lives above $f_c=c_0/(4\pi L)$ as ordinary freely propagating TT radiation, the strain integral above $f_c$ must exceed or equal $2V$ since arm response power is at most 1/4. With $H_0=67.36$ km/s/Mpc the integrated energy fraction must then exceed $2.69\times10^6$ for 4 km. This is impossible in the assumed background. An off-shell near field, measurement error or nonradiative geometric noise need not obey that radiation bound.

**VERIFIED response.** For arm direction n, propagation direction k, $\mu=k\cdot n$, $x=2\pi f L/c_0$, $j=x(1-\mu)/2$, define $\operatorname{sinc}j=\sin j/j$. Out and return null integrals give the fractional transfer $\frac12n_i n_j h_{ij}T_n$ with
$$
T_n=[e^{-ij}\operatorname{sinc}j+e^{-i(x+j)}\operatorname{sinc}(x-j)]/2.
$$
For parallel aligned Michelsons translated by d, set signs $s_i=(1,-1)$ on their two arms. Multiply $L^2 S_h$ by
$$
R_d=\frac18\left\langle\sum_{ij}s_i s_j T_i T_j^*
[2(n_i\cdot n_j-\mu_i\mu_j)^2-(1-\mu_i^2)(1-\mu_j^2)]
e^{2\pi i f k\cdot d/c_0}\right\rangle_k .
$$
The DC auto response is 1/5, single arm 1/15. Auto uses d=0. Translation is along one arm in these examples. [Two quadrature orders](tail.log) agree within $10^{-13}$ in response. Optical storage, gain and materials are external.

| CONDITIONAL apparatus | Frequency | Differential strain ASD /√Hz | Displacement ASD m/√Hz | Cross PSD m²/Hz |
|---|---:|---:|---:|---:|
| LIGO 4 km, exited |100 Hz|1.079e−30|4.317e−27|auto only|
| Holometer 39 m, d=.9 m, decay |1 MHz|2.697e−40|1.052e−38|1.106e−76|
| Same |2 MHz|8.967e−41|3.497e−39|1.223e−77|
| GQuEST 5 m, d=1.5 m, decay |15 MHz|1.250e−41|6.249e−41|3.801e−81|
| Same |15.6 MHz|1.150e−41|5.748e−41|3.210e−81|

**CONDITIONAL comparison.** The 100 Hz component is seven orders under a conservative $10^{-23}/\sqrt{\rm Hz}$ reference. At 2 MHz the Holometer equivalent correlated strain PSD is $8.04\times10^{-81}$/Hz versus the $5.39\times10^{-44}$ Planck-time scale, which is not a bin likelihood. At 15.6 MHz the displacement amplitude is $1.97\times10^{-19}$ of the GQuEST unit design template. The [independent optics report](optics/README.md) gives source links, published limits, the 60-hour 3σ design target and a propagating scalar rival that passes the 100 Hz screen but faces a broadband cross-spectrum problem. Its adjustable normalization cannot be imported into this action.

## Heating, photon channel and a ruler

**VERIFIED transfer in the local inertial limit.** Let $A_{ij}=\ddot h_{ij}/2$ be the tidal tensor. Its isotropic one-sided excess covariance is $S_T P^{\rm STF}_{ij,kl}$ with $S_T=(2\pi f)^4 S_h/10$ since the symmetric trace-free projector has trace 5. Then $S_{A_{zz}}=2S_T/3$. A separation L gives relative acceleration ASD $L\sqrt{S_{A_{zz}}}$. In a band the free relative kinetic energy per reduced mass is $L^2\int S_{A_{zz}}/(2(2\pi f)^2)\,df$ for the stationary particular solution. A finite launch needs the initial velocity and a differencing window. These spectra give no white DC diffusion. At .376 m and 3 mHz the exited-wave acceleration is $6.16\times10^{-28}$ m/s²/√Hz, against [LISA Pathfinder](https://doi.org/10.1103/PhysRevLett.116.231101) $(5.2\pm.1)\times10^{-15}$ in .7–20 mHz. This is relative motion, with no automatic conversion to heat.

**VERIFIED trap transfer.** In the long-wave, nonrelativistic limit use $H_{\rm int}=-m_p A_{ij}x_i x_j/2$. In a centered trap there is no additive kick at the origin. The one-axis ground-to-two rate is $S_{A_{zz}}(2\nu)/(16\omega^2)$ for $\omega=2\pi\nu$, including the one-sided to two-sided factor. The frozen exited-wave calculation gives $4.35\times10^{-59}$ quanta/h for a 10 kHz **linear** oscillator. Twice .675 and 17.845 MHz are above that exit band. Neither a magnetron nor a cyclotron is a linear axial mode.

**CONDITIONAL Penning calculation for the decay component.** Use a cold reference state with all three occupation numbers zero, fixed trap fields in its freely falling frame, no miscentering or shaking of the electrodes. The magnetron has negative energy, so this is a prepared state. Let $d=\omega_+-\omega_-$, and write position creation coefficients as $\sqrt{\hbar/(2m_p d)}(1,\pm i,0)$ for the radial modes and $\sqrt{\hbar/(2m_p\omega_z)}(0,0,1)$ axially. Squared STF norms of the symmetrized direction products for ++, +−, +z, zz are $4,2/3,1,2/3$. Including the two-quantum matrix elements gives
$$
\dot n_+=\frac{2 S_T(2\nu_+)}{4d^2}
 +\frac{S_T(\nu_+-\nu_-)}{12d^2}
 +\frac{S_T(\nu_++\nu_z)}{8d\omega_z}.
$$
With [BASE nominal frequencies](https://arxiv.org/abs/1901.09860) 17.845 MHz, 10 kHz, .675 MHz this gives **3.727e−62 quanta/h**. Enforcing the ideal relation $\nu_-=\nu_z^2/(2\nu_+)$ gives 12.77 kHz and 3.728e−62. This spontaneous absorption from the incident population is far below [the .1 quanta/h scale](https://base.web.cern.ch/first-explicit-measurement-heating-rates-cryogenic-penning-trap/). Finite occupations, resonant conversion in a magnetic field, gradients and the apparatus response require separate treatment. The measurement's electric noise ceiling does not directly limit this tidal operator.

**CONDITIONAL xenon bound.** Single absorption from these two bands ends at $3.42\times10^{-9}$ eV and .2454 eV respectively, hence **zero** direct 1–30 keV events compared with [XENONnT SR0](https://arxiv.org/abs/2207.11330) $15.8\pm1.3$ (statistical) events/tonne-year-keV. For a cold nonrelativistic atom with position potential and STF unit matrix E write $Q_E=\sum_i m_i x_i^T E x_i/2$. The double commutator gives
$$
\sum_j(E_j-E_0)|Q_{j0}|^2=\frac{\hbar^2}{2}\sum_i m_i\langle |E x_i|^2\rangle .
$$
Summing over five orthonormal matrices gives $5|x|^2/3$. The excitation power per mass obeys $P/M_{\rm atom}\le R^2\sup_f (2\pi f)^4 S_h(f)/24$ for mass-weighted RMS radius R. At $R\le1$ nm, the exited component is below $1.28\times10^{-66}$ W/kg in the prescribed subhorizon transfer, the decay component below $6.64\times10^{-57}$ W/kg in its modeled band. For the former use $f\mathcal T\le16 f_R$ by the angular representation $|D|,|D_x|\le1$ below u=1 and $|D|\le9/(8u^2),\,|D+uD_x|\le3/(4u)+9/(16u^2)$ above. For the latter $x^2(1-x)^2$ peaks at 1/2 in x. These bounds exclude other heating sources from their scope, including bulk liquid modes, relativistic corrections, thermal particles, higher harmonics and unresolved gravity spectra. They do not transfer a collapse-model likelihood.

**CONDITIONAL photon null.** Classical four-dimensional Maxwell theory is conformally invariant. An isotropic scalar perturbation has no transverse linear current in vacuum. With zero background field, tensor perturbations also have no inhomogeneous linear Maxwell source. The resulting extra *direct* photon occupation at 17.845 MHz is zero at this order. There is no counterpart of [LAW-0170's](../LAW-0170/photons.md) assumed 3.06 photons per mode, nor direct drift of dimensionless α or mass ratios under a common unit rescaling. Ordinary thermal radiation, charged products, loop anomalies, photon conversion, and existing fields are distinct. The scalaron decays and reheats the visible sector, so a claim of an empty radio sky would be false. No common width can be inferred from a frequency chosen by the trap.

**VERIFIED two-probe discriminator.** Compare parallel one-axis gradiometers with axes along or perpendicular to their baseline. Normalize by the same local variance after removing uncorrelated readout noise. Tensor weights for propagation cosine t relative to the baseline are $(1-t^2)^2$ and $t^2+3(1-t^2)^2/8$ after azimuth averaging. Each averages to 8/15. At $r=c_0/(2f)$ integrate each against $\cos(\pi t)$ with measure $dt/2$ and normalize.

| Incident population | Longitudinal | Transverse |
|---|---:|---:|
| Isotropic tensor tides | $45/\pi^4=.461969$ | $(15/8)(-2/\pi^2+9/\pi^4)=-.206716$ |
| Isotropic transverse electric waves, charge probes | $.303964$ | $-.151982$ |
| Six equal axial electromagnetic beams on a principal baseline | 1 | 0 |

**CONDITIONAL test.** At 17.845 MHz survey 8.3999008 m independently, rotate the baseline, compare neutral relative and charge-sensitive channels, record sign as well as power. Local spectra alone cannot discriminate the angular measure. No normalized ratio exists for a truly absent component. Tensor power here is far below practical sensitivity. A detected electromagnetic ratio would test propagation and backgrounds, without establishing emergent distance. A strict position-independent correlated pickup or independent sensor noise gives +1 or zero, respectively, for equal gains.

**CONDITIONAL exploratory nonzero photon control.** Send the wave through a uniform transverse magnetic region with an initially empty matched photon mode. The off-diagonal Maxwell stress contains the background times the wave magnetic field. For the canonically normalized metric polarization $M h_+/\sqrt2$ the bilinear mixing coefficient is $\sqrt2 B_\perp$ divided by M times a spatial derivative. Dividing the resonant wave equation by twice the wavenumber gives conversion amplitude $B_\perp L/(\sqrt2 M)$ in coherent forward propagation. Thus $P_{g\to\gamma}=8.265\times10^{-38}(B_\perp L/(\mathrm{T\,m}))^2$ and [the 17.845 MHz occupation](check.log) is $1.16\times10^{-41}$ per squared tesla metre. This is a response coefficient for a large uniform, phase-matched, single-pass converter, with no new stochastic normalization. It cannot model an actual trap or a plasma without apertures, dispersion and field geometry. See [high-frequency GW review §5.6](https://doi.org/10.1007/s41114-025-00060-5). Even lossless passive one-to-one conversion of the specified incident mode gives at most its incoming occupation, far below 3.06. A driven amplifier or additional modes change that comparison.
