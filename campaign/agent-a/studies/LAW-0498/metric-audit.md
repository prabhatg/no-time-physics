# Independent mathematical audit · When does a momentum impulse make a clock?

I read the [gate](gate.md) and examined the ideal quantum sensitivity, the effect of mixing, and an inverse-dispersion test. The oscillator extrema and the ring test are exploratory. [Checks](metriccheck.py) · [output](metriccheck.log).

## What the conversion requires

Use symmetric logarithmic derivative quantum Fisher information (QFI). In an eigenbasis of a state with probabilities $p_i$, for a generator G in the unitary $\exp(-isG/\hbar)$ the information per squared unit of s is

$$
F(\rho,G)=\frac{2}{\hbar^2}\sum_{i,j:p_i+p_j>0}\frac{(p_i-p_j)^2}{p_i+p_j}|G_{ij}|^2 .
$$

This is the conventional [quantum statistical distance](https://doi.org/10.1103/PhysRevLett.72.3439) normalization. See also [Kwon et al.](https://physics.snu.ac.kr/hjeong/pdf/2019/HKwon2019.pdf) on quadrature metrology and conversion to phase sensing.

For $U_q=\exp(iqX/\hbar)$ and canonical kinetic energy, $U_q^\dagger H U_q=H+qP/m+q^2/(2m)$. Stationarity kills all contributions from H in the above seminorm, including cross terms. The constant term drops out as well. Thus $F_T=F(U_q\rho U_q^\dagger,H)=(q/m)^2 F_X$ with $F_X=F(\rho,P)$. This reasoning requires the boost identity on the actual domain, finite information and observation of the complete state. The zero-drift assumption is needed for the stated mean work. Position interactions with other bodies are allowed. Tracing them out can lower the accessible information. For example, a translation-invariant pair bound in relative position can have a uniform one-body marginal.

If an equal and opposite kick is applied to a finite reference, the generator becomes $q(P/m-P_R/M)$ with constant $q^2/(2\mu)$, where $\mu^{-1}=m^{-1}+M^{-1}$. Apply the same theorem with relative momentum $\mu(P/m-P_R/M)$ and reduced mass. Ignoring a moving reference can give an apparent mass discrepancy. Direction and impulse require calibration. To read time without an external clock one still needs a start and a second distinguishable reference event.

## Exact extremes at fixed oscillator energy

For one nondegenerate harmonic mode, the stationary state is diagonal in the number basis. Let $p_n$ denote its weights, $R=2\bar n+1$, $K=\hbar\omega R/4$. The momentum matrix connects neighbors with squared magnitude $m\hbar\omega(n+1)/2$. Hence

$$
A=\frac{\hbar F_X}{2m\omega}
=\sum_{n\ge0}(n+1)\frac{(p_n-p_{n+1})^2}{p_n+p_{n+1}},
\qquad
\frac{1}{R}\le A\le R,\qquad
\frac{\hbar^2 F_T}{16 E_R K}=\frac{A}{R}.
$$

Omit pairs with zero denominator. The sum of $(n+1)(p_n-p_{n+1})$ telescopes to 1 and the corresponding sum with a plus sign equals R. Cauchy gives the lower endpoint. Equality forces a constant neighboring probability ratio and hence the thermal geometric law. The upper endpoint follows term by term with equality exactly when no two adjacent levels are occupied. A Fock state attains it. So does a mixture of level zero and a high enough integer level at least two, adjusting the weights to match any prescribed mean. At $\bar n=1$ the thermal clock has only one ninth the timing QFI of a number-one state with the same K and recoil energy. The two differ in their spatial translation information. This compares arbitrary stationary states at fixed mean occupation. The upper endpoint here is not a claim about Gibbs states at fixed temperature.

## A finite-time test requiring no new fit

In oscillator units let $\alpha=iq/\sqrt{2m\hbar\omega}$ and let $\phi=\omega t$. At the comparison time, the pair of alternatives is the displaced initial state and its freely evolved version. Stationarity and the rotation of displacement under harmonic evolution make them displacements of the same state by $\alpha$ and $\alpha e^{-i\phi}$. Undo the first displacement on both and rotate the quadrature axes. Up to common transformations the states are the initial state and a displacement of size

$$
r=2|\alpha|\,|\sin(\phi/2)|.
$$

Every number-resolved probability must agree with a calibrated single-displacement scan at r, provided the detector and losses are unchanged. For a pure initial number n the return probability is $e^{-r^2}L_n(r^2)^2$. This follows from the diagonal matrix element of the normally ordered displacement. One can transfer the measured single-pulse frequency response instead of assuming ideal state preparation. For fixed number readout, classical phase FI follows by the chain rule $F_\phi=F_r|\alpha|^2\cos^2(\phi/2)$ away from singular points. In contrast the state QFI for phase is constant $4|\alpha|^2 A$. A poor readout near a turning point need not mean the clock information vanished. Nonharmonic dynamics, extra heating or a phase-dependent pulse envelope can spoil this transfer. Compare [Wolf et al.](https://doi.org/10.1038/s41467-019-10576-4).

## A stronger failure of the energy-only claim

Use an even free dispersion E and the two modes with momenta ±p on a ring. In that order take $\rho_c=(I+c\sigma_x)/2$, with $0\le c\le1$. Every state is stationary, has zero mean momentum, the same initial energy, and the same entire distribution of two-projective-energy work after the kick. The first energy measurement preserves degeneracy. The two outgoing energies occur with equal weights independent of c, merging into one line if degenerate. Yet

$$
\hbar^2 F_X=4c^2p^2,\qquad
\hbar^2 F_T=c^2[E(q+p)-E(q-p)]^2 .
$$

An analyzer recombining the two momenta after removal of the kick reads $P(+)=\{1+c\cos([E(q+p)-E(q-p)]t/\hbar+\theta)\}/2$ with adjustable phase θ. At quadrature this attains the timing information. An incoherent input gives no ticking signal despite identical energy histograms. A phase reference capable of mixing the two momentum states is a resource. An exact momentum measurement before recombination removes the off-diagonal term.

**Inverse test.** Assume $c>0$, and E continuous and even with global minimum at zero. If the conversion law holds for $q=p$ on a dense sweep of positive p, then $E(2p)-E(0)=2p^2/m$. The ground minimum selects the sign, forcing quadratic dispersion everywhere on the tested interval. A single finite ring only admits integer momentum harmonics for single-valued kicks. On that grid an extra energy depending on even versus odd index is invisible to this frequency difference because $q+p$ and $q-p$ have equal parity. Changing the circumference, or measuring the mean work for an odd step, can resolve the ambiguity. The continuum result requires a common dispersion across the sweeps.

As a control, $E(p)=\sqrt{m^2 c_0^4+p^2 c_0^2}$ at $p=q=mc_0$ predicts only $4/(1+\sqrt5)^2=0.381966$ of the quadratic timing information. This is an illustration with a relativistic dispersion and an ideal translated momentum state. A physical relativistic impulse could change spin or excite additional sectors. No new force follows.

The deterministic script checks 4,095 finite number distributions with rational arithmetic, 168 echoes by explicit Fock summation at two cutoffs, 225 analyzer derivatives and 3,240 parity-alias cases. No instrumental data or discovery probability enter these calculations.
