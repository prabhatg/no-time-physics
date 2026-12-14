# Microphysics and the thermal history

Use the same action convention in the calculations. The Planck mass, electroweak parameters, thermal rates and conversion between seconds and natural units remain supplied. These are consistency tests using different effective descriptions. The spin Hamiltonian does not generate the particle spectrum or the gravitational action.

## Two mass bases on one compact space

The [LAW-0099 model](https://github.com/prabhatg/no-time-physics/blob/01f4f41d766434d9a0eca41ed0d3757b38b4cf3b/campaign/agent-a/studies/LAW-0099/transfers.md) coupled two winding phases to a neutral mediator on a fixed unit torus and held the charged-lepton basis fixed. Release that constraint. Set $\theta=2\pi x+u,\ \phi=2\pi y+v$ and $D=-L^{-1}\partial_x^2-L\partial_y^2$, $L=2.6204687982390857$. With the old neutral coefficients and the new charged coefficients define

$$J_\nu=C+B\cos\phi+2{\rm Re}[e^{i\theta}(P+Q\cos\phi)],\quad
J_e=C_e+B_e\cos\phi+D_e\sin\phi.$$

For charged target ratios m normalized to tau, $C_e$ is their mean, $B_e=(m_e-C_e)F,\ D_e=(m_\mu-m_\tau)F/\sqrt3$ with $F=(1+4\pi^2L)e^{\pi/(6L)}$. These coefficients invert the zero-feedback projection. The energy after eliminating both mediators is
$$2E=\langle u,Du\rangle+\langle v,Dv\rangle-\eta\sum_{\alpha=\nu,e}w_\alpha\langle J_\alpha,(1+D)^{-1}J_\alpha\rangle.$$
The weights are 1 and r. They absorb the arbitrary relative normalization of the two sources. For r=0 the charged sector follows the deformed phases passively. This still differs from the old immobile basis.

Apply the same harmonic projection to both mediators. Mode (m,n) connects j to j+m modulo three with multiplier $\exp[-\pi(Lm^2+n^2/L)/6+2\pi i n(j+m/2)/3]$. Diagonalize both Hermitian squared matrices. If W and V diagonalize the charged and neutral matrices in ascending order, mixing is $W^\dagger V$. Compare with [NuFIT 6.0 IC19 normal ordering](https://arxiv.org/pdf/2410.05380#page=8) and inherited [mass inputs](inputs.json). The angle screen uses the three squared sines, omitting CP phase. Mass gaps are in eV². The applied 1% mass-ratio tolerance is much looser than measurement precision.

| η | r | Branch | Electron fraction of state 3 | Smaller gap | Electron/tau divided by target |
|---:|---:|---|---:|---:|---:|
| 0 | All | Calibrated | .02195 | .0000749 | 1 |
| .1 | .001 | Near original | .021948 | .00015773 | 35.27 |
| 1 | .001 | Minus | .03723 | .05182 | 2689 |
| 1 | .001 | Plus | .05934 | 1.43629 | 3162 |
| 1 | .01 | Minus | .03099 | .07001 | 2888 |
| 1 | .01 | Plus | .05735 | 1.61870 | 3238 |

None of the nine distinct nonzero-feedback cases passes. The neutral angle alone can look acceptable while the electron mass ratio fails drastically. The numerical equation residual and least preconditioned curvature, estimated by directional differences, are recorded on both grids. The tiny charged eigenvalue is a cancellation among supplied source harmonics. Deformation spoils it. The descent branches are local candidates, with no exhaustive minimum search. [Coupled solver](flavor.py) · [24 profiles](flavor.csv) · [Refinement](flavor.log)

## Nuclear reaction network

The shell model gives zero heat. In the inherited hot history that leaves $\Omega_s h_{\rm Hubble}^2=.25527$ rather than the [Planck base ΛCDM calibration](https://arxiv.org/pdf/1807.06209#page=40) .1200 ± .0012. Here the reduced Hubble parameter is unrelated to Planck's constant. Use the [seven archived histories](cosmos.csv) and [224 momentum bins](distribution.csv) from LAW-0102 as inputs, with the retuned and entropy-release scenarios serving as comparisons only.

Continue the inherited six weak conversion rates, normalized to 879.4 s, from 10 MeV. At .16 MeV start a coupled network for neutrons, protons, deuterons, tritium, helium-3 and helium-4. Integrate to .01 MeV. Use [Kawano's historical Table 2](https://ntrs.nasa.gov/api/citations/19920015920/downloads/19920015920.pdf#page=42), reactions 2–6, 8 and 9. These include n+p and D+p radiative capture, both D+D branches, T+D and He3+D fusion, and He3+n exchange. Use molar rates times baryon density divided by Avogadro's constant, with a half for identical incoming nuclei. Inverse rates enforce detailed balance. For abundance $Y_i=n_i/n_b$ and stoichiometric change S use

$$
\dot Y=\sum_j S_j k_j \left(\prod_{\rm in}Y_i-e^{-S_j\cdot \ell}\prod_{\rm out}Y_i\right)+\dot Y_{\rm weak},
\quad
\ell_i=\log[g_i (m_iT/2\pi)^{3/2}/n_b]+B_i/T .
$$

The chemical potentials cancel by conservation. Photon activity is one. Baryon yield uses the asymptotic photon convention and the instantaneous neutrino temperature to track expansion. The earlier expansion history stays fixed in the baryon sensitivity run, neglecting the subdominant change in baryon stress during BBN. Binding and rate data are supplied. No precision fit, lithium, full neutrino transport or strong interaction derivation is claimed.

| History | Helium-4 mass fraction | D/H |
|---|---:|---:|
| No dilution, hot model | .2425480 | .0000260045 |
| Portal refit | .2425477 | .0000260041 |
| Entropy release, final baryons matched | .2425477 | .0000260041 |
| Entropy release, initial baryon yield fixed | .2347338 | .0000855060 |
| D+D rates −10% / +10% | .242261 / .242808 | .0000288724 / .0000236533 |

For fixed final baryons the matched predictions overlap at this accuracy. Fixed early baryons give $\eta_{\rm final}=6.1\times10^{-10}/2.12727$. This changes deuterium strongly. The model's nominal helium differs from [PRIMAT's .24709 ± .00017](https://arxiv.org/abs/1801.08023) by about −.00454. The new calculation removes the earlier assumed capture temperature and leaves a substantial absolute discrepancy. Code refinement cannot repair historical rates or missing reactions. Baryon drift stays below $6\times10^{-15}$. [Network](nuclei.py) · [Final abundances](nuclei.csv) · [Trajectories](abundances.csv) · [Numerical checks](nuclei.log)

## Radiation-era perturbations

Use the linear collisionless equation in conformal Newtonian gauge following [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). In a radiation-only perfect-fluid metric take $x=k\tau,\ y=x/\sqrt3$ and $\Phi=\Psi=3(\sin y-y\cos y)/y^3$, normalized at early times. For comoving momentum q, write the distribution perturbation as $-\partial f_0/\partial\ln q$ times Θ. With $v=p/E$,

$$\partial_x\Theta+i\mu v\Theta=\Phi'-i\mu\Phi/v.$$

Use an isotropic $-\Phi_i/2$ initial perturbation at 2 MeV. Higher initial moments are neglected. At final X corresponding to scale factor $10^{-5}$ the projected solution is

$$
\Theta_l=-\tfrac12\Phi_i j_l(D_i)+\int_{x_i}^X [\Phi'j_l(D)+(\Phi/v)j_l'(D)]dx,\quad D(x)=\int_x^X v\,dx' .
$$

Integrate the travel analytically in radiation expansion using inverse hyperbolic sines. Project l=0,2 directly with no closure at finite angular order. Combine shells with weights proportional to their energy contribution times $-\partial\log f_0/\partial\log q$. The number-weighted slope averages 3.00000019, versus the integration-by-parts limit 3. Use a separately integrated pressureless solution with the same initially vanishing velocity,
$\delta_c=-1.5\Phi_i+3(\Phi_f-\Phi_i)-\int x\Phi\log(X/x)dx$.

| k in inverse Mpc | Hot | Retuned | Entropy release |
|---:|---:|---:|---:|
| 500 | .9834 | .9777 | .9899 |
| 1500 | .8267 | .7773 | .8888 |
| 3000 | .4757 | .3914 | .6124 |

The ratios are relative to the cold test species. The .1115 difference at 1500 exceeds the frozen .01 threshold. Step refinement changes ratios by less than .000023. The expansion, fluid metric, instantaneous bath matching, absent neutrino anisotropic stress and absent relic feedback limit physical accuracy. This is an earlier epoch with different seeds from LAW-0102. These numbers cannot be substituted for its late half-amplitude scales or observed power. [Integrator](radiation.py) · [All modes](radiation.csv) · [Checks](radiation.log)
