# Charge noise can heat a neutral object without accelerating its center

**CONDITIONAL input.** This [independent challenge](protocol.md) uses the LAW-0169 proton variance rate as a hypothetical calibration. Supply Maxwell dynamics, a conserved driving current, matter charges and their binding interaction. The coupling is $-\int A_\mu(J^\mu_{\rm drive}+J^\mu_{\rm matter})\,dV$. Each current is conserved. The Maxwell stress loses $F^\nu{}_\mu J^\mu$ to the matter and driver stresses, including recoil. An imposed random E without a driver supplies a response function only. A spatially uniform, varying electric field in the apparatus frame needs a source, for example $J_{\rm drive}=-\epsilon_0\dot E$ in an empty uniform region. This branch tests a sourced field. A free transverse wave bath has spatial phases tied to frequency. No derivation of E from a single scalar count follows.

## Pair, atom and bulk

**VERIFIED impulse algebra.** Write $A=eE/m_p$ and $E[A_i(t) A_j(t')]=D R_{ij}\delta(t-t')$ for each independent Cartesian axis at particle locations i,j. The expectation here is an ensemble average. Use $D=3.711911458\times10^{-9}$ m² s⁻³ per axis, $R_{ii}=1$ and positive semidefinite R. This is a two-sided electric density of $4.0455\times10^{-25}$ (V/m)² s. For charge numbers $z_i$, total mass M and ordinary nonrelativistic binding,
$$
D_{\rm CM}=D(m_p/M)^2 z^T R z,\qquad
P_{\rm all}=\tfrac32 D m_p^2\sum_i z_i^2/m_i,\qquad
P_{\rm int}=P_{\rm all}-\tfrac32 M D_{\rm CM}.
$$
These are white-noise energy injection rates from the quadratic increments of kinetic energy. The second term is center motion, including coherent sloshing in a trap. Nonnegative internal injection follows by mass-weighted Cauchy. It can leave as light or excitation instead of thermalizing. At constant field over an object $z^TRz=(\sum z_i)^2$. For independent kicks it is $\sum z_i^2$. For a bulk sample with independent neutral pairs the force variance grows linearly in pair number, the center acceleration variance falls inversely, and the total injection is extensive. In a medium a scalar Fourier-mode kernel gives the factor $|\sum_i z_i\exp(i\mathbf k\cdot\mathbf x_i)|^2$. It vanishes at zero wavevector in a neutral object and starts at dipole order or higher. The tensor field covariance and material susceptibility matter at finite wavevector.

**VERIFIED signed response.** For charges +e and −e, masses $m_p,m_e$, with $r=R_{12}$, the center and relative velocity variance rates are $2D(m_p/M)^2(1-r)$ and $D(1+b^2+2br)$, $b=m_p/m_e$. Center motion is zero for uniform r=1, $7.416\times10^{-9}$ m² s⁻³ at r=0 and twice that for r=−1. All match a single-particle calibration. Uniform internal injection is $1.068\times10^{-13}$ eV/s. Treating Xe as a rigid nucleus plus 54 mobile electrons gives $4.245\times10^{-6}$ W/kg in this white limit. A common mass-proportional acceleration instead gives zero relative drive. Charge anticorrelation invalidates a general positive lower bound on center noise.

**CONDITIONAL frequency response.** For uniform drive let x be the separation, μ the reduced mass and $\ddot x+\gamma\dot x+\omega_0^2 x=eE/\mu$. The relative acceleration power divided by the free value is
$$
G(\omega)=\frac{\omega^4}{(\omega_0^2-\omega^2)^2+\gamma^2\omega^2}.
$$
It is .000102, 10000 and 1.0203 at energies 1,10 and 100 eV for the 10 eV oscillator at $\gamma=.01\omega_0$. Restoring forces suppress low-frequency radiation even for electrically opposite accelerations. A two-stage filter $L=[1+(\hbar\omega/.001\,{\rm eV})^2]^{-2}$ preserves DC, agrees to about $10^{-8}$ at 17.845 MHz and cuts power near the 10 eV mode by $10^{-16}$. For colored inputs use the dissipated power $3\mu\gamma D(1+b)^2\int L\,G\,d\omega/(2\pi\omega^2)$ for uniform pair drive. Evaluating L at resonance estimates the resonant contribution only.

## X-ray cancellation test

**VERIFIED within the free impulse response.** At energies high compared with the binding frequencies of the participating charges, the nonrelativistic angle-averaged electric dipole result with isotropic impulsive accelerations has the form
$$
\frac{dN_\gamma}{dt\,d\ln E_\gamma}=\frac{2\alpha_{\rm em}D}{\pi c^2}L(\omega)\sum_{ij}w_i w_j R_{ij}\,\mathrm{sinc}(\omega d_{ij}/c).
$$
The soft factor per velocity change is $2\alpha_{\rm em}|\Delta v/c|^2/(3\pi)$ per log energy at unit charge. The relative phase average gives the sinc. Group a rigid nucleus into one emitter. For common acceleration, weights are $Z,-1,\ldots,-1$. The nucleus-electron term is negative. For electric acceleration the radiative weights $q_i a_i$ in normalized units are $Z^2m_p/m_N,b,\ldots,b$ and the cross coefficient changes sign. At long wavelength the common-acceleration sum vanishes. The free electric impulse kernel extrapolates to a nonzero value there, but the binding transfer G prevents interpreting it as a static emitter. The spatially separated r=0 pair loses cross terms entirely.

**VERIFIED arithmetic.** Use [XENONnT supplement Eq. S1 and Table S1](https://arxiv.org/pdf/2506.05507#page=8) for occupancy, mean radius and pair separations. For constant R=1 the mass weights reproduce their shape, with nucleus-electron radii, within-orbital distances α times radius and inter-orbital distances 1.04 times the difference of mean radii in magnitude. At 1 keV the mass shape is 28.20 instead of the incoherent-electron limit 2970. The free electric weights give $9.70\times10^9$. As a rival, let each electron be independently uniform on its own shell. Its pair phase average factors into two sinc terms. At 1 keV the respective shapes become 1.65 and $9.61\times10^9$. The same radii need not imply the same low-energy cancellation.

| Free response geometry | Mass drive | Electric drive |
|---|---:|---:|
| S1, α=1.25 | 2.12×10¹⁰ | 2.55×10¹⁶ |
| S1, α=1 or 1.5 | 2.10–2.13×10¹⁰ | 2.47–2.58×10¹⁶ |
| Independent shells | 1.69×10¹⁰ | 1.10×10¹⁶ |

**CONDITIONAL diagnostic.** Units are emitted photons per tonne-year in 20–30 keV, with flat spectrum of acceleration and incoherent addition between atoms. Compare the whole [SR0 rate](https://arxiv.org/pdf/2207.11330#page=6) in 1–30 keV, 15.8±1.3(stat) events per tonne-year-keV. The LAW-0169 budget allowing three statistical errors extra gives 571.3 events per tonne-year. The fiducial electric trial needs a net transfer into that reporting convention below $2.24\times10^{-14}$. In contrast, using L above, the triangle bound $|\mathrm{sinc}|\le1$ gives fewer than $6.93\times10^{-13}$ emitted photons per tonne-year. **REFUTED** This DC calibration fixes the X-ray output. **UNRESOLVED** Real xenon has screening, bound electrons including inner shells beyond this free approximation, correlations, an emission and absorption kernel, detector response and possible direct absorption of the driver. The XENONnT collapse likelihood cannot be transferred as a limit on this electric model. Gauge invariance alone supplies neither the spectrum nor the power reservoir.

**VERIFIED replay.** Run bash replay.sh. [Code](audit.py) uses 180-bit python-flint 0.9.0 balls and 8 Z3 4.15.4 exclusions. [Results](audit.log) integrate sinc over log energy using Ci minus sinc, and shell products using the difference of cosine integrals weighted by inverse energy cubed. The first implementation subtracted two identical interval radii and passed a ball containing zero to Ci. The diagonal now takes its exact zero-frequency primitive. Independent midpoint summation at 512 panels agrees within $3\times10^{-7}$ relative for the two nominal electric screens. Arithmetic enclosures exclude transfer modeling uncertainties.
