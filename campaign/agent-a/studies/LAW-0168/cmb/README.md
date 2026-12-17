# Does local energy compensation remove the angular signal?

**VERIFIED conditional result.** Zero initial density contrast in the combined vacuum plus recipient does not in general cancel the pressure contrast. A conserved, shear-free transfer model gives a **nonzero late integrated Sachs–Wolfe (ISW) floor**, even if the source is identically zero through recombination. The following test is independent of the primary CMB proxy. [Forecast](protocol.md) · [first-arrival extension](addition.md) · [arithmetic](test.py) · [enclosures](test.log).

**CONDITIONAL approximations.** Use a flat, dust-dominated Einstein–de Sitter (EdS) propagator with $x=\eta/\eta_0,\ a=x^2,\ H_0\eta_0=2$, dimensionless comoving position in units of $\eta_0$ and $K=k\eta_0$. The physical rate uses this reference H₀. Linearize the gravitational effect of the new source. Take either receiving dust, or test dark radiation that is a tightly coupled fluid with negligible shear and small pre-existing background. For the latter keep the source perturbation, neglect feedback terms of order background radiation fraction times potential, and require small velocities and perturbations in that bath. This can be controlled in the hierarchy of a weak source below a subdominant bath. The screen omits background acceleration, early radiation corrections, scattering after transparency, wall stress and any extra momentum transfer. It does not approximate these with a quantified error on the actual ΛCDM background. A vacuum pressure step into a cold empty sector can violate the fluid assumptions. In particular the large b cases below are formal extrapolations.

## From the transfer current to CMB multipoles

