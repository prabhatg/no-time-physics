# What stress holds the selected order flat?

[Independent design](stressplan.md) · [Exact checks](stress.py) · [Output](stress.log) · [Prior spin coefficient](../LAW-0364/moment.md)

**Scope.** I received the thinning law and conformal proposal before the main numerical answers. I use a local two-derivative variational completion to attack its physical interpretation. It is an additional hypothesis. The statistic of a thinned process does not by itself require a metric field equation. The positive bound below assumes a healthy tensor sector, so it does not rehabilitate the negative induced coefficient.

## Variation, charge and energy

In signature −+++ take $h=e^{-2\tau}g$. For $\tau=\log a$ and $g=a^2\eta$, h is flat and the Poisson volume fraction is $e^{-4\tau}$ in four dimensions. A global reference below all a is needed when interpreting this as retention. Suppose the effective action depends only on h, matter and a one-form A, with the regularization and state also defined relative to h. In the physical g description define

$$
 \delta W=\int\sqrt{-g}\left(T^{\mu\nu}\delta g_{\mu\nu}/2+Q\,\delta\tau+J^\mu\delta A_\mu\right).
$$

At fixed g this gives $Q=-T^\mu{}_\mu$. All variations of the selected measure belong in W. For example, on a fixed domain at fixed g an independent Poisson sample of intensity measure $\lambda=e^{-4\tau}\rho\,dV_g$ gives

$$
 \delta E[B]=E[\delta B]-4 E\big[B\int\delta\tau(dN-d\lambda)\big].
$$

This follows by differentiating the count likelihood, including the empty-sample probability. For a constant perturbation and the indicator of zero points in a cell the derivative is $4\lambda_{\rm cell}\exp(-\lambda_{\rm cell})$, positive even though the indicator at fixed records has zero derivative. This derivative is a response of probabilities. It carries no normalization in joules. A learned mask requires the joint likelihood of the calibration and propagation streams.

On the matter equations, gauge and diffeomorphism invariance without anomalies give

$$
 \nabla_\mu J^\mu=0,\qquad
 \nabla_\mu T^\mu{}_\nu=F_{\nu\mu}J^\mu+Q\,\partial_\nu\tau .
$$

These follow by parts with compact support using $\mathcal L_\xi A_\mu=\xi^\nu F_{\nu\mu}+\partial_\mu(\xi\cdot A)$. A charged tagged subchannel need not be conserved by itself. The electromagnetic field cancels its force term when dynamical. The remaining scalar exchange requires the compensator equation or the stress of the apparatus that sets it. For a massive comoving dust particle of constant h-mass, $m_g=e^{-\tau}m_h$, a doubling of a halves its physical rest energy. Neutrality does not remove that transfer. A running strong scale or a regulator tied to g instead of h introduces explicit additional variation. No cancellation of trace anomalies is assumed.

A varying $\tau$ cannot be installed at zero cost by simply substituting a retarded estimator into an ordinary action. In two bins let $\tau_2=q_1$, $\tau_1=0$ and $Q_2=q_2$ with unit integration weights. The pullback contribution to the first variation is $q_2\delta q_1$, depending on a later record. More generally a proposed force $(0,q_1)$ has unequal mixed derivatives 0 and 1, so cannot be the gradient of a twice differentiable scalar on those two bins. This excludes only that single-history gradient. An apparatus evolving from initial data or a doubled history response can implement delayed propagation, with its own stress and noise. Ordinary local actions can also admit retarded solutions after imposing initial conditions.

## A clock test on exactly the same selected events

Take fixed comoving source and observer, an isolated sharp line of gap proportional to a mass, no peculiar velocities, no recoil and conserved conformal photon frequency. Compare $m_h=m_0 a^q$. A clock at rest in h accumulates $\Phi/m_0=\int a^q dt$ in conformal coordinates, and the receiving copy of that clock infers $1+z_{\rm line}=(a_o/a_e)^q$. The hypotheses agree at a=1. For $a=(1+t)^p$ on [0,1] they predict

|p|q|Full normalized phase|Round trip phase to t=1/2|$1+z_{\rm line}$ at t=1|
|---|---|---:|---:|---:|
|1 or 2|0|1|1/2|1|
|1|1|3/2|5/8|2|
|2|1|7/3|19/24|4|

The same optical echo has different phase-based range, half the round trip in local clock units. Constant physical g masses require q=1. This adds explicit $\tau$ dependence to the h matter action, modifying the first trace formula. A constant h-mass theory with no other calibration can mimic the line by changing the source frequency history, at the cost of a new function. Tests need a composition-controlled clock, detection efficiency and known comoving locations. The line table conditions on ideal successful transfers. Time and distance standards here are supplied, and an equal-record fundamental metric remains possible.

## Flat-background obstruction

For a homogeneous compensator with prescribed $\tau=\log a$ consider

$$
 S=\int\sqrt{-h}\left[\tfrac12 F(\tau)R_h-\tfrac12 K(\tau)(\partial\tau)^2_h-V(\tau)\right]+S_m[e^{2\tau}h,\psi].
$$

