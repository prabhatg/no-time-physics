# Where does the support energy go?

[LAW-0104](https://github.com/prabhatg/no-time-physics/blob/6b5820f10a162cfc5bc8f61093688412593b6c77/campaign/agent-a/studies/LAW-0104/physics.md) found that a stable dust remnant as small as a few parts in $10^8$ of the initial excitation could exhaust the cold density budget. Its example shell had four times the excitation energy in support. Here the proposed repair is to let that support decay as well. The central issue is whether a complete energy account still permits the original thermal history.

## Model of release and return

Use natural units, a flat homogeneous expanding background, the inherited 2 GeV start and 2 MeV matching surface, and no new fit. The reference initial excitation is $r=0.017586596206280933$ times the bath energy. The decay rate $\Gamma=H_{\rm rad}(30\ {\rm MeV})$ is chosen. X denotes the total pressureless source, including any extra support, with stress given by a dilute population of bound lumps. Space-filling walls would have a different equation of state. Support and excitation have identical rates and channels. The dimensionless total $X_0/(r\rho_{b,0})$ is one or five.

For physical densities, bath b, free invisible radiation d and visible massless packets $P_j$, set $\alpha_j=10\Gamma/[1+(p_j/E_0)^2]$. The return rate is $\beta=b_r\Gamma$. Linear deposition weights $w_j$ sum to one in log comoving momentum and inject at physical momentum $E_0$. The weights change as the scale factor a increases. The new mechanism stores energy in flight before absorption or return.

$$\dot X+3HX=-\Gamma X+\beta\sum_jP_j,$$
$$\dot P_j+4HP_j=f\Gamma X w_j-(\alpha_j+\beta)P_j,$$
$$\dot\rho_b+3H(\rho_b+p_b)=\sum_j\alpha_jP_j,\qquad
\dot\rho_d+4H\rho_d=(1-f)\Gamma X.$$

Take $3M_P^2H^2=\rho_{\rm tot}$. Transport uses the thermal equation of state in [relic.py](relic.py), $p_j\propto1/a$, and the same energy sources for entropy and the expansion. The return term is incoherent reabsorption by the emitting population. It assumes isotropy and zero mean momentum. It does not resolve a reflected wave, a finite wall trajectory, or the recoil distribution. These rates are independent of the laboratory Hamiltonian.

[Plasma integration](plasma.py) evolves comoving energies with independent integrated checks of $T\,d(sa^3)/dt=a^3\sum_j\alpha_jP_j$ and $d(a^4\rho_{\rm tot})/d\log a=a^4(\rho_{\rm tot}-3p_{\rm tot})$. The latter includes work by the bath and pressureless component. The prompt control deposits visible power directly. The preexisting 1.27514 MeV portal distribution is a dilute tracer during release. Its inherited cold density 0.255273 is divided by the comoving entropy factor D. Extra species are quoted at matching in units $7\pi^2 T^4/120$. [Cases](cases.csv) · [Momentum snapshots](packets.csv) · [Dissolving history](cool_dissolve.csv)

| Branch | Initial total | f | Return rate / Γ | D | Extra species | Cold density $\Omega h^2$ |
|---|---:|---:|---:|---:|---:|---:|
| Prompt control | 1 | 1 | 0 | 2.12727 | 0 | 0.12000 |
| Delay | 1 | 1 | 0 | 2.11796 | 0 | 0.12053 |
| No return | 1 | .99 | 0 | 2.10788 | .03876 | .12110 |
| Base | 1 | .99 | 1 | 2.17952 | .04723 | .11712 |
| Dissolve extra support | 5 | .99 | 1 | 7.16406 | .06798 | .03563 |
| Repartition fixed total | 1 | .99 | 1 | 2.17952 | .04723 | .11712 |
| Half visible | 1 | .5 | 1 | 1.56300 | 3.24372 | .16332 |
| Half visible with support, no return | 5 | .5 | 0 | 4.29769 | 5.24240 | .05940 |

Here h in the density parameter is the reduced Hubble parameter. The prompt agreement with 0.12 is inherited calibration. The base branch also misses the inherited ±0.0012 density interval. Replacing 80% of initial excitation with equally decaying support at fixed total has identical dynamics by linearity. Adding four units and dissolving them over-dilutes the cold population. This rejects the specific additional-support mechanism under these inputs. Changing the rate, stress or original abundance is a different proposal.

The relative pressure-work error is below $10^{-11}$, residual source and packet energy below $2.4\times10^{-10}$ of the bath. Doubling from 12 to 24 bins per natural log changes D by at most 0.000147 and extra species by 0.000240. The adaptive scheme is not positivity preserving. The smallest saved-grid comoving bin in the diagnostics reaches $-6.93\times10^{-7}$ in initial bath units. Signed values enter the sums without clipping. The positive packet snapshot file is for visualization, excludes tiny or negative entries, and should not be used to reconstruct the budget. Use the solver and its min_bin diagnostic. Numerical errors are small relative to the support effect. The assumed opacities, bath history and source stress are larger uncertainties.

## Nuclear transfer

Above 2 MeV [weak conversion](rates.py) uses the new cooling and expansion history. Below it the model matches an electron, photon and decoupled neutrino bath, with extra radiation and the redshifted massive distribution. [Nuclear evolution](nuclei.py) uses n, p, D, tritium, helium-3, helium-4 and seven reversible channels. See the [rate reference](https://ntrs.nasa.gov/api/citations/19920015920/downloads/19920015920.pdf#page=42) and [stored network outputs](nuclei.csv). Early-fixed baryons imply $\eta_{\rm final}=6.1\times10^{-10}/D$. Fixing final baryons instead increases the initial requirement.

| Case | Helium mass fraction, early fixed | D/H, early fixed | Helium mass fraction, final fixed | D/H, final fixed |
|---|---:|---:|---:|---:|
| Base | .23508 | 0.00008941 | .24318 | 0.00002617 |
| Dissolve extra support | .21449 | 0.00062237 | .24345 | 0.00002624 |
| Half visible | .27365 | 0.00007544 | .27812 | 0.00003722 |

The late normalization conceals much of the deuterium change. Baryon drift is below $8\times10^{-14}$. The 48/96 rate and integration check is in [nuclei.log](nuclei.log). This reduced network already missed standard helium precision in the previous study. No new abundance likelihood or particle inference is justified. The previous flavor failure also stands. We did not introduce a new neutral mass operator simply to move the predicted eigenvalues.

## One perturbed metric

Earlier work treated the massive distribution in a prescribed fluid potential. [metric.py](metric.py) now includes both free radiation and all 224 massive momentum shells in the metric source, with a perfect radiation fluid and passive cold tracer. We transfer the computed entropy and invisible energy after release and assume adiabatic initial perturbations. Perturbations of the source itself, changes of relativistic degrees of freedom during horizon entry, baryon loading, photon diffusion and the late universe are omitted. The post-release radiation constants are extrapolated to the 2 MeV matching scale. The result is an idealized linear response.

Use conformal Newtonian scalar potentials with spatial perturbation $-2\Phi$ and time perturbation $2\Psi$ in the metric factors. See [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). Let $x=ka/(H_0\sqrt{\Omega_r})$ in units $c=1$, $r_i=\rho_i/\rho_r$, $E=\sqrt{1+\sum r_i}$, $v_i=q_i/\sqrt{q_i^2+a^2m^2}$ with comoving momenta after dilution, and $s_i=-d\log f_0/d\log q_i$. For radiation free fraction F, perfect-fluid dipole V, free moments Z and massive moments Y normalized by the distribution slope,

$$J=4[(1-F)V+FZ_1]+\sum_i r_i s_i v_iY_{i1},$$
$$\Phi-\Psi=\frac{12FZ_2+3\sum_i r_i s_i v_i^2Y_{i2}}{x^2},\qquad
\Phi'=\frac{3J}{2Ex^2}-\frac{\Psi}{x}.$$

The massive monopole evolves as $\Phi'-vY_1/E$, the dipole as $[v(Y_0-2Y_2)+\Psi/v]/(3E)$, with higher free-streaming recurrence and truncated final moment. The cold tracer obeys $\delta_c'=3\Phi'-u/E$, $u'=\Psi/E-u/x$. The independent scalar constraint is monitored. Compare radiation angular orders 56 and 80 and massive orders 24 and 40. The high calculation evolves 9,270 variables per mode.

| At 1,500 inverse Mpc | Free case peak slip | Cold at x=45, radiation fluid | Cold at x=45, free component | Massive / cold, free case |
|---|---:|---:|---:|---:|
| Base | .14854 | −30.0375 | −30.8832 | .98472 |
| Dissolve extra support | .14906 | −30.0355 | −30.8859 | .99304 |
| Half visible | .20331 | −30.0363 | −31.4203 | .98694 |

The fluid control sets F to zero while retaining massive anisotropic stress. The reference with no massive species also checks the analytic radiation potential. At 500 inverse Mpc that reference differs by $2.09\times10^{-5}$ or less with leading finite-start data. In the 18 reported runs the dimensionless scalar residual stays below $1.9\times10^{-5}$, and angular refinement changes integrated matter contrasts by less than $3.5\times10^{-6}$. The much larger effect of the free component survives. [Hierarchy comparisons](hierarchy.csv) · [Evolution](metric.csv)
