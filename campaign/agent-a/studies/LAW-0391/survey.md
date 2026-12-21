# A compensated expansion history on DESI DR2

[Preregistration](https://github.com/prabhatg/no-time-physics/commit/fb10307a4b272350b785544623ff383a610a6012) · [Main calculation](survey.py) · [All tag values](survey.log) · [Alternative implementation](alternate.log) · [Arb enclosures](enclose.log)

**The main power forecast failed.** I predicted over 80% detection power at the two nominal ceilings. The rank-11 test gives **34.33%**. Constant Λ leads the two-rate prior by **1.85 to 1**, short of the frozen 10 to 1 criterion. The experiment has little power at the baryon ceiling alone. None of these results is evidence for nonzero diffusion.

## Inputs, signs and units

Use [DESI DR2 BAO](https://arxiv.org/abs/2503.14738) with its public [Gaussian release](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). [contrast.py](contrast.py) checks the original blob IDs of the [13 means](desi_mean.txt) and [covariance](desi_cov.txt). Prior observations and 0390 results were known. This analysis is a frozen reanalysis. Compare [other recent diffusion fits](https://arxiv.org/abs/2608.15950) with different parameterizations, calibrations and joint data. No priority claim for a DESI test of diffusion.

Use a flat late interval $0\le z\le2.33$, $\Omega_{\rm rest}=.315$ and $H_0=67.4$ km/s/Mpc, drawn from the [Planck 2018 reference](https://arxiv.org/abs/1807.06209), without a Planck likelihood. Fix $\Omega_b=.049$ and a single effective massive relic $.05$ eV with $\Omega_\nu=.05/(93.14h^2)$, $h=.674$. The latter is an illustrative thermal number normalization. Remaining matter is inert. All baryons are treated as independent hydrogen-mass particles. Constant abundance, cold excess initialized at the highest tag, late activation and uniform species coupling are hypotheses. Units use $1$ Mpc $=3.0856775814913673\times10^{19}$ km and $\hbar=6.582119569\times10^{-25}$ GeV s. Then $H_0=1.437722663\times10^{-42}$ GeV.

[Kaloper and Mattingly](https://arxiv.org/pdf/astro-ph/0607485), discussion before Eq. 13 and Eq. 21, quote an order $10^{-44}$ GeV³ hydrogen comparison and estimate $10^{-61}$ GeV³ for relic neutrinos heavier than about .01 eV. These are approximate, history-sensitive heating arguments. They are neither confidence contours nor a joint population model. The published neutrino argument uses hot-matter constraints and a longer thermal history. We freeze the values as a **stress box**, not a physically viable 95% region. There is no model-independent maximum without a mass law, activation epoch and populations.

Define $q_i=3\Omega_i k_i/(m_i^2H_0)$ and $Q=\sum q_i$. At the ceilings $q_b=.001161408$ and $q_\nu=.098632515$. The injected energies over one present Hubble time before redshifting are .022239 GeV per .938272 GeV baryon and 4.1733 eV per .05 eV relic. The first is close to B's rounded .0198. The second exceeds the rest energy by a factor **83.47**. Using cold dust for the added energy would be inconsistent. The nominal baryon injection *today* divided by the reference vacuum per Hubble time is .0016955. Integrating back to z=2.33 weights much denser matter.

With $E_0^2=.315(1+z)^3+.685$, a first-order check is
$$\frac{\lambda(z)-\lambda(0)}{\rho_{\rm crit,0}}
=Q\int_0^z\frac{(1+u)^2}{E_0(u)}du
=\frac{2Q}{3(.315)}[E_0(z)-1].$$
The unperturbed reference gives .009005 and .773752 at the far tag **divided by .685** for baryons and both respectively. Positive differences into the past mean decreasing Λ forward.

## Dynamics and competing hypotheses

Set $x=\log a,\ A=1/3.33,\ Y_i=a^3(\rho_i-\rho_{{\rm rest},i})/\rho_{\rm crit,0},\ V=\lambda/\rho_{\rm crit,0}$ and $E=H/H_0$. From [the current](current.md) and redshift work,
$$Y_i'=q_i/E-g_i(Y_i),\quad V'=-Qa^{-3}/E,\qquad
E^2=(.315+\sum Y_i)a^{-3}+V.$$
Set $Y_i(\log A)=0,\ E(0)=1$. The initial homogeneous V is set by this boundary condition, not predicted. The present V is $.685-\sum Y_i(0)$. For kinetic energy K per particle,
$$r_i=g_i/Y_i=3P_i/\rho_{{\rm kin},i}=1+\frac{m_i\langle K/(m_i+K)\rangle}{\langle K\rangle}.$$
Thus $1\le r_i\le1+1/(1+Y_i/\Omega_i)\le2$ by concavity. The primary forecast uses the middle upper envelope (equal energy within a species). It is an explicit moment closure. The exact kinetic distribution can be broader. We repeat with r=1 and r=2, and bound power without the equal-energy assumption below.

The cooling rival has a comoving pressureless internal excitation store at rest in the CMB frame, $Y'=-Q/E,\ V'=Qa^{-3}/E$, ending with $Y=0,V=.685$. This idealized energy loss is limited by the initial store. It uses no negative diffusion coefficient and makes no claim of ordinary cold particles spontaneously cooling below rest. The cooling prior is uniform between zero and the summed nominal ceiling solely to compare scales. It is not the Perez–Sudarsky model. Constant Λ has Q=0. The pure stochastic model is exactly [0390](../LAW-0390/cosmos.md) with a different dust-cone initialization at a=.25, fixed geometric amplitude one, no additive constant and failures retained. It is replayed as a phenomenological comparator without a stress completion.

## A check on the maximum, survival and numerical integration

For heating let $U=E^2-E_0^2$. Adding both equations cancels Q and gives
$$U(x)=\int_x^0 e^{-3t}\sum_i(3Y_i(t)+g_i(Y_i(t)))\,dt\ge0.$$
For a proposed nonnegative U solve Y forward and apply this formula backward. All three specified closures have $1\le g_i'\le2$. By variation of constants, changes in the forcing are propagated with damping between $e^{-2(t-v)}$ and $e^{-(t-v)}$. For two inputs, changes of $1/E$ are bounded by $|\delta U|/(2E_0^3)$ and $1/E_0\le e^{3v/2}/\sqrt{.315}$. Thus the map has sup norm difference at most
$$B(\|\delta q\|_1+.1\|\delta U\|_\infty/2),\quad
B=\frac{2}{\sqrt{.315}}\left[\frac{A^{-3/2}-1}{1.5}-\frac{A^{5/2}(A^{-4}-1)}4\right]<6.70.$$
Here B is $5\int_{\log A}^0e^{-3t}\int_{\log A}^t e^{v-t}e^{1.5v}/\sqrt{.315}\,dv\,dt$. This is a contraction with unique solution, $U\le BQ$. Since $Q<.1$, for each rate $Q\|\partial_jU\|_\infty/2<.504$. Hence $\partial_j(Q/E)>0$ at all tags. Also
$$\partial_j\sum_iY_i(0)\ \ge\ \int_{\log A}^0 (e^{2v}-.504e^v)\,dv/E(v)>0.$$
For the last sign, $1/E$ increases in a, so average a under $da/E$ is at least $(1+A)/2$. Therefore both ΔV and ΔV/V(today) are maximized at the upper corner for these closures. Positive solutions follow from inward forcing at Y=0. Since $\sum Y_i(0)\le Q(1-A)$, V today and earlier remain positive. For cooling $U=\int_x^0 3e^{-3t}Y(t)dt\ge0$, so V stays above $.685-.1\int_0^{2.33}(1+z)^2/E_0\,dz>.15$. No deterministic survivors are selected away anywhere in the priors.

[survey.py](survey.py) uses integrated Legendre interpolation per tag with integrating factors and iteration to $4\,10^{-13}$ absolute change in U. [alternate.py](alternate.py) shoots for today's normalization using the conservation ODE and adaptive DOP853, eliminating the two data null directions in the inverse covariance metric. The independent code uses a squared prior coordinate with its Jacobian. At 24 and 48 prior nodes per coordinate the main log scores agree to the printed precision, and the independent solution agrees within $10^{-6}$.

[enclose.py](enclose.py) uses 160-bit Arb. On 512 cells per tag interval initialize every U box to $[0,BQ]$. For each log step h every Y within it is between $Y_{\rm left}e^{-2h}$ and $Y_{\rm left}+qh$. Enclose r there. Propagate the old value by $\exp(-rh)$ and bound the integrated source by $qh/E$ times $[e^{-2h},1]$ using the entire E box. Sweep backward with the U integral using interval rectangles and enclose every internal value between the two edges. Each sweep contains the true trajectory by induction. Nine sweeps suffice for the reported widths, independent of a numerical convergence test. Output endpoints are rounded outwards in millionths. For the primary maximum, ΔV/.685 lies in **[.751417,.752888]** and ΔV/V(today) in **[.806905,.808563]**. Baryons alone give [.008993,.009011] relative to the reference.

For any solution at the corner obeying the kinetic inequality above, the final free-r=2 run (code for the Jensen interval) gives [.750912,.753259] relative to .685. [power.py](power.py) integrates the **difference** in inverse expansion rates using $-U/[EE_0(E+E_0)]$ over those boxes, with complex ball quadrature for reference distances. It upper-bounds the full Mahalanobis norm after calibration by taking a single admissible null scale shift. The projected 11-direction norm cannot exceed the full one. The resulting bound is **2.056** on the shift and **.660** on power for either rank at that corner. This calculation covers the supplied cold start and kinetic class. It does not prove the exact kinetic likelihood, a maximum power over unknown initial states, or coverage for the empirical limits.

## Measured likelihood and power

For six anisotropic bins let $x_i=\log(1+z_i),M_i=D_M/r_d,Y_i^{\rm obs}=(1+z_i)D_H/r_d$. The 36 contrasts are the six $x_iY_i^{\rm obs}-M_i$ and both endpoint comparisons of $M_j-M_i$ to $(x_j-x_i)Y^{\rm obs}$ for all pairs. The common coasting vector and unused isotropic entry are null. Whiten the row space of the contrast matrix times the covariance Cholesky factor, retaining rank 11, then test all 13 separately. The latter includes $D_V=(zD_M^2D_H)^{1/3}$. Use normalized Gaussian observations with the same covariance for each model. Whitened model f uses $D_M H_0/c=\int dz/E$ and $D_H H_0/c=1/E$. Integrate $K=c/(H_0r_d)$ uniformly on [22,38], with h fixed in the heating conversion. This treats the physical sound horizon as a nuisance.

For whitened data y, $t=\|f\|$ and $b=f\cdot y/t^2$, integrate the scale by multiplying the peak likelihood $\exp(-\|y-bf\|^2/2)$ by $\sqrt{2\pi}[\Phi((38-b)t)-\Phi((22-b)t)]/(16t)$. Independent unit uniform priors on both heating fractions, or one uniform fraction on each restricted ray, are integrated once. This is the parameter penalty. No extra information criterion. The Gaussian normalization cancels within rank. Constant scores are .001518684219 and .0000109613441.

Model | New integrated rates | Rank 11 evidence / constant | Full evidence / constant | Primary endpoint power
---|---:|---:|---:|---:
Constant Λ | 0 | 1 | 1 | .050 size
Hydrogen only | 1 | .99332 | .99747 | .05177
Relic only | 1 | .54573 | .63087 | .33831
Independent heating | 2 | .54045 | .62436 | .34335
Common k | 1 | .54573 | .63087 | .33831
Common k/m² | 1 | .99316 | .99740 | .05181
Cooling bath | 1 | .17550 | .05050 | .97205
Fixed stochastic, all | 0 plus histories | ≤.001504 | ≤.004371 | different test
Fixed stochastic, survivors | same | ≤.01480 | ≤.04302 | different test

The first seven rows are identical before and after survival conditioning. The last two are one-sided 95% Monte Carlo upper bounds from [the replay](volume.log). Only 106,538 of 1,048,576 survive. Effective sample size 1.54 prevents precision ranking of stochastic means. The constant model beats the cooling prior by 5.70 to 1 primary and 19.8 to 1 secondary. The secondary comparison does not change the frozen decision. Endpoint cooling and prior-average cooling are different hypotheses. The low- and high-pressure heating stress ratios are .53941 and .50594 primary. There is no strong DESI-only selection among the deterministic models on the primary test.

For a fixed alternative let $d=30(f-f_0)$ and discard its projection along the constant shape $f_0$. Under the Gaussian model the one-sided matched-filter power is $\Phi(\|d_\perp\|-1.644854)$ at size .05. This is optimistic because the alternative direction is known. At both caps the norms are 1.2415 and 1.8599, giving .34335 and .58512. Even the endpoint likelihood ratio of .1894 at rank 11 is distinct from the integrated .54045. The baryon forecast passed and the joint forecast failed. The closeness in geometry despite a large integrated vacuum shift comes partly from energy moving into matter and partly from calibration freedom.

## History to reproduce

Entries are $[V(z)-V(0)]/.685$. The last column is $1+w_{\rm eff}=Q(1+z)^3/(3EV)$ for the interacting vacuum viewed as separately conserved. The stress itself always has p=−λ.

z | Baryon | Both | Both, 1+w_eff
---:|---:|---:|---:
0 | 0 | 0 | .05215
.295 | .000610 | .05177 | .08966
.510 | .001185 | .09981 | .11813
.706 | .001793 | .15032 | .15348
.934 | .002588 | .21628 | .17144
1.321 | .004124 | .34386 | .21412
1.484 | .004835 | .40287 | .23023
2.330 | .009002 | .75215 | .29793

At the upper corner V today is .637856 and the decline over the interval is **80.77% of today's value**, or 75.22% of the constant reference. The present kinetic energy per relic is 39.56 times its rest energy. That large population is a warning about using the old ceiling independently of cosmology. No perturbation, gas-temperature, nucleosynthesis, structure or CMB fit has accepted that endpoint. With common k/m², the baryon cap dominates and ΔV/.685 is .009219. With an early start the integral can be much larger. The [Leo T recast](transfer.md) further restricts independent local hydrogen heating under additional assumptions.
