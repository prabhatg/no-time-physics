# Can an opposite pair hold itself together?

## The global rotation branch

Take two equal-amplitude complex components $S_\pm=F e^{\pm i\varphi}/2$. Assume a locking energy suppresses amplitude differences and their common phase. On this manifold the kinetic term has metric $dF^2+F^2d\varphi^2$. With signature $(-+++)$ and $\hbar=c=1$ take

$$
\mathcal L=-\frac12(\partial F)^2-\frac12 F^2(\partial\varphi)^2-V(F),\qquad
V=\frac{\mu^2 F^2}{2}\left[1+b(1-F^2/v^2)^2\right],\qquad b>0.
$$

The relative shift is global. The local law in a spatial discretization uses positive differences of neighboring complex amplitudes. An angular edge energy $-J_{ij}F_iF_j\cos(\varphi_i-\varphi_j)$ exerts equal opposite torques. With the matching diagonal and radial terms its long-wave action can take the form above. The graph, gradient coefficient, locks and smooth Lorentzian limit are supplied. A uniform charge density was an input to [0455](../LAW-0455/model.md). Here we hold the **total** relative charge fixed. Its continuity equation is $\nabla_\alpha(F^2\nabla^\alpha\varphi)=0$. A pure positive quartic still spreads. The new negative quartic and stabilizing sextic correspond to attraction and saturation. Symmetry permits both signs. Opposite rotations alone do not choose the well.

