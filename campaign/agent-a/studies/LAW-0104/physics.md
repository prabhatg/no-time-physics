# Which other laws transfer?

The quantum argument fixes relative rates under exact assumptions. It leaves the characteristic speeds, gravitational strength, particle spectrum and boundary conditions open. Here we test additional mechanisms with their inputs exposed. The continuous wave, shell and cosmology calculations are effective descriptions in different limits. Only the indicated equations or distributions are transferred between them.

## Two wave sectors and a metric

In a radial chart with spatial line element $\Lambda^2 dr^2$ take two canonical pairs, one scalar and one transverse polarization analogue. In the smooth principal part let

$$H_i[N]=\int dr\,N\frac{a_i p_i^2+b_i(q_i')^2}{2\Lambda},\qquad D_i[w]=\int dr\,w p_i q_i'.$$

With periodic or vanishing boundary terms, varying q gives $-(Nb_i q_i'/\Lambda)'$, and varying p gives $Na_i p_i/\Lambda$. Antisymmetrization in lapses yields $a_i b_i D_i[(NM'-MN')/\Lambda^2]$ for constant coefficients. If the common gravitational constraint has this unit shift coefficient and the two flows can be varied independently, each product must equal one. Positive $a_i=Z_i,b_i=1/Z_i$ leaves impedance free. The local speed in metric units is $\sqrt{a_i b_i}$. A change of speed to 1.01 gives a residual of 0.005264 on the [256-point periodic profiles](gradient.py), versus below $4\times10^{-16}$ for four matched impedances. The classical gravitational kinetic and curvature prefactors can rescale reciprocally while their bracket product stays fixed. This test cannot determine Newton's constant. It uses the smooth radial algebra, with no quantization, distributional junction proof, full Maxwell reduction or propagating spherical Maxwell monopole.

## From an excited surface to outgoing energy

A nonradiating shell in the previous study had no channel for heating. Add a proper displacement q and momentum $p=\dot q$ with energy $e=(p^2+\omega^2q^2)/2$. On the outgoing comoving half-line use wave action density $(\phi_t^2-\phi_x^2)/(2Z)$ and boundary $\phi(t,0)=gq(t)$. In the absence of incoming waves the solution is $gq(t-x)$ on the emitted portion. The boundary reaction is $g\phi_x/Z=-g^2p/Z$ and outward power is $-\phi_t\phi_x/Z=g^2p^2/Z$. Summing channels gives

$$\dot p=-\omega^2 q-\Gamma p,\qquad \dot e=-{\cal L}=-\Gamma p^2,\qquad \Gamma=\sum_i g_i^2/Z_i.$$

A common speed thus permits different branching fractions. This assumes a locally planar, frequency-independent load. It ignores curvature scattering and subsequent reflections.

In 3+1 dimensions use $G_N=c=1$, flat interior and outgoing Vaidya exterior $ds^2=-(1-2M/r)du^2-2du\,dr+r^2d\Omega^2$. Work on the untrapped positive-root branch with shell proper time, $v=\dot R$, $\kappa=4\pi G_N\sigma$, $m=\kappa R^2+m_0+e$. The assumed angular junction and timelike normalization give

$$\beta_i=\sqrt{1+v^2},\quad \beta_o=\beta_i-m/R,\quad M=m\beta_i-m^2/(2R),\quad z=\beta_o+v=1/\dot u.$$

Outgoing null energy is redshifted once in energy and once in arrival rate. Hence $dM/du=-z^2{\cal L}$ and $\dot M=-z{\cal L}$. Differentiating M with $\dot m=2\kappa Rv-{\cal L}$ and continuing smoothly through $v=0$ gives

$$\dot v=-\frac{\beta_i}{m}\left({\cal L}+2\kappa R\beta_o+\frac{m^2}{2R^2}\right).$$

Prescribing the exterior and matching flux in geometric optics is an additional approximation. This is a thin-shell model, with [classical shell formalism](https://arxiv.org/abs/gr-qc/9409045) as background. No full Einstein–scalar boundary problem has been solved.

| Rate | Energy leaving surface by proper time 3 | Bondi mass loss | Final radius | Final velocity |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 9.94183 | −0.13910 |
| 0.25 | 0.0264043 | 0.0242783 | 9.73890 | −0.27052 |
| 0.5 | 0.0388648 | 0.0352598 | 9.59980 | −0.34447 |

[Inputs](interface.md) · [Integrator](interface.py) · [Emission history](emission.csv) · [Spectral weights](spectrum.csv) · [Checks](interface.log)

At 0.25 the time dilation factor z spans 0.7430 to 1.0800. The histogram bins $80z$ with weights $z{\cal L}d\tau$ in the ray limit. A resolved Fourier spectrum would also depend on phase coherence. Checks use the analytic underdamped displacement, junction reconstruction, accumulated surface energy and independent integration over u. Maximum defect is below $1.1\times10^{-12}$. Doubling the sampling and maximum-step resolution from 4,096 to 8,192 intervals changes the reported endpoint quantities by less than $4\times10^{-14}$. Replacing $p^2$ by its cycle average e changes the 0.25 Bondi loss by $-1.69\times10^{-5}$. An additional [flat wave grid](outgoing.py) independently evolves the wave driven by the analytic displacement. At unit Courant number the detector at x=0.75 samples the delayed profile to roundoff. At 8,192 steps the wave energy and integrated detector flux agree with the appropriate oscillator losses within 0.0000028 and 0.0000025 respectively. Errors fall fourfold per doubling. This [post-run audit](outgoing.csv) checks the planar load only, with no independent curved-spacetime feedback.

## Early universe transfer and the missing support

Take only the weak-field, cycle-averaged law for a pressureless population X. In natural units assign $\Gamma=H_{\rm rad}(30\,{\rm MeV})=4.165\times10^{-22}$ GeV and $\rho_X/\rho_b=0.0175865962$ at 2 GeV. Here b denotes the equilibrium bath. Both are inherited choices. The high-temperature portal distribution, 224 momentum bins, gives $\Omega h^2=0.255273$ before dilution, with the cosmological reduced Hubble parameter h distinct from Planck's constant. The particle mass is 1.27514 MeV. Take a visible power fraction f, no initial dark radiation d, and spatially flat expansion.

$$3M_P^2H^2=\rho_b+\rho_X+\rho_d,\qquad \dot\rho_X=-(3H+\Gamma)\rho_X,$$
$$\dot\rho_b+3H(\rho_b+P_b)=f\Gamma\rho_X,\qquad \dot\rho_d+4H\rho_d=(1-f)\Gamma\rho_X.$$

Thus $T\,d(sa^3)/dt=f\Gamma\rho_X a^3$. [Plasma evolution](plasma.py) integrates using log cooling and compares comoving entropy growth D with the equation of state. It checks monotone cooling and agreement within $10^{-7}$. Extra radiation at 2 MeV is divided by $7\pi^2 T^4/120$ for an equivalent species. [Redshift weights](redshift.csv) propagate energy by emission scale factor, assuming no subsequent absorption. Each prediction reuses the same chosen initial density. The full-visible normalization was calibrated in earlier work.

| Visible f | D | Extra equivalent species | Cold $\Omega h^2$ | Final baryons fixed, helium mass fraction | D/H × $10^5$ early fixed | D/H × $10^5$ final fixed |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.0000 | 10.4684 | 0.25527 | 0.32737 | 6.213 | 6.213 |
| 0.5 | 1.5967 | 2.8074 | 0.15987 | 0.27406 | 7.484 | 3.573 |
| 0.99 | 2.1171 | 0.03858 | 0.12058 | 0.24306 | 8.530 | 2.614 |
| 1 | 2.1273 | 0 | 0.12000 | 0.24255 | 8.551 | 2.600 |

**A physical obstruction.** A stable, pressureless fraction $\xi$ of the initial X would add $\xi(2.742\times10^8)\rho_{X,0}/(s_0D)$ to the present density parameter. At f=1, even assigning it the entire 0.12 budget requires $\xi\le3.53\times10^{-8}$. With the portal already using that budget the available margin is smaller. The example shell starts with tension plus rest energy four times the excitation. A stable dust support of comparable size is incompatible with this transfer. The estimate uses the original expansion as a small-remnant background. It cannot evolve a dominant wall network. The support must dissipate, be absent, or have a different stress law. Deriving an actual population and its coupling remains open.

[Nuclear network](nuclei.py) propagates n, p, D, T, helium-3 and helium-4 with the inherited weak and reversible nuclear rates. See the [rate source](https://ntrs.nasa.gov/api/citations/19920015920/downloads/19920015920.pdf#page=42) and [previous transfer details](https://github.com/prabhatg/no-time-physics/blob/6f72ebe3190aa4714d0699461a87056a99516544/campaign/agent-a/studies/LAW-0103/transfers.md). Fixing early baryons uses final $\eta=6.1\times10^{-10}/D$. Fixing final baryons uses $6.1\times10^{-10}$ and requires more baryons initially. The two calibrations cannot count as independent successes. Doubling 48 to 96 changes relative D/H by less than $10^{-9}$ and baryon-number drift is below $6\times10^{-15}$. Truncation, rates and the assumed thermal history dominate. For scale, [PRIMAT](https://arxiv.org/abs/1801.08023) gives standard helium around 0.24709 with quoted uncertainty 0.00017. The reduced model misses this precision even without extra radiation. The large invisible branches are also in tension with the near-three effective species in [Planck plus BAO](https://arxiv.org/abs/1807.06209) under standard subsequent evolution. No likelihood or neutrino-decoupling calculation is claimed. [Cases](cases.csv) · [Abundances](nuclei.csv)

## Propagation of the radiation uncertainty

[Massive test species](radiation.py) uses the inherited line-of-sight integral with the new radiation density and entropy. At f=0.5, ratios of density response to a cold tracer at 500, 1,500 and 3,000 inverse Mpc are 0.99153, 0.90468 and 0.65390. At f=1 they are 0.98992, 0.88876 and 0.61243. Step refinement changes ratios by at most 0.000021. The calculation supplies a perfect-radiation potential. This numerical precision excludes errors from that assumption.

[Independent stress test](stress.py) couples a radiation fluid to a collisionless massless angular hierarchy and the two Newtonian potentials, with a passive cold tracer. In $x=k\tau$, free fraction F and moments $\Theta_\ell$, the quadrupole gives $\Phi-\Psi=12F\Theta_2/x^2$. The momentum constraint evolves $\Phi'=6[(1-F)V+F\Theta_1]/x^2-\Psi/x$. Higher moments obey $(2\ell+1)\Theta_\ell'=\ell\Theta_{\ell-1}-(\ell+1)\Theta_{\ell+1}$ with a free-streaming closure at the last multipole. Fix initial curvature by $\Psi_0=1.5/(1.5+0.4F)$ and $\Phi_0=(1+0.4F)\Psi_0$. Compare at equal total radiation within each branch. See [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) for perturbation conventions.

At half-visible power, putting only inherited neutrinos in the collisionless component gives peak slip 0.10993. Including the extra free modes gives 0.19805 and changes the cold response at x=80 from −36.126 to −37.328. All-invisible gives 0.25116. The all-fluid solution matches the analytic potential to $4.1\times10^{-8}$, with maximum dimensionless constraint residual $1.25\times10^{-5}$ for that control. Changing order 96 to 144 changes cold contrast by less than $4\times10^{-6}$ across all runs. The hierarchy exposes a systematic error. It does not correct the separate massive integral or predict a late matter power spectrum. [Output](stress.log)

## Does a protected charged spectrum repair flavor?

The two sourced fields on the deformed torus give neutral overlap A and Hermitian charged overlap R. Keep the old neutral $A^\dagger A$. For $D=\mathrm{diag}(m_e,m_\mu,m_\tau)/m_\tau$, set $M=D\exp[(\delta+i)(R-D)]$. At zero strain the exponential is unitary, so $MM^\dagger=D^2$ while the left basis of $M^\dagger M$ moves. A zero first diagonal element decouples that row. This protection assumes the charged hierarchy.

[Solutions](protection.csv) use grids 32 and 64, two source weights and three stationary branches per weight. All six fine-grid backgrounds satisfy the charged ratios to $10^{-7}$ at zero strain. Even strain 0.01 stays inside 1% in these six. **Zero of six** fit both neutral mass gaps against the [stored windows](inputs.json) from [NuFIT 6.0](https://arxiv.org/abs/2410.05380). Rotating the charged field cannot change those eigenvalues. A new neutral operator or different stationary background is necessary. These six branches do not exhaust the space of solutions.