**VERIFIED linear equations under these assumptions.** Write V for vacuum density perturbation in present critical units. Use $\nabla_\mu T^{\mu}{}_{\nu,\rm rec}=\partial_\nu V$ in the same units, with no independently adjustable velocity source. At a jump the receiving density changes by −ΔV and the combined density is continuous. A spatially varying V also exerts a force. For radiation let $r=\delta\rho_{\rm rec}/\rho_{c0}, R=x^8 r$ and P the divergence of its comoving momentum density in the same rescaling. Primes here are x derivatives. In Fourier space,
$$
R'=-P-x^8V',\qquad P'=K^2(R/3-x^8V).
$$
The trace equation in Newtonian gauge gives
$$
\Phi''+6\Phi'/x=6x^4 p,\qquad
p=\begin{cases}-V&\text{dust},\\ -V+r/3&\text{radiation}.\end{cases}
$$
The EdS term $2\mathcal H'+\mathcal H^2$ vanishes. The receiving pressure jump is −ΔV/3 in the radiation case. See [Ma and Bertschinger Eq. 23](https://arxiv.org/pdf/astro-ph/9506072). For induced perturbations use zero initial data before onset and no correlation with the primordial sky. With $\omega=K/\sqrt3$,
$$
R(x)=-\int^x_0 u^8\cos[\omega(x-u)]dV(u)
+3\omega\int^x_0u^8 V(u)\sin[\omega(x-u)]du .
$$
The transfer operator for a Fourier source V is
$$
\Phi'(x)=6x^{-6}\int_0^x t^{10}p(t)dt,\qquad
{\cal T}_\ell[V]=2\int_0^1 \Phi'(x)j_\ell[K(1-x)]dx .
$$
This is the transparent late line-of-sight contribution from $\Phi'+\Psi'$ with equal potentials, following [Seljak and Zaldarriaga, Eq. 12](https://arxiv.org/pdf/astro-ph/9603033). The observer monopole and dipole do not set the quadrupole. In the Fourier convention with measure $d^3K/(2\pi)^3$, an initial profile V multiplying a random coefficient of power P contributes $C_\ell=(2/\pi)\int K^2 P|{\cal T}_\ell[V]|^2dK$. Independent seed times add powers. A purely spatially constant rival produces no $\ell\ge2$ perturbation.

## The first-arrival amplitude is not a free angular spectrum

**VERIFIED covariance.** In each of N independent sectors draw a Poisson process of nucleations at rate $H_0^4$ per physical four-volume, after $s_*=1/\sqrt{1100}$. Its intensity is $16s^8 ds\,d^3y$. A seed at s converts a ball of radius $v(x-s)$ at x with $0<v\le1$. The dimensionless total gap b is shared equally. The arrival probability is $1-e^{-I(x)}$, where
$$
I(x)=16(4\pi/3)v^3\int_{s_*}^x s^8(x-s)^3 ds\le I_* v^3x^{12},\quad I_*=\frac{64\pi}{3}B(9,4)<.034.
$$
If J is the intensity of the two past regions' intersection, the centered first-hit indicators have covariance $e^{-I_1-I_2}(e^J-1)$ by the Poisson void law. Multiply this by $qb^2/N$ for the observable nonconstant part with local variance fraction q. A coherent independent component can have the same one-point time statistics. J is a Gram kernel of region indicators, so each positive power of J is positive semidefinite by the Schur product theorem. Retaining J alone **lower bounds the power after any linear transfer**, with all overlap attenuation retained. This avoids applying a dilute, additive shot law as an exact first-hit model.

**VERIFIED angular floor.** For the J term the Fourier profile of one ball, stripping $4\pi v^3/3$, is
$$
V_s(x)=e^{-I(x)}(x-s)^3 W(Kv(x-s)),\quad W(u)=3j_1(u)/u,\quad x\ge s .
$$
Set it to zero earlier. The overall sign of the step drops from its power. For $s\ge1/4$, $z=K(1-s)\le3$, this profile is nonnegative and nondecreasing. Indeed its unattenuated log derivative is $3\,{\rm sinc}(u)/[(x-s)W(u)]>.41$, compared with $I'\le12 I_*<.41$. The radiation term cannot cancel the pressure in this band. In the first integral for R, $\cos(\omega(x-u))\ge-.17$ bounds the positive contribution to $r/V_s$ by .17. In the second, $\sin y\le y$, $(u/x)^8\le1$ and $t=(u-s)/(x-s)$ give a bound
$$
K^2(x-s)^2e^{.034}\int_0^1 (1-t)t^3\,W(Ut)/W(U)\,dt\le9(1.04)/10,\quad U=Kv(x-s).
$$
The last integral is at most .1 by Taylor bounds on $W$ over [0,3]. Thus $p\le-.63V_s$ for radiation, and $p=-V_s$ for dust. With $j_2\ge0$ on this band, only one sign contributes. These inequalities concern individual Fourier profiles in the first covariance term, without assuming monotone realizations at each Fourier mode.

**VERIFIED rational quadrature.** Write $\delta=1-s,\ y=(x-s)/\delta$. Without the attenuation the dust transfer magnitude is $\delta^5G$ with
$$
G=12\int_0^1dy\,j_2(z(1-y))\int_0^y dr\,r^3W(vzr)\frac{(s+\delta r)^{10}}{(s+\delta y)^6}.
$$
Use odd Taylor cutoffs m,n=3 in the alternating series for W and $j_2$ as nonnegative lower bounds, and retain orders 0…22 in $(1-\delta(1-y))^{-6}$. The positive remainder lowers G when omitted. The script expands the numerator and integrates monomials using integer beta integrals. For the first-hit test with v=1, $Q_2^2=5C_2/(4\pi)$ obeys
$$
Q_2^2\ \ge\ \frac{qb^2}N\frac{640}{9}(.966\,c_p)^2
\int_0^3 z^2dz\int_{1/4}^1 s^8\delta^7 G^2ds,\qquad
c_p=1\ \text{or}\ .63 .
$$
The factor $640/9$ is $5\cdot16(4\pi/3)^2/(2\pi^2)$. The attenuation bound uses $e^{-I}\ge1-I$. Weighted Cauchy gives a lower estimate for the inner integral using the squared weighted integral of G divided by the weight integral. Truncating the binomial at 8 gives a slightly weaker certificate.

**VERIFIED burst control.** For one additive Poisson burst at s without first-hit attenuation, use present point rms σ including any homogeneous component. The induced $Q_2^2/(q\sigma^2)$ has floor $(10/3\pi)v^3\delta^4 c_p^2\int_{2\delta}^{4\delta} z^2G^2 dz$. This normalization uses a *single* ball volume for the variance at a point. Conservative lower coefficients for $Q_2/(\sigma\sqrt q)$ are

| s | v | Dust | Radiation |
|---|---:|---:|---:|
| .25 | 1 | .001589 | .001001 |
| .50 | 1 | .000433 | .000273 |
| .25 | .5 | .000713 | .000449 |
| .50 | .5 | .000167 | .000105 |

At the $10^{-5}$ rms benchmark the first radiation case requires $q\le(10^{-5}/(.001001\,\sigma))^2$. For σ=1 this is below .00010, but for .01 this single band barely challenges full locality. The burst and continuous-rate probabilities differ.

## An all-band upper bound

**VERIFIED transfer bound.** Radiation pressure appears to amplify high K. Integrate by parts first in the source time and then in the retarded sine integral. The endpoint contributions exactly cancel the instantaneous vacuum term, leaving
$$
\int_0^x t^{10}p(t)dt=\frac13\int_0^x u^7V(u)
\left[-4u x^2\cos[\omega(x-u)]
+8\int_u^x(t^2+ut)\cos[\omega(t-u)]dt\right]du.
$$
Cosine is an $L^2$ Fourier contraction. If the rms of the local source V at x is bounded by $Sx^d$ for $d\ge0$, apply the triangle inequality in mean square, including the final line-of-sight phases of unit modulus. The resulting sky rms bounds including all multipoles are S times
$$
G_{\rm dust}=\frac{12}{(11+d)(6+d)},\qquad
G_{\rm rad}=\frac4{6+d}\left(\frac4{9+d}+\frac8{11+d}\left[\frac1{8+d}+\frac1{9+d}\right]\right).
$$
For first arrival take $d=6,\ S=|b|\sqrt{q I_*/N}$ by Bernoulli variance. This step includes all overlaps and wave numbers. It requires finite variance. Ideal white point noise without a finite smoothing scale need not satisfy that premise.

**CONDITIONAL JPS comparison.** For a homogeneous mean current the intrinsic nonmonopole transfer is zero. If an integrable inhomogeneous completion creates the same compensated radiation perturbation, the bound for d=0 is $0.411S$. For example the [separate JPS shot estimate](../jps/audit.log) on its stated comoving cube gives historical normalized rms below $0.722\times2.16\,10^{-29}$. If this bounds the *late* rms source at each epoch in the same smoothed channel with zero induced initial data, the corresponding late ISW rms is below $6.42\,10^{-30}$. This is not a bound on unsmoothed modes, primary anisotropy, density-correlated heating, or a non-integrable current. A nonconserved stochastic matter model needs a consistent momentum equation before assigning that transfer.

## Decision

**VERIFIED within this linear screen.** The inequalities yield
$$
L |b|\sqrt{q/N}\le Q_2\le\sigma_{\rm ISW}\le U |b|\sqrt{q/N}.
$$

| Receiver | L rounded down | U rounded up |
|---|---:|---:|
| Dust | .0001717088 | .0108224 |
| Radiation | .0001081765 | .0203393 |

**CONDITIONAL gate.** With the $10^{-5}$ rms budget and q=1, b=.69991,N=1 exceeds the budget even in the quadrupole lower bound for both receivers. This large amplitude is outside guaranteed weak-response control. In the radiation case the necessary locality ceiling is .01745, and q below $4.93\times10^{-7}$ suffices for the late ISW bound under the stated linear assumptions. N=4096 at that b remains inconclusive. At b=.0069991, N=1 is inconclusive but N=4096 passes this sufficient test. At b=.0000069991 either N passes. A full stochastic likelihood, low-multipole cosmic variance, primary fluctuations, correlations, recipient transport and a realistic late background remain **UNRESOLVED**. A sufficient bound on the test does not establish cosmological viability.

**VERIFIED spatial implication.** At nonzero first-hit intensity the symmetric difference of nearby regions controls the probability of differing first-hit indicators to first order, multiplied by the common survival factor $e^{-I}$. In the infinitesimal angular/radial variance ratio these factors cancel. At speed v a fixed comoving transverse separation samples unit-speed overlap at separation divided by v, whereas a radial pair on a photon ray has separation h and time lag h. For $v\le1$ the lagged overlap result in [LAW-0167](../../LAW-0167/local/README.md) therefore gives, for purely local sources,
$$
\frac{2S_\theta}{S_z}=\frac{2}{1+v^2}F,\qquad F=HD_M/c .
$$
If a fraction $1-q$ of point variance is a homogeneous process with the same *fixed-site* temporal law, it adds just the fixed-site radial cusp, yielding $2S_\theta/S_z=2qF/[q(1+v^2)+2v(1-q)]$. This reduces to qF at v=1. The absolute fluctuations fall as $N^{-1/2}$ and transverse variance as q/N. A common process is an additional physical assumption. The density contrast is not a direct map of the metric, photons or clocks. Finite windows can erase the cusp.

**CONDITIONAL comparison with literature.** [Barrow Eq. 6](https://arxiv.org/pdf/gr-qc/0612128) estimates an order $10^{-5}$ horizon-amplitude ceiling assuming active local fluctuations at last scattering. [Zuntz §§III–V](https://arxiv.org/pdf/0711.2904) uses a visibility-weighted potential, neglecting ISW in that estimate, and reports approximate $10^{-6},10^{-7}$ bounds with zero velocity and zero shear respectively. The earlier $q\le1.22\,10^{-7}$ at γ=.01 is a different, unit-transfer proxy for an already active recombination source. Delayed conversion has zero new heat at onset and can evade that particular primary gate. Here the late ISW term is tested separately. The paper parameters cannot simply be assigned to a gap b or a late Poisson intensity.

**VERIFIED replay.** Run bash replay.sh with Python 3.12 and z3-solver 4.15.4. The Bessel bounds are alternating power series on [0,3] and π uses Machin's formula. The log uses integer endpoints divided by the indicated scale. Z3 checks 11 cleared inequalities and identities, including the profile monotonicity, cosine and pressure bounds. The physical transfer, first covariance inequality and stochastic assumptions are analytical. No Boltzmann likelihood was run.
