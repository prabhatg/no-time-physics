# From shell recoil to radiation and structure

[Design](cosmic-design.md) · [Integrator](universe.py) · [72 mode comparisons](transfer.csv) · [Histories](sky.csv)

## Which assumption transfers?

Two-body four-momentum conservation sets the photon fraction of parent rest energy $h=q/(\mu_0 s_a(.95))$ from the first inner recoil. A unit parent at rest makes a daughter of mass $\sqrt{1-2h}$, momentum h and energy $1-h$ opposite a photon. Absorbing the photon to restore mass 1 requires energy $h/\sqrt{1-2h}$ in the daughter rest frame. A free photon redshifting to a cold comoving target cannot supply this without additional energy or relative motion. We therefore transfer the same emission kinematics and test two limits for the photons, free transport and thermal absorption. No coherent return into the original massive species is assumed in the plasma.

This is a separate expanding system. No absolute decay rate follows from the spherical solution. Take a spatially flat universe in units $8\pi G/3=1$, $H_{\rm bath}(1)=1$. The initial scale factor is 1, final 100, initial parent density .017586596206280933 and initial bath density one. Γ=1/1024 and the absorption multiplier α is 0 or 1. Use local proper decay times and the scalar Einstein equations in longitudinal gauge, following the [Einstein–Boltzmann framework](https://arxiv.org/abs/astro-ph/9506072).

## Dynamics

Measure energy densities in comoving units $a^4\rho$. X is the cold source, B the ideal radiation bath and P the photon beam integrated over directions. For a daughter with comoving momentum x, let $\epsilon=\sqrt{x^2+a^2(1-2h)}$ and $v=x/\epsilon$. The daughter comoving number at node i is $G_i$. Define $r^2=X+B+P+\sum\epsilon_iG_i$, $W=ka/r$, $D=a^2\Gamma/r$. A prime denotes $d/d\ln a$.

$$
X'=(1-D)X,\quad P'=D(hX-\alpha P),\quad B'=D\alpha P,
\quad G_i'=D X b_i/a .
$$

At each step two adjacent nodes bracket x=ah. Use nonnegative weights b summing to one and interpolate in energy so $\sum b_i\epsilon_i=a(1-h)$. This preserves energy exactly while spreading the momentum spike at finite grid spacing. Expansion gives $(r^2)'=X+\rho_d-3p_d$, with $\rho_d=\sum\epsilon_iG_i$ and $3p_d=\sum x_iv_iG_i$. The zero-recoil rival puts all daughter energy into pressureless matter and changes the inferred rest mass.

Each angular perturbation is represented in weak form by $\sum_i[A_{\ell i}\delta(x-x_i)-H_{\ell i}\delta'(x-x_i)]$. H represents an infinitesimal momentum displacement. It is needed even when the unperturbed particles have a sharply defined momentum. An integral against any smooth weight g yields $g A+g'H$ per node. Streaming therefore transports $vA+v'H$ and $vH$. Adjacent angular moments use $W[\ell F_{\ell-1}-(\ell+1)F_{\ell+1}]/(2\ell+1)$ on the velocity-weighted moments. Set the first omitted moment to zero. The fluid control truncates after the dipole for photons and massive daughters.

With $I_i=Db_i/a$, the daughter monopole increments beyond streaming are

$$
A_0':\ 3G\Phi'+I(\delta X+X\Psi),\qquad H_0':\ xG\Phi'.
$$

The corresponding dipole sources are

$$
A_1':\ [(2\epsilon/x)(W\Psi G+I j_X)+vW\Psi G]/3,\qquad
H_1':\ \epsilon(W\Psi G+I j_X)/3.
$$

These encode gravitational redshift and the boost of isotropic emission from a moving parent. Integrating the latter against x returns the emitted daughter momentum fraction $1-h$. Photon energy transfer is $D[h(\delta X+X\Psi)-\alpha(\delta P+P\Psi)]$ and momentum transfer is $D(hj_X-\alpha j_P)$. The energy and momentum transfer terms cancel across species. This is a fluid absorption model with no spectral material opacity.

The metric slip is $3[F_{2,\gamma}+\sum (xvA_2+(2v-v^3)H_2)]/(ka)^2$ and $\Phi'=3j_{\rm total}/(2kar)-\Psi$. The cold tracer obeys $\delta_c'=3\Phi'-Wv_c$ and $v_c'=W\Psi-v_c$. The solver monitors the independent scalar energy constraint divided by $r^2$. Potentials and tracer values use unit initial potential as transfer normalization. A physical perturbation would require a small amplitude.

## Checks and physical limitations

- In the first implementation the pressureless momentum equation included an extra expansion term. The physical velocity decays with expansion, canceling the comoving density growth in the momentum variable. [Rejected run](momentum-error.log) has order-ten constraint violations. The corrected parent satisfies $j_X'=XW\Psi-Dj_X$.
- At the refined resolution each kinetic system has 97 momentum nodes, 57 angular orders per species, two coefficients per massive perturbation, photon moments, background and bulk variables. Total dimension is 11,222. All 72 cases were run at both resolutions. The maximum normalized constraint residual is $1.69\times10^{-9}$, integrated work residual $2.23\times10^{-11}$, and maximum normalized tracer change $1.91\times10^{-5}$. The homogeneous populations sampled at full steps are nonnegative. The no-source potential differs from the radiation solution by $2.22\times10^{-5}$ including finite-start error.
- For q=.30 and k=.2 with no absorption, the tracer ends at −24.81778 versus −24.74098 in the fluid control. Both comoving total energies finish at 2.229153. Ignoring recoil gives 2.392062 and tracer −25.28266. Thus neither matching the initial budget nor matching the entire homogeneous energy history fixes the perturbation.
- This is a transfer calculation. No real particle mass, Standard Model decay, nuclear yield or observed cosmological spectrum has been inferred. The inferred kinetic differences are conditional on the closure, proper-time collision model and initial conditions.