The free quantum has $m_0^2=\mu^2(1+b)$. The minimum of $2V/F^2$ away from the vacuum is $\mu^2$ at $F=v$. This is [Coleman's Q-ball condition](https://doi.org/10.1016/0550-3213(85)90286-X), a known mechanism for finite charged droplets. Energy below $m_0 Q$ forbids decay into that many free quanta in this charge sector. It does not imply stability against every fission mode, coupling to lighter species or tunneling.

## What selects a number?

At bulk coexistence $\varphi=\mu t$, $V'=\mu^2v$ and $p=0$. The radial restoring coefficient is $K=V''(v)-\mu^2=4b\mu^2$. Linearizing the radius and angle gives
$(q^2+K-\omega^2)(q^2-\omega^2)-4\mu^2\omega^2=0$.
From it $c_s^2=b/(1+b)$, radial gap squared $\Delta^2=K+4\mu^2$ and static susceptibility $\chi_F=d\ln F/d\ln\mu_{\rm loc}=2\mu^2/K$.

**New selection hypothesis.** Require an adiabatic infinitesimal compression of the zero-pressure interior to carry zero incremental stress trace, $\delta\rho-3\delta p=0$. The resting condensate itself has a nonzero trace. This is a specific dynamical assumption, stronger than conservation. It fixes

$$
b=\tfrac12,\quad c_s^2=\tfrac13,\quad \chi_F=1,\quad
\Delta=\sqrt6\mu=2m_0,\quad \lim_{Q\to\infty}\frac{E}{m_0 Q}=\sqrt{2/3}.
$$

The latter two use the sextic ansatz. They are not particle mass ratios. For example changing the coefficient to $b=1$ still conserves charge and energy but changes the ratio to $1/\sqrt2$. In a slowly varying supported lapse $\mu_{\rm loc}=\omega/N$, so a separate fermion mass phase $\theta=-\ln(F/v)$ has $\delta\theta=\delta\ln N$ to first order in the large, unloaded interior. This supplies the **magnitude of the bulk response** once that phase law is assumed. It does not derive its sign, the logarithm, the field providing support or the phase of a whole particle.

## Finite profiles and energy

Write $f=F/v$, $r=\mu r_{\rm phys}$, $w=\omega/\mu$, $\epsilon=(w^2-1)/b$. The boundary value problem is

$$
f''+\frac2r f'=b f[(1-f^2)(1-3f^2)-\epsilon],\qquad f'(0)=0,\qquad f(\infty)=0 .
$$

Over $0<\epsilon<1$ the core can favor a nonzero field and the exterior decays. Use dimensionless $Q=\int wf^2d^3r$ and $E=G+V_{\rm int}+T$, with $G$ the integrated gradient energy and $T=wQ/2$. Restore $Q_{\rm phys}=v^2Q/\mu^2$ and $E_{\rm phys}=v^2E/\mu$. At fixed charge the dilation energy is $aG+a^3 V_{\rm int}+T/a^3$. It is stationary at $G+3(V_{\rm int}-T)=0$ and its second derivative is $6V_{\rm int}+12T>0$. Consequently $E-wQ=2G/3$. The integrated spatial stress trace vanishes on this localized solution. The wall is essential for that balance. Its energy gravitates too.

|Frequency parameter|Charge|Energy per charge in units of μ|Radius at half central density in units of 1/μ|Below free threshold?|
|---:|---:|---:|---:|---|
|0.08|25960.47|1.03043|17.938|Yes|
|0.15|4325.24|1.05729|9.616|Yes|
|0.30|651.62|1.11333|4.763|Yes|
|0.50|179.39|1.17907|2.764|Yes|
|0.70|87.40|1.22509|1.999|No|
|0.85|69.44|1.23844|1.921|No|
|0.92|74.80|1.23601|2.220|No|

[Solver](lump.py) and [outputs](lump.log). Two domain sizes, 401 and 801 seed points, tolerances $10^{-6}$ and $10^{-8}$ and Simpson quadrature on 16,001 points agree to relative $2\times10^{-6}$. Virial residual divided by energy is below $10^{-6}$. A seed diagnostic that required $f(0)>0.65$ incorrectly rejected the diffuse last solution. The final test requires a nontrivial, nonnegative, monotone profile and direct residual checks. The turn in charge warns against extrapolating stability to the thick branch. The finite example at 0.30 is 9.10% below threshold. No mass unit, quantized charge, half-integer spin or observed particle label has been derived.

**A stronger rival.** Multiply the squared well term by $1+c x(1-x)^2$, $x=F^2/v^2$. At $c=4$ it preserves $m_0$, the coexistence state, the linear spectrum and all the bulk numbers above. For the planar wall, $\sigma_0=\int_0^v dF\sqrt{2V-\mu^2F^2}=\mu v^2\sqrt b/4$ for $c=0$. The ratio $\sigma_c/\sigma_0=2\int_0^1(1-x)\sqrt{1+cx(1-x)^2}\,dx$ is 1.18079 at $c=4$. The leading large-droplet radius is $2\sigma/\Delta p$ with $\Delta p\simeq\mu^2 v^2 b\epsilon/2$. Test the wall independently of the linear clock and radius calibration.

## The surface cancels the apparent spin signal

Separate the rotating charge coordinate $\varphi$ from the radial conversion angle $\theta$. If fermions instead read $\pm\varphi$ directly, a stationary rotor supplies a temporal derivative, with zero static spatial gradient in its rest frame. A unit lapse slope then needs another coupling. The radial logarithm is singular in empty space. Use it only inside the lump or smooth it there and specify the vacuum completion.

In a static, weak supported patch with lapse $N({\bf x})$ and flat spatial metric, the proper conserved charge density is $j=\omega F^2/N$. Suppose a polarized probe follows that density with a constant spin axis, constant axial projection and negligible backreaction. Weight **energy at the reference clock** by $N$. The static axial Hamiltonian is proportional to $-\boldsymbol\sigma\cdot\nabla\theta/2$. Its complete first-order numerator is proportional to

$$
\int N j\,\nabla\ln F\,d^3x=\frac{\omega}{2}\int\nabla F^2\,d^3x=0.
$$

This is a surface identity even for an asymmetric distorted profile. It extends to any smooth $\theta(F)$ with a finite primitive of $F^2\theta'(F)$ at the boundary. If the same radial field changes the probe mass or the measurement selects part of the volume, the weights must be recomputed. On a curved spatial slice the corresponding integration by parts also differentiates the transported spin axis. Tides, support and currents may matter. Neither a spin texture nor a global spin connection was derived from this scalar droplet.

For comparison take a probe density proportional to $N^{a-1}F^2$. Integration by parts gives an effective coefficient $k=a/4$ for an elementary positive-sign phase in a weak uniform acceleration, with local $\mathbf g=-c^2\nabla\ln N$. Thus charge weighting gives 0, amplitude weighting gives 1/4, and one additional power of the lapse gives 1/2. [Direct summation](phase.py) checks all three including the edge. [Lean](Work.lean) proves the weight identity and the telescoping sum. The [laboratory spin benchmark](experiment.md) tests the separately imposed gradient, not a forced signal of the bound object.

## Gravity, time and distance

With an added Einstein action $M^2R/2$ the conserved scalar stress sources the two tensor modes. To leading weak-field order a localized stationary profile with balanced stresses has exterior potential $-GE_{\rm phys}/(c^2r_{\rm phys})$ in SI. Total energy includes rotation, gradients and binding. For a charged lump losing charge, the escaping field carries energy and momentum. There is no need for a second mass-like weight. This assumes universal metric coupling of any probe, wall and support. Strong gravity needs coupled Einstein–scalar solutions. The branch computed above neglects it, requiring $2GE_{\rm phys}/(c^4R)\ll1$. The characteristic gravitational binding radius for a weak self-gravitating free quantum scales as $\hbar^2/(Gm^3)$ from gradient versus gravitational energy. For sub-Planck masses that is much larger than the reduced Compton length. Boson stars are a distinct many-body route.

* **Time.** The product invariant under common rephasing, $S_-^*S_+$ reports $2\varphi$. Between two small bulk radial maxima it advances $2/\sqrt6$ cycles at the chosen point. Boundary modes and charge leakage shift that reading. A charge eigenstate lacks a visible one-point phase. A wave packet, a partner or a two-time correlation and cycle counting are resources. A sign reversal of both velocities leaves energy unchanged. No arrow or clock in seconds follows.
* **Distance.** Compare the tail $f(r)\propto e^{-\sqrt{1+b-w^2}r}/r$ between probes. It measures a separation in penetration lengths with the radial geometric factor included. A round-trip pulse through a large core gives a separate low-frequency sound ruler. For small droplets the long-wave bulk approximation fails. Rescaling the inverse mass and every length together leaves dimensionless readings invariant. The continuum action assumes spatial derivatives and causal order.
* **Mass versus trapping.** The equations admit a finite self-bound charge distribution in three dimensions. They provide neither color confinement nor the linear energy of a separated pair of charges. That question has its own [flux test](flux.md).
