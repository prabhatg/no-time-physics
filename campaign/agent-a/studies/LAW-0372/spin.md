# Does a common scalar cone protect photons and Dirac matter?

[Forecast](spinplan.md) · [Rational evaluation](spin.py) · [Checks](spin.log)

The photon and Dirac logarithmic counterterms differ in this specified effective theory. I received the coupling and the question of spin dependence. I used the stress vertices below, then checked the parameter integral by a separate large-momentum calculation. These evaluations share the action and dimensional regulator. They do not constitute an independent measurement.

## Which quantity is calculated?

Use signature +−−−, c=ℏ=1, preferred unit vector u=(1,0,0,0), and a canonical real massless mediator χ. All free propagation cones coincide. Take

$$
 \mathcal L_{\rm int}=g\chi B,\qquad B=2T^{00}-T^\mu{}_\mu,
$$

with the minimal Hilbert stress of a free Dirac or Maxwell field. Work at order g² and zero electromagnetic interaction beyond the free photon sector. This choice keeps a preferred **vertex** even though the denominators are Lorentz invariant. It is an explicit off-shell model. Equality of a conserved-source response at tree level alone would not specify all virtual vertices.

Let p be the external four-momentum, E=p⁰, k the internal matter momentum, and p−k the scalar momentum. Write the 1PI insertion as iΠ and add Π to the inverse propagator. For a spin-independent fermion shell shift the relevant projection is $\tfrac12\operatorname{tr}[(\not p+m)\Pi]$. This follows from the spin average of $\bar u\Pi u$ with $\bar u\gamma^0u=2E$. For the photon contract with a real unit transverse polarization on each side, in the real field basis with free transverse inverse p². Strip $g^2/(16\pi^2\epsilon_{\rm UV})$ in $d=4-2\epsilon$. Denote the remaining coefficients by R. In both cases the unrenormalized shift of squared energy at fixed spatial momentum has the **opposite** sign to the additive inverse term.

## Dirac stress

The symmetric stress is the bidirectional derivative term $i\bar\psi(\gamma^\mu\overleftrightarrow{\partial}^{\nu}+\gamma^\nu\overleftrightarrow{\partial}^{\mu})\psi/4$ minus $\eta^{\mu\nu}\mathcal L_{D}$, where the free Dirac action uses a symmetric derivative. To leading order in ε the vertex apart from ig is

$$
 V_D=(E+k^0)\gamma^0+\tfrac12(\not p+\not k)-2m
     =(E+k^0)\gamma^0-m+\tfrac12(\not k-m)+\tfrac12(\not p-m).
$$

An external inverse vanishes in the on-shell projection. An internal inverse cancels the matter propagator and leaves a shifted massless tadpole with polynomial numerator. Such terms have no logarithmic residue here. Set $V=(E+k^0)\gamma^0-m$. Then

$$
 N_D=\tfrac12\operatorname{tr}[(\not p+m)V(\not k+m)V]
 =2[(2Ek^0-p\cdot k-m^2)(E+k^0)^2+m^2(p\cdot k+m^2)].
$$

Combine the two denominators, shift $k=xp+l$, and define $\Delta=(1-x)m^2-x(1-x)p^2$. In the logarithmic pole of the shifted integral, replace 1 by 1, odd powers of l by zero and $l^\mu l^\nu$ by $\eta^{\mu\nu}\Delta/2$. The last rule follows by tracing the tensor integral and writing $l^2=(l^2-\Delta)+\Delta$. On $p^2=m^2$, $\Delta=(1-x)^2m^2$. Thus

$$
 R_D=2\int_0^1\!dx\,\left[
 2x(1+x)^2 E^4+
 \big(-(1+x)^3+(1+2x)(1-x)^2\big)m^2E^2+
 (1+x)\left(1-\tfrac12(1-x)^2\right)m^4\right]
 =\frac{17}3 E^4-\frac{13}2 m^2 E^2+\frac{31}{12}m^4 .
$$

With $P=|\mathbf p|$ this is $7m^4/4+29m^2P^2/6+17P^4/3$. The lower orders allow mass and speed counterterms. A shift of mass or a constant rescaling of time alone cannot erase the fourth power at all momenta.

