# From collision rates to structure and nuclei

## What is shared

Gravity couples to energy throughout. This branch uses an ordinary flat Friedmann background with a fitted residual vacuum density. No laboratory-cell area scale is transferred to a cosmological volume. The inherited hot preparation and the quantum-wall experiment are separate limits. No conversion of wall energy into a cosmological fluid has been derived.

Use [the inherited inputs](benchmark.json) and [LAW-0101 production model](https://github.com/prabhatg/no-time-physics/blob/ca2e1ce1d2678eda83e4c0b5fb78168e19bb1047/campaign/agent-a/studies/LAW-0101/transfers.md). The scalar portal $\lambda H^\dagger H\sum s_i^2/2$ for 80 real gauge singlets preserves the SM gauge group. Real neutral scalars introduce no chiral gauge anomaly. The extra decaying component is an effective neutral stress tensor, with no new gauge representation or microscopic decay operator specified. There is no check of a complete ultraviolet spectrum. Neither a scalar condensate nor a choice of electroweak thermal free energy derives the charged flavor profiles.

Keep $\lambda=5.3641184\times10^{-11}$ from the older 40 GeV calibration and $m=\sqrt{\lambda/2}\,v=1.27514$ MeV. [Thermal evolution](thermal.py) recomputes the 500 to 2 GeV radial crossover, decays and symmetric contact source. 2,048 cooling intervals and 224 momentum nodes give physical density .25527273 versus .25527287 at half the cooling resolution and 144 nodes. The adopted target .1200 ± .0012 is the [Planck 2018 base ΛCDM fit](https://arxiv.org/pdf/1807.06209#page=40). This is a conditional calibration, not a likelihood analysis for the new histories. See also [freeze-in](https://arxiv.org/abs/1908.05491) and [early matter contributions](https://arxiv.org/abs/1909.01457).

## Two ways to reduce the density

In the dilute, light-daughter approximation, number scales as λ² and mass as √λ. Refit λ by raising the target-to-hot ratio to power 2/5. The competing hypothesis preserves λ and the number per comoving volume but dilutes the yield through entropy production. This requires both an initial pressureless density and a rate, so costs more than the refit.

Use $P=\pi^2 T^4 g_p/90$ and $\rho=TP'-P$ with derivative in T. In GeV, $g_p$ starts at 10.75 and adds three steps of heights 7,47.5,21 proportional to $1/[1+(T_i/T)^4]$ at .065,.16,.5 normalized at 2. This models cooling through confinement with a smooth assumed bath. The join preserves the tabulated yield and q=p/T. The entropy convention differs by .097% at the join. It is not a lattice QCD equation of state. With $z=\ln a$ and $\Gamma=H_{\rm rad}(T_D)$ solve

$$
\frac{dX}{dz}=-(3+\Gamma/H)X,\quad
\frac{d\rho}{dz}=-3(\rho+P)+\Gamma X/H,\quad
3M_P^2 H^2=\rho+X,\quad
\frac{d(sa^3)}{dz}=\frac{a^3\Gamma X}{HT}.
$$

Here X denotes energy density. Endpoint entropy and integrated source must agree to $2\times10^{-8}$ in initial entropy units. Fit $r=X/\rho$ at 2 GeV for each rate. At 30 MeV, r=.01759 gives D=2.12727. Thus the same early baryon asymmetry would also fall by a factor D in yield. Matching final baryons requires an increased initial asymmetry or later generation. Extrapolating X as pressureless before 2 GeV gives X/radiation below .00353 above 10 GeV in this case. The hot production calculation omits that correction and the small dilute relic stress. No decay into relics is allowed.

Below 2 GeV include a sensitivity calculation with a Maxwell-Boltzmann bath. For each charged lepton and quark through bottom, use the contact cross section per matching color
$\sigma=N\lambda^2m_f^2\beta_f\beta_s/(64\pi m_h^4)$
with $\beta_i=\sqrt{\max(0,1-4m_i^2/E^2)}$. Use $N_c T^6/(2\pi^4)$ times the integral of $y^4 K_1(y)\beta_f^2\sigma(yT)$ in $y=E/T$, including two daughters. Suppress quarks below .16 GeV. The extra yield is about $10^{-7}$ of the main one and about $2\times10^{-8}$ with no quarks. We omit both tails in the fit. This test lacks hadronic form factors, gluon reactions and matched thermal screening.

## A prediction beyond the fit

Each shell carries today's momentum $p_0=2q a_{\rm start}$ GeV and normalized number weight w. Initial perturbations are a common isotropic fractional density seed at 2 GeV. Travel per shell is $\int v\,da/(a^2 H)$ with the actual early history and then flat radiation, matter and constant energy, in Mpc. The late Hubble unit is 67.4 km/s/Mpc, radiation .0000418 and baryons .0224 in physical density units. The 2 MeV match neglects changes in effective radiation degrees during electron annihilation in this travel estimate. Travel before the seed is excluded.

After $a_i=10^{-5}$ retain gravitational feedback of the nonrelativistic particles on their own density. Let $E=H/H_0$, $S=\int_{a_i}^a da/(a^3 E)$, $b_i=cp_{0i}/(H_0m)$ and $R_i$ the earlier travel. The linearized Vlasov equation with the Poisson source gives a free-streaming propagator for each direction. Angular integration gives $j_0(x)=\sin(x)/x$. Integration by parts of the momentum derivative of the distribution supplies the lag in

$$
\delta(a)=\sum_i w_i j_0(k(R_i+b_i S))
+\int_{a_i}^a \frac{3\Omega_s\,d\ln a'}{2a'E(a')}
(S-S')\sum_i w_i j_0(kb_i(S-S'))\delta(a').
$$

Compare [collisionless memory](https://arxiv.org/abs/0807.0622). Radiation and baryons contribute only to the background. A second implementation advances complex amplitudes along 64 angular directions with a running force integral. It recovers .5 to within $5.1\times10^{-7}$ at the three tested roots. Doubling time resolution moves distances and roots by less than .000004 fractionally. Both use the same momentum bins. Neither contains the primordial radiation driving, interactions, baryon perturbations or pre-production dynamics required for a data-ready matter power spectrum.

| Case | Mass MeV | D | Travel Mpc | Free half point | With gravity |
|---|---:|---:|---:|---:|---:|
| Excess retained | 1.275 | 1 | .001202 | 1605 | 1821 |
| Refit portal | 1.096 | 1 | .001435 | 1344 | 1522 |
| Entropy release | 1.275 | 2.127 | .000986 | 1957 | 2209 |

Half points are inverse Mpc at a=.01 for amplitude divided by its zero-mode limit. They are not half-power scales. Varying the decay temperature from 15 to 60 MeV gives 2206–2210 after refitting r. Varying only the target by its quoted one-sigma interval gives 2203–2214 at 30 MeV. These conditional ranges neglect correlated portal calibration and thermal systematics. [Calculations](relic.py) · [Results](cosmos.csv) · [Bath](bath.csv) · [Spectra](distribution.csv) · [Transfer](response.csv) · [Independent angular check](transport.log)

## Nuclear check and failure

The initial $1.5T_{\rm MeV}^5$ relaxation ansatz gives .29578 helium mass fraction in both matched cases. It fails against the [PRIMAT calculation](https://arxiv.org/abs/1801.08023) of .24709 ± .00017. In the [follow-up](weak.py) integrate the six forward and reverse weak rates. With Q=1.29333 MeV use phase space $E_e p_e E_\nu^2\,dE_e$ times initial occupancies and final blocking for beta decay, neutrino capture and positron capture, and their inverses. Neutrino energies are $Q-E_e,E_e-Q,E_e+Q$ on the respective domains. Normalize to vacuum lifetime 879.4 s. Evolve $dX_n/dt=\lambda_{pn}(1-X_n)-\lambda_{np} X_n$ from 10 MeV. Use instantaneous neutrino decoupling at 2 MeV, massive ideal electron entropy and $T_\nu\propto1/a$ thereafter. Residual X after that transition is negligible in the tested cases.

The [result](weak.csv) at capture temperature .075 MeV is $2X_n=.2477455$ in both matched cases. Detailed balance errors are below $4\times10^{-12}$. Moving capture to .07 or .08 changes this to .2376 or .2565. This uncertainty dominates the comparison. The calculation lacks a nuclear network, neutrino transport, finite-nucleon and radiative corrections. It cannot establish agreement at PRIMAT precision or choose between the two scenarios.

## A flavor obstruction independent of the thermal fits

Take the squared mass matrices of the two [LAW-0099 minima](https://github.com/prabhatg/no-time-physics/blob/ca2e1ce1d2678eda83e4c0b5fb78168e19bb1047/campaign/agent-a/studies/LAW-0099/profiles.log) after subtracting their smallest eigenvalue. The eigenvalues are $(0,a,b)$ in eV². A common scaling preserves a/b, here .04748 or .55637. Both exceed the [NuFIT IC19 normal ordering](https://arxiv.org/pdf/2410.05380#page=8) upper ratio .0000805/.002463. Their electron fractions .76793 and .0000508 also miss [.02023,.02376].

A positive Hermitian rank-one addition leaves a direction in the bottom two-dimensional eigenspace unchanged in quadratic form. The new minimum is thus at most a and the new maximum at least b. Likewise a negative update leaves the maximum at least a and the minimum at most zero. Either sign gives total spread at least $\min(a,b-a)$, here .05146 or 1.13224, versus the allowed maximum .002606. A diagonal rank-two shift in the mass basis can fit both gaps by construction while leaving the wrong mixing unchanged. This is a minimal rank result for gaps only. It does not exclude rank-one changes to a Dirac matrix before squaring, combined rescaling and deformation, other profile minima or a changed charged-lepton basis.
