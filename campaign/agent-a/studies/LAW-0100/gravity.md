# Which part of the vacuum should gravity ignore?

## The change of principle

The predecessor model has a broken supersymmetric vacuum where the free bosonic and fermionic mass lists agree. [Spin and interaction tests](spectrum.md) show why that equality cannot force all responses to cancel. The proposed replacement is a shift symmetry of **normalized observables**. It allows gravity to respond to particles, gradients, changes of phase, binding and curvature. Only a uniform additive change of the microscopic energy zero is redundant.

The construction specializes the four-form approach of [Kaloper, Padilla, Stefanyszyn and Zahariade](https://arxiv.org/abs/1505.01492), with **linear** coefficient functions and explicit fixed boundary fluxes. See also [the original global proposal](https://arxiv.org/abs/1309.6562). We do not claim discovery of sequestering or assume that conclusions for other choices of functions carry over. Our tests connect this restricted choice to the earlier particle spectrum and to an explicit finite sum.

In four Lorentzian dimensions, signature $(-+++)$, take the action

$$
S=\int d^4x\sqrt{-g}\left[\frac K2 R-\Lambda+\mathcal L_m(g,\Psi)\right]
+\int\frac{\Lambda}{\mu^4}F_4+\int\frac{K}{M_*^2}\widehat F_4.
$$

Here $K$ denotes a gravitational coefficient with units of mass squared, unrelated to the Kähler potential. The two four-forms are field strengths of independent three-form potentials. Fix their integrated fluxes, conventionally denoted by $\Phi,\widehat\Phi$. Choose no K-dependent surface contribution in the variations below, for instance by admitting bulk variations with compact support and separately specifying the boundary data. Boundary completions with K-dependent terms can change the second integral condition. The cosmology uses the following bulk equations and integral conditions as a specified boundary problem. We do not derive a unique quantum boundary state.

Varying the three-forms makes both coefficients constant on a connected domain. Varying $\Lambda,K$ and the metric gives

$$
\mathcal V=\frac{\Phi}{\mu^4},\qquad
\int R\sqrt{-g}\,d^4x=-2\frac{\widehat\Phi}{M_*^2},\qquad
K G_{\mu\nu}=T_{\mu\nu}-\Lambda g_{\mu\nu}.
$$

With the spacetime volume average denoted by brackets, set $\Delta=K\langle R\rangle/4$. Taking the trace fixes

$$
\Lambda=\Delta+\frac14\langle T^\alpha{}_\alpha\rangle,\qquad
K G_{\mu\nu}=T_{\mu\nu}-\frac14\langle T^\alpha{}_\alpha\rangle g_{\mu\nu}-\Delta g_{\mu\nu}.
$$

The subtractions are spacetime constants, so covariant conservation is unchanged. K is measured as $M_P^2$. The selected $\Delta$ is a boundary input. A vacuum density shift $d$ gives $T_{\mu\nu}\to T_{\mu\nu}-d g_{\mu\nu}$ and $\Lambda\to\Lambda-d$. Every local metric equation is unchanged. If a source changes with time, its trace at an event need not equal the average. It still gravitates.

## A conditional quantum identity

For a matter action change $\mathcal L_m\to\mathcal L_m-d$, change the integration variable $\Lambda\to\Lambda-d$ in the shifted path sum. The bulk action is identical and the only remainder is $-d\Phi/\mu^4$. At fixed flux this is a common phase. For shift-invariant sources,

$$
Z_d[J]=e^{-i d\Phi/\mu^4} Z_0[J],\qquad
\frac{\partial}{\partial d}\log\frac{Z_d[J]}{Z_d[0]}=0 .
$$

This relation holds for arbitrary interactions under the stated change of variables. It assumes a translation-invariant measure and integration domain for Λ, no direct dependence of other terms on Λ, and a regulator respecting the identity. It is a statement about an **additive constant** in one theory. Changing a mass, a potential, K or a phase throughout the history need not be such a change. This distinction matters even if a term evaluates to a number on one solution.

A simple converse holds in a positive finite Euclidean ensemble. Write each action as $S_i+dV_i$. Then

$$
\partial_d\langle O\rangle=-\operatorname{Cov}(O,V),\qquad
\partial_d\langle V\rangle=-\operatorname{Var}(V).
$$

Every normalized observable is invariant for all d exactly when V is constant on the support. Relative action differences give the same condition for any nonzero real shift. This proof does not extend the positive variance claim to oscillatory Lorentzian sums. The common-phase sufficiency argument still holds there. Also, requiring $\sigma(x+t)-\sigma(x)$ independent of x for every t makes a differentiable flux coefficient affine. A quadratic flux coupling is a simple counterexample. Other ways to impose the constraint are not excluded.

## Exact finite sum with interactions

[Code](ensemble.py) · [Log](ensemble.log) · [Binned weights](weight.csv)

Use a periodic $2^4$ lattice with site scales $a_i=1+.1s_i$, $s_i=\pm1$, volume $\sum a_i^4$ and gradient action $.15J$ where J counts unequal positive bonds. Fix the measure on rescaled matter fields. With covariant shifts $U_\nu$ in a doublet, set

$$
D_s=8+.7^2 a^2-\sum_\nu (U_\nu+U_\nu^\dagger),\qquad
D_f=4+.45a-\tfrac12\sum_\nu[(1-\gamma_\nu)U_\nu+(1+\gamma_\nu)U_\nu^\dagger].
$$

Integrating a complex scalar doublet and two vectorlike Dirac doublets gives weights $e^{-.15J-dV}|\det D_f|^2/\det D_s$. The fermions have an additional antiperiodic temporal phase. The fixed SU(2) links have Pauli axes X,Y,Z,X and angles .31,.47,.53,.67. They do not commute. The boundary test adds a total U(1) phase $\pi/2$ across the first periodic dimension. Matter and site geometry interact through the mass terms. This statistical model has no dynamical gauge integral or Einstein spin connection. J is a gradient proxy. It is not a lattice definition of integrated Ricci curvature.

Periodic translations reduce 65,536 assignments to 4,336 representatives with exact multiplicities. Gauge transformations and translated operators agree in sampled checks. Direct eigenvalue products reproduce the determinant logs within $3\times10^{-13}$. The checks use fixed configurations. No Monte Carlo estimate is involved.

| Ensemble | Configurations | Mean V at d=−.5 | At d=0 | At d=.5 | Variance at zero |
|---|---:|---:|---:|---:|---:|
| Free | 65,536 | 20.6565 | 18.7479 | 16.1481 | 4.7275 |
| Soft volume penalty | 65,536 | 18.7522 | 17.7066 | 16.6329 | 2.1328 |
| Eight upper sites | 12,870 | 16.9616 | 16.9616 | 16.9616 | 0 |
| Also J=16 | 8 | 16.9616 | 16.9616 | 16.9616 | 0 |

The soft penalty is $.1(n_+-8)^2$. Finite differences reproduce the susceptibility within $2.6\times10^{-8}$. Under both exact constraints the scalar mass-squared perturbation +.25 changes free energy by +1.24980. The twist changes it by −5.57022. Both survive a common density shift unchanged. Eight configurations are a severe restriction, so we also tested the volume constraint alone. The raw free energy shifts by $dV$ in both fixed cases.

## Boundary calculation in an expanding universe

[Solver](flux.py) · [Inputs and assumptions](boundary.md) · [All 16 solutions](boundary.csv) · [Proper-time check](flux.log) · [Smooth transition tests](sensitivity.log)

Take a spatially flat FLRW cell. The unit coordinate cell has physical volume $H_{\rm ref}^{-3}$ at $a=1$. Use $H_{\rm ref}=67.4$ km/s/Mpc as a unit, $M_P=2.435\times10^{18}$ GeV and $\rho_{\rm ref}=3M_P^2 H_{\rm ref}^2$. Refer energies to this density. Use the actual redshifting [production shells](shells.csv) for the portal component, baryon dust and radiation. The dimensionless constant after removing uniform offsets is l. For the specified matter history excluding this constant, put $j=\rho-3P$, $E=H/H_{\rm ref}=\sqrt{\rho+l}$ and integrate

$$
V=\int_{a_i}^{A}\frac{a^2}{E}da,\qquad
C=l+\frac{1}{4V}\int_{a_i}^{A}\frac{a^2 j}{E}da,\qquad C=\frac{\langle R\rangle}{12H_{\rm ref}^2}.
$$

Solve for A and l at fixed V,C, requiring the expanding branch. Proper duration is $\int da/(aE)$ and comoving null range $\int da/(a^2 E)$ in reference units. Starting $a_i=10^{-8}$ is after production. The initial radiation and baryon densities are supplied using [Planck 2018 benchmarks](https://arxiv.org/abs/1807.06209) and standard radiation scaling. These are finite cell histories, without measured fluxes. The end is determined by the boundary conditions and need not be today.

| V | C | Preparation | l | End A | Duration | Null range |
|---:|---:|---|---:|---:|---:|---:|
| .25 | 0 | 40 GeV | −.33963 | .84745 | 1.08345 | 3.45293 |
| .25 | 1 | 40 GeV | .70814 | .98354 | .93109 | 3.16315 |
| .25 | 2 | 40 GeV | 1.73403 | 1.06370 | .84847 | 3.00470 |
| .25 | 1 | 40 GeV plus transition | .70637 | .98804 | .90311 | 3.06712 |
| .25 | 1 | 10 GeV | .92921 | .93116 | 1.42502 | 6.24679 |
| .25 | 1 | 80 GeV | .58038 | 1.00783 | .81689 | 2.59995 |

The largest change at doubled quadrature resolution is below $3\times10^{-14}$. A proper-time ODE reproduces the central integrals within $5.3\times10^{-12}$. Offsets ±10 and the full reference electroweak shift of $-3.23\times10^{54}$ give a common effective density at fixed fluxes. The 120-digit substitution checks the trace identity after solving the boundary problem. The precision is arithmetic, with no physical inference of a correspondingly precise cancellation. With the Einstein constant held fixed the same negative shift would preclude expansion to that endpoint. If the Einstein constant can be chosen anew for each entire history, the local equations coincide exactly. No local measurement in a single history discriminates the prescriptions without independent boundary information.

The source test releases 10 reference units at $a=.2$ into radiation. The energy is continuous and j drops by 40. This synthetic event is unrelated to the early electroweak transition. Replacing the sudden release by a remaining fraction $1/[1+(a/.2)^n]$ gives durations .89518, .90123 and .90265 for n=8,16,32. The radiation receives the redshifted loss of vacuum energy. An incomplete beta integral and an independent sum over release times agree to .000055 or better. The initial vacuum fraction affects both expansion and the selected constant.

## Why the problem remains open

- At exactly fixed volume a constant multiplies every amplitude by the same factor. In a two-sector Euclidean illustration with equal initial weights, an absolute probability change of .01 requires $|d\,\delta V|=\log(51/49)$. For the chosen Hubble cell and electroweak density this corresponds to a fractional separation of only $5.76\times10^{-177}$. This is a sensitivity illustration for positive weights, not an observational limit on flux fluctuations.
- A flux coefficient $\sigma(\Lambda)=\Lambda+.005\Lambda^2$ in the scaled example would require a different flux after an offset. At V=.25 the required value moves from .24824 to .27561 for offset +10.
- A local coefficient-dependent contribution $U(K)=m^6/K$ changes the integrated K equation by $2U'(K)$. At fixed K the dimensionless average curvature changes by $-m^6/(6K^2H_{\rm ref}^2)$. Unit coefficient and m=125.2 GeV give $-8.83\times10^{21}$. This is an allowed illustrative term, with no calculation of its coefficient. It tests a different operator from a constant shift. A change in K, a counterterm or a further constraint would require an explanation.
- Neither the boundary fluxes, the observed acceleration, nor the absence of other operators follows from the identity. The path sum is exact in the stated regulated sense. A consistent quantum gravitational measure, global boundary conditions and their radiative stability remain unestablished.
