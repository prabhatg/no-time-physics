# Derivation II · What can light propagation tell us about field energy?

This independent argument arose in adversarial review and is exploratory. It uses a real-time continuum theory. The link calculation uses a different set of assumptions. Agreement requires the [cell mapping](#mapping-to-the-first-derivation) below.

## A transverse magnetic measurement determines the pure electric energy

Work in units with vacuum speed one. Assume a homogeneous, isotropic, parity-even, source-free local vacuum with a smooth Hamiltonian density

$$h(x,y,z),\qquad x=|\mathbf D|^2/2,\qquad y=|\mathbf B|^2/2,\qquad z=\mathbf D\cdot\mathbf B.$$

Assume no spatial derivatives of the fields in h, no material or hidden stress, canonical gauge evolution and a regular constitutive map. The intensities are $\mathbf E=h_x\mathbf D+h_z\mathbf B$ and $\mathbf H=h_y\mathbf B+h_z\mathbf D$. The field energy current is $\mathbf E\times\mathbf H$ by the source-free curl equations. The canonical momentum density is $\mathbf D\times\mathbf B$. Symmetric relativistic stress-energy requires equality, so

$$h_x h_y-h_z^2=1.$$

First divide at nonparallel fields, then extend by continuity. This is the standard Hamiltonian Lorentz condition. See Mezincescu, Russo and Townsend, [Hamiltonian birefringence and Born–Infeld limits](https://arxiv.org/abs/2311.04278), Eq. 1.14. Only the field by itself in the assumed vacuum has this closure. Ordinary matter may carry momentum too.

At zero magnetic background parity forces $h_z=0$. Set $\beta(x)=h_y(x,0,0)$, the curvature for a weak magnetic field perpendicular to a fixed electric displacement. It follows that

$$\boxed{h(x,0,0)-h(0,0,0)=\int_0^x \frac{du}{\beta(u)}.}$$

This transfers a magnetic measurement to electric work. Constant positive β forces quadratic electric energy. Lorentz covariance alone leaves β undetermined. Without parity a constant θ term, for instance $h=x+(1+\theta^2)y-\theta z$, changes the inference because $h_x=(1+h_z^2)/h_y$.

## Replace constant response with a wave-speed test

Take the background $\mathbf D$ along the third axis, $\mathbf B=0$, propagation along the first axis and perturbations $\delta D_3,\delta B_2$. The linearized curl equations multiply the two curvatures $h_x+2xh_{xx}$ and β. Parity removes the mixed term. Thus

$$v_1^2=(h_x+2xh_{xx})\beta=1-2x\frac{\beta'}{\beta}.$$

If this polarization always propagates at vacuum speed over a connected interval beginning at zero, then $\beta'=0$ there and the electric sector is quadratic. This is an independent and strong physical premise. It does not follow from Lorentz symmetry. With just $0\le v_1^2\le1$ and β positive, β is nondecreasing and $h(x,0,0)$ is concave in x and convex in $|\mathbf D|$. Consequently the uniform-cell ratios obey $n\le f_n\le n^2$ for $n\ge1$. Exact $f_2=4$ forces affinity over the tested interval $[0,4x_1]$ by equality on the concave chord. It does not alone cover higher fields in this continuum argument.

**Sensitivity.** For $0\le1-v_1^2\le\epsilon$ on $x_a\le x\le x_b$ with $x_a>0$,

$$1\le\frac{\beta(x_b)}{\beta(x_a)}\le (x_b/x_a)^{\epsilon/2}.$$

This gives a test with a finite tolerance. The interval down to zero needs its own calibration. An equal speed for two polarizations, known as absence of birefringence, is weaker than equality to the original vacuum speed.

## Two nonlinear attacks

Born–Infeld theory in a unit field scale has

$$h=\sqrt{1+2(x+y)+4xy-z^2}-1.$$

The determinant condition holds identically. Both squared speeds on the electric background are $1/(1+2x)$ and $\beta=\sqrt{1+2x}$. Its uniform-cell electric ratio at $x_1=1/2$ is $(\sqrt{1+n^2}-1)/(\sqrt2-1)$. The second and third work increments are **1.98413 J and 2.23607 J**. The same link spectrum admits a positive angular transfer via

$$\sqrt{1+n^2}-1=\frac1{2\sqrt\pi}\int_0^\infty(1-e^{-t n^2})e^{-t}t^{-3/2}\,dt.$$

Integration by parts gives the identity. Each integrand uses the deficit of a wrapped heat kernel. Truncating the integral gives a jump generator, with a continuous probability semigroup in the limit. The positive-kernel premise survives while the no-jump premise fails, also seen from $f_2<4$. This is a common spectral example, not a derivation of a compact quantization of the full nonlinear theory.

A second rival is $h=x+y-\gamma z^2/(1+4\gamma y)$ with $\gamma>0$. It obeys the determinant condition and has the entire Maxwell pure electric energy and $\beta=1$. Yet a weak **parallel** magnetic field sees curvature $1-4\gamma x$, and the other polarization has that squared speed. Use only weak stable backgrounds. At $\gamma=1/40,x=2$ it gives .8. Even both linear polarizations on pure electric backgrounds miss the Lagrangian correction $\gamma(\mathbf E\cdot\mathbf B)^4$, whose first two derivatives in that invariant vanish there.

[Response integration](response.csv) · [Wave-speed tests](cone.csv) · [Oblique-field check](bridge.py). The response-only oscillatory example in the table preserves the sampled increments and endpoint β but changes β between points. It makes no assertion of global hyperbolicity or a viable full vacuum.

## Stronger theorem for the complete two-invariant action

Assume a twice continuously differentiable vacuum Lagrangian $\mathcal L(S,P)$ with

$$S=(|\mathbf E|^2-|\mathbf B|^2)/2,\qquad P=\mathbf E\cdot\mathbf B,\qquad \mathcal L_S\ne0.$$

Assume **two independent transverse polarizations at the original vacuum speed** for propagation perpendicular to every constant parallel background $\mathbf E=e\hat z,\ \mathbf B=b\hat z$ in the sampled domain. This assumption is about the local linearized, derivative-free theory. It is not an assertion about high-frequency fronts in a dispersive medium.

For a wave along $\hat x$ with $\omega=|k|$, Faraday gives $\delta\mathbf B=\hat x\times\delta\mathbf E$. Use $\mathbf D=\mathcal L_S\mathbf E+\mathcal L_P\mathbf B$ and $\mathbf H=\mathcal L_S\mathbf B-\mathcal L_P\mathbf E$. The residual of Ampère's equation is

$$\mathcal L_S\hat x\,\delta E_x+\hat z(e\,\delta\mathcal L_S+b\,\delta\mathcal L_P)-\hat y(b\,\delta\mathcal L_S-e\,\delta\mathcal L_P)=0.$$

For $e^2+b^2>0$ the two-by-two matrix is invertible. Hence $\delta E_x=0$ and both scalar variations vanish. But $(\delta S,\delta P)=(e\,\delta E_z-b\,\delta E_y,b\,\delta E_z+e\,\delta E_y)$ spans the full plane when the two polarizations are available. The Hessian of $\mathcal L$ annihilates that plane and is zero. Parallel backgrounds cover every pair of invariants by $e^2=\sqrt{S^2+P^2}+S$, $b^2=\sqrt{S^2+P^2}-S$, with $eb=P$. Continuity covers the origin.

On a connected domain the action must therefore be $\mathcal L=aS+\theta P+C$. Parity removes θ for an invariant density. In a bulk theory with constant θ the term also leaves the local field equations unchanged. The additive constant remains undetermined by these waves and can matter gravitationally. Positivity selects $a>0$. The energy above its vacuum value is $|\mathbf D-\theta\mathbf B|^2/(2a)+a|\mathbf B|^2/2$, reducing to $|\mathbf D|^2/(2a)+a|\mathbf B|^2/2$ for the parity-even density. [Lean algebra](Cone.lean) and [Z3](solver.py) verify the determinant elimination only. The wave equations, regularity and differentiation are analytical inputs.

This conditional uniqueness should not be confused with a physical assertion of an exact classical Maxwell action at all scales. [Russo and Townsend](https://arxiv.org/abs/2211.10689) analyze the weaker no-birefringence question. Low-energy quantum electrodynamics predicts nonlinear vacuum corrections, as discussed in the [PVLAS measurement literature](https://arxiv.org/abs/1201.2309). No apparatus data are fitted here.

## Mapping to the first derivation

For cell area A, length ℓ and uniform displacement $D=nq/A$, the energy above vacuum is $A\ell[h(n^2 x_1,0,0)-h(0,0,0)]$ with $x_1=q^2/(2A^2)$. In the Maxwell limit this is $n^2 q^2\ell/(2aA)$. This identifies J only given flux quantization, boundary conditions, independently known geometry and a uniform mode profile. No fringing, running couplings, polarization of matter or loop vacuum renormalization is included. Without that mapping the two proofs characterize different mathematical systems.
