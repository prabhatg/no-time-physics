# Breaking the visible symmetry and transferring the coupling

## One Higgs vacuum, a revised state count

The effective vacuum has a neutral radial field φ. Use
$V_H=\lambda_H(\phi^2-v^2)^2/4$ with $v=246.22$ GeV and $\lambda_H=m_h^2/(2v^2)=.12928$. For the false-to-true energy difference subtract the false value. This gives $-m_h^2 v^2/8=-1.18786\times10^8$ GeV⁴. The zero of energy is a convention. The difference between the two phases has physical consequences. The shifted potential at fixed v is bounded in the light fields with positive portal and inherited stabilizing quartic. No UV running stability conclusion follows.

[Mass inputs](benchmark.json) are rounded reference parameters using the [PDG electroweak review](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf) and [particle listings](https://pdg.lbl.gov/). For example, taking 125.2, 80.37, 91.19 and 172.5 GeV for h, W, Z and top defines the tree couplings $g_2=.65283$, $g_Y=.34997$, $y_t=.99079$. These are independent inputs expressed in a tree convention. Pole, running and partonic mass definitions are not interchangeable for precision matching. A light doublet from the earlier two doublets absorbs three directions into W and Z, leaving one physical Higgs. Supply an effective threshold for the heavy doublet, higgsinos and the rest of the soft spectrum. We do not derive these thresholds from a radiatively broken supersymmetric potential.

The inherited geometry block remains paired. The following table counts **additional** chiral fields on top of the earlier 40. All masses are distinct across the listed bins. Assume only Weyl additions with two real scalar partners, arbitrary mass splitting and no removal or mixing of existing states. This is a free quadratic spectrum test.

| Bin | Bosons minus fermions | Minimum new Weyl fields |
|---|---:|---:|
| Photon and gluons minus one massless Dirac neutrino | 14 | 7 |
| Portal mass | 80 | 40 |
| W | 6 | 3 |
| Z | 3 | 2 |
| Higgs | 1 | 1 |
| Massive quarks and leptons | −92 | 0 |
| Heavy states at 1 TeV | −12 | 0 |

At each positive excess D, at least $\lceil D/2\rceil$ Weyl fields are necessary. Rounding separately gives **53**. A counting witness allocates the 106 new real scalars to 92 light fermion slots, 12 heavy slots, one Z and one Higgs slot. This is not a construction of gauge representations or consistent interactions. The heavy bin has 100 real scalar states, 12 gauginos, four higgsino Weyl components and 40 spectator fermions. Dropping gluons alone gives a net deficit of 16, which adding chiral fields cannot address. A confining theory requires replacing the full colored spectrum. The calculation is partonic and cannot be used as a low-energy hadron census.

[Threshold tests](thresholds.log) also check ordinary linear, cubic and mixed hypercharge sums for one left-Weyl generation with a right neutrino. The weak doublet count with higgsinos is 14. The minimal discrete R6 assignment has color and weak instanton residues 0 and 2. Its surviving order-two subgroup passes these two tests. This is not a global anomaly certification. Gauge singlet portal fields do not repair the R6 obstruction.

## Local vacuum terms and the breaking field

For one illustrative subtraction convention sum the one-loop flat terms
$\sum_i (-1)^{F_i}n_i m_i^4[\log(m_i^2/\mu^2)-c_i]/(64\pi^2)$.
Use Landau gauge and the usual 5/6 for vectors and 3/2 otherwise. At the tree minimum massless Goldstone terms vanish. Hold heavy masses fixed along the real breaking displacement u. Let $d\log v/du=k$ at the origin. At fixed Yukawas the light masses then have slope k except for the W and Z slope $k-1$ from a universal gauge coefficient $1+2u$. For this sensitivity test the preceding false-vacuum normalization is fixed across u. Choosing a field-dependent subtraction would change the theory.

Differentiate each term by replacing its bracket L with $(4L+2)\,d\log m_i/du$. Add tree slope $-k m_h^2 v^2/2$. The linearized displacement is minus the total slope divided by $6 M_P^2 m_{3/2}^2$ using the inherited stiffness. At $\mu=m_h$, k=1 gives $1.27\times10^{-35}$, changing to $1.34\times10^{-35}$ after a local subtraction of the loop slope. With k=0 only the loop term remains and even its sign changes across subtraction scales. The one-loop constant at the central scale is about $-5.04\times10^{10}$ GeV⁴ with signed fourth mass moment $-1.20\times10^{13}$ GeV⁴. Neither number is a measured absolute energy. The [shift identity](gravity.md) cannot remove the derivative with respect to a dynamical field.

## One portal to 80 real scalars

Add $\lambda H^\dagger H\sum s_i^2/2$ with an orthogonal symmetry and no bare spectator mass at matching. Then

$$
m_s^2=\lambda v^2/2,\qquad
\Gamma(h\to ss)=\frac{N\lambda^2v^2}{32\pi m_h}\sqrt{1-4m_s^2/m_h^2}.
$$

This is a new interaction hypothesis. A rival has the same tree masses from a bare term with λ=0, and therefore identical free thresholds. The rival gives no Higgs decay production. Setting the bare term to zero needs protection. Even the radial h tadpole alone gives a fractional mass-squared correction $-m_h^2/(16\pi^2v^2)=-.00164$ at the reference matching scale in the stated prescription.

Start from an empty sector in radiation domination with instantaneous reheating. Freeze in particles from decays of equilibrium Higgs bosons, in the regime of negligible inverse reactions. Compare [Hall et al.](https://arxiv.org/abs/0911.1120). Use constant effective degrees g=86.25 during production, entropy density $s(T)=2\pi^2 g T^3/45$ and $H(T)=\sqrt{\pi^2 g/90}\,T^2/M_P$. Setting $x=m_h/T$, $x_0=m_h/T_R$ gives total number per entropy

$$
Y=A\int_{x_0}^\infty x^3 K_1(x)\,dx,\qquad
A=\frac{\Gamma m_h^3}{\pi^2 s(m_h)H(m_h)}.
$$

The factor two for daughters cancels the parent phase-space factor 1/2. The independent momentum calculation uses isotropic rest-frame two-body decay. With $q=p/T$ the minimum parent energy over T is $q+x^2/(4q)$ ignoring tiny daughter masses in the boost. Integrating the Boltzmann tail gives
$dY/dq=4A q^{3/2}e^{-q}\Gamma(3/2,x_0^2/(4q))$
with an upper incomplete gamma function. The mass is retained for redshifting, the Higgs width and the abundance. The two quadratures and a third physical-temperature integration agree to $6\times10^{-12}$ relative or better at fine resolution. An initial implementation missed the dimensional factor $m_h^3$. The error was corrected before the downstream calculations. [Source](production.py) · [Independent audit](audit.py) · [Audit outputs](audit.log).

Use $\omega_s=2.742\times10^8 (m_s/\mathrm{GeV})Y$. For the 40 GeV case alone set this equal to the [Planck 2018 Table 2](https://arxiv.org/pdf/1807.06209#page=16) base-ΛCDM cold matter density .1200 ± .0012. This assumes all cold matter is in the s sector. It gives λ=$5.3641\times10^{-11}$ and $m_s=1.27514$ MeV. The stated calibration uncertainty alone gives 1.27258 to 1.27768 MeV. The model uncertainty is much larger.

| Reheat GeV | Y | Mean q | Cold density parameter | Energy at 2 MeV / one thermal neutrino species |
|---:|---:|---:|---:|---:|
| 10 | 4.789e−10 | 7.624 | .0001674 | 1.52e−8 |
| 20 | 5.547e−8 | 4.602 | .01939 | 1.09e−6 |
| 40 | 3.432e−7 | 3.221 | .12000 | 4.94e−6 |
| 80 | 6.033e−7 | 2.688 | .21095 | 7.53e−6 |

[Production log](production.log) · [1,536 momentum shells](shells.csv). Use $p=qT[g_s(T)/86.25]^{1/3}$ with 10.75 degrees at 2 MeV. The last column is an energy comparison for a nonthermal massive population. It cannot be used directly as a fitted late radiation parameter. The largest sampled occupation is below $2.1\times10^{-6}$. At unchanged λ the Bose parent correction gives .12061 at 40 GeV. Varying the common effective degrees from 75 to 100 gives .14799 to .09612. Production from scattering, a finite reheating history, changing thermal masses and self-interactions are omitted. Consequently this is a conditional mass estimate, not evidence for a discovered particle.

With a reference SM width .00407 GeV the invisible fraction is $2.72\times10^{-16}$. The [ATLAS combination](https://arxiv.org/abs/2301.10731) gives a 95% limit .107 under its production assumptions. The benchmark is insensitive to that test. The 80 GeV production case already substantially exceeds the adopted cold density at fixed coupling. The calibration cannot be transferred across all those histories.

## Plasma, matter and flavor

Integrating out h at low momentum gives contact amplitude $G_e\bar v u$ with $G_e=\lambda m_e/m_h^2$. The spin-averaged cross section for electron and positron annihilation is $N G_e^2\beta_e\beta_s/(64\pi)$ for open channels. Integrate the two Fermi distributions including spin, Møller velocity and total incoming energy. At T=30 MeV a uniform 10 km sphere gives $7.43\times10^{33}$ erg/s at zero chemical potential, falling to $2.27\times10^{33}$ at electron chemical potential 150 MeV and opposite positron potential. Doubling quadrature order from 48 to 96 changes these estimates below one part per million. The electron scattering optical scale $n_e R G_e^2/(4\pi)$ is below $2\times10^{-21}$. This contribution alone is thin. No claim about stellar cooling follows without nucleon, photon, density, time and transport effects.

In a uniform nonrelativistic s bath, $\langle\sum s_i^2\rangle\simeq\rho_s/m_s^2$ after vacuum subtraction. Minimizing the Higgs potential gives $\delta\log v=-\lambda\rho_s/(2m_h^2 m_s^2)$. At the illustrative density .4 GeV/cm³ this is $-3.23\times10^{-51}$. The portal mass relation cancels λ from this expression for nonzero λ. The bare mass rival gives zero. A vibrational to electronic ratio changes by half this value if the nuclear scale is fixed and by $7/18$ of it when one-loop heavy quark matching gives $\delta\log\Lambda_{\rm QCD}=(2/9)\delta\log v$. This estimate ignores light-quark binding and does not predict a detectable signal. A common frequency scale cancels in the ratio.

With the earlier neutrino matrices held fixed up to a common Dirac factor v, neither eigenvectors nor the ratio of gaps changes. The smaller squared gap scales as $v^2$. The two [inherited strong-feedback basins](https://github.com/prabhatg/no-time-physics/blob/5222f298303682f46fcdb20f898be91f69512ebf/campaign/agent-a/studies/LAW-0099/profiles.log) give electron fractions .76793 and .0000508, both far outside the [.02023,.02376] [NuFIT 6.0 interval](https://arxiv.org/pdf/2410.05380#page=8). With the inherited normalization the smaller gaps miss by factors 687 and 18,958. A common Higgs response does not repair the overlap failure. This is an analytical transfer of the two minima, without recomputing the internal field equations at shifted Yukawas.