## Transverse photon and Ward check

At the pole order $B=\mathbf E_{\rm EM}^2+\mathbf B_{\rm EM}^2$. For $\mathbf e\cdot\mathbf p=0$, $|\mathbf e|=1$, write the vertex as $J_0 A^0+\mathbf J\cdot\mathbf A$ on the internal photon. Up to an overall sign,

$$
 J_0=-2E(\mathbf e\cdot\mathbf k),\qquad
 \mathbf J=2[(Ek^0+\mathbf p\cdot\mathbf k)\mathbf e-
 (\mathbf e\cdot\mathbf k)\mathbf p].
$$

The factor two counts the two photon fields. Replacing the internal field by k gives zero identically, so a longitudinal covariant gauge term drops before integration. An external pure gauge also gives zero by the field-strength form. With the internal Feynman propagator the numerator is

$$
 N_\gamma=\mathbf J^2-J_0^2
 =4[(2Ek^0-p\cdot k)^2-p^2(\mathbf e\cdot\mathbf k)^2].
$$

Extract the UV pole before taking $p^2\to0$. At that limit the tensor-average terms proportional to Δ drop out and the remaining expression is independent of polarization,

$$
 R_\gamma=16E^4\int_0^1 x^2dx=\frac{16}3 E^4 .
$$

Terms proportional to d−4 in the stress definition can affect finite parts, not this simple UV residue with IR regulated separately. For a free massless photon and a massless mediator, setting $p^2=0$ in a dimensionally regularized integral from the start produces a scaleless expression that mixes UV and IR. One can keep the external leg spacelike until extracting the local UV polynomial, then approach the free shell. Equivalently the evaluator isolates the large-loop radial logarithm with its lower radius kept positive. The on-shell value of a UV polynomial is not evidence of an isolated exact pole in a massless interacting theory.

## Difference, controls and scope

In the massless limit the difference of the parameter integrands is $[4x(1+x)^2-16x^2]E^4=4x(1-x)^2E^4$. It vanishes at both endpoints, is positive at every interior x and integrates to $E^4/3$. Thus matching the forward soft vertex alone misses this spin effect. The collinear substitution $k=xp$ reproduces this part because remaining tensor contractions contain $p^2$ or $m^2$. This is an integral for a counterterm. It is not a decay rate. The free configuration at exactly coincident cones is a threshold, where infrared prescriptions matter.

The [program](spin.py) instead takes scalar loop momentum l, matter momentum p−l and expands the matter denominator at large l on the free shell. If $N_r(l)$ is the homogeneous numerator of degree r, the angular coefficient of the radial logarithm is the sum of averages of $N_r(l)(2p\cdot l)^r/(l^2)^r$. The code uses explicit real Clifford matrices for the t,x,z plane. Axial symmetry permits rotating the loop transverse momentum into x. For the photon both polarizations yield the same on-shell numerator pointwise. Cubic interpolation with rational coefficients reconstructs r up to three. Isotropic tensor contraction gives denominators $4\cdot6\cdots(4+2r-2)$ with the signature signs restored and two transverse dimensions grouped into a radius. All six full and reduced fermion cases agree, as do both polarizations at three energies.

A linear χ interaction has no elementary seagull. Local two-χ terms from a metric completion give scaleless massless one-propagator tadpoles in flat dimensional regularization under the same assumptions. Other degrees of freedom, different vertices, or nontrivial constraints require a fresh calculation. Power divergences and finite matching terms are not fixed. Species-specific dimension-six Wilson coefficients can be adjusted at a reference scale. With these interactions alone the logarithmic direction splits, even when the matter and mediator speeds initially agree. Translating the split into an observable requires the other interactions, matching, and an infrared-safe measurement. In particular the loop calculation does not automatically imply a log of E in a measured dispersion.

[Burgess et al.](https://arxiv.org/abs/hep-ph/0201082) already studied gravitational loops modifying photon and fermion dispersion, and [Pospelov and Shang](https://arxiv.org/abs/1010.5249) examined transmission of Lorentz breaking to matter from another sector. The equal-cone scalar vertex here defines a narrower test. No priority or direct empirical claim follows.