Here F is the tensor coefficient, unrelated to the gauge field strength above. The ordinary sector has q=1. Its h density and pressure are $\rho_m,p_m$, and $P=\rho_m+p_m$. Primes denote coordinate t derivatives. In exactly flat h the energy and null projections respectively impose

$$
 0=\rho_m+\tfrac12 K\tau'^2+V,\qquad
 0=P+K\tau'^2+F'' .
$$

In fact the nonminimal source is $\nabla_\mu\nabla_\nu F-h_{\mu\nu}\Box F$, with vanishing 00 component in this ansatz. Ordinary continuity reads $\rho_m'=(\rho_m-3p_m)\tau'$. For constant F and nonnegative K, positive P is impossible. Neither a vacuum term nor a tuned V can repair the null equation. If h is only a statistical coordinate system, no such requirement applies.

Rewriting an induced Einstein term for h in g gives, up to a boundary,

$$
 \sqrt{-h}\,R_h \simeq \sqrt{-g}\,e^{-2\tau}\big[R_g+6(\partial\tau)^2_g\big].
$$

Hence in this completion the sign of the tensor kinetic term cannot change through scalar flattening alone. In the local isotropic setting a scalar has no linear mixing with transverse traceless tensor modes. A new curvature coefficient, shear-dependent sampling, other carriers or nonlocal stress would require a new computation. Under the [0364 spin prescription](../LAW-0364/moment.md) the negative or zero sign therefore survives. The following test deliberately **grants** positive F independently.

## A conditional endpoint inequality

Set $x=1+t$, $a=x^p$, p=1 or 2. Use the initial tensor coefficient and conformal span as units. Fix $F(0)=1$, $F'(0)=2p$ along the history, so that $F/a^2$ starts at one with zero slope. Prescribe $P=2p(p+1)x^{2p-2}$, the enthalpy in h for a flat ordinary GR radiation or dust solution in these units. This is a separate calibration. Require $F>0$ and

$$
 Z=K+\frac{3F_\tau^2}{2F}\ \ge rF,\qquad r\ge 0.
$$

The scalar kinetic coefficient after the Einstein frame transformation $h_E=Fh$ is $Z/F$. Vanishing is a degenerate case. With $y=F^{-1/2}$ the flat null equation becomes

$$
 2y''=(P+Z\tau'^2)y^3.
$$

The solution at Z=0 with the same initial conditions is $b=x^{-p}$. For $d=y-b$ one obtains $d''=c(t)d+Z\tau'^2 y^3/2$ with $c=P(y^2+yb+b^2)/2\ge0$ and zero initial d and slope. Iterating the twice-integrated equation on the compact interval gives a convergent nonnegative series for regular coefficients. Thus $d\ge0$. In particular $d''\ge rp^2x^{-p-2}/2$. A second integration gives

$$
 \left.\frac{F}{a^2}\right|_{t=1}\le (1+c_p r)^{-2},\qquad
 c_p=\frac{2^p p^2}{2}\int_0^1(1-t)(1+t)^{-p-2}dt .
$$

|Host|$c_p$|Upper bound at r=.1|Necessary upper cap on r to keep at least .99|
|---|---:|---:|---:|
|Radiation|1/4|1600/1681|.020152|
|Dust|5/3|36/49|.003023|

Endpoint equality with the reference one requires Z=0 along the whole smooth trajectory since $\tau'$ never vanishes. With $F=a^2$, $K=-6F$ and V=0 this is precisely a rewrite of the supplied GR solution. A new propagating scalar is absent there. The table constrains a **lower floor** on kinetic fraction, not its instantaneous maximum. The measured target would be the tensor kinetic scale relative to massive matter, not necessarily a Cavendish constant. A scalar exchange force can affect the latter.

## Exact rival and scope

Remove the independent matter calibration. Set $F=a^2$, $K=(r-6)F$, $\rho_m=(1-f)3p^2 x^{2p-2}$ with $f=rp/[2(p+1)]$ and ordinary equation of state $p_m/\rho_m=(2-p)/(3p)$. Choose $V=r/4$ for p=1 or $V=2r e^\tau$ for p=2. For small positive r the ordinary density remains positive and $Z=rF$. The two metric equations, continuity and scalar equation

$$
 -K\tau''-K_\tau\tau'^2/2 -V_\tau-\rho_m+3p_m=0
$$

hold identically. [Exact checks](stress.log) sample them at 33 rational times for each case and r=0,.1,1. At r=.1 the rival replaces 1/40 of the radiation or 1/30 of the dust with scalar energy, keeping all background phases and the entire tensor coefficient unchanged. It needs different potentials on the two hosts. It provides no single universal model of both. Independent ordinary abundances or perturbation growth would test the substitution. Unaccounted extra fluids or anisotropic stress require their own calibration.

[Catena, Pietroni and Scarabello](https://arxiv.org/abs/astro-ph/0604492) and [Cosmology in Minkowski space](https://arxiv.org/abs/2306.16868) explain the frame issue. [Esposito-Farèse and Polarski](https://arxiv.org/abs/gr-qc/0009034) use positivity in cosmological reconstruction. The explicit rival in g has an exponential potential, a known [scaling solution](https://arxiv.org/abs/gr-qc/9711068). The endpoint inequality here is a conditional application. No observation, novel scalar sector or priority claim follows.
