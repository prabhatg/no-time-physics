# What gravity can test

## One compact test and one incomplete completion

Start with the constant-axiodilaton orientifold limit of [Sen](https://arxiv.org/abs/hep-th/9605150). There are four O7⁻ classes on a transverse square $T^2/\mathbb Z_2$, each with charge −4 in quotient D7 units, each coincident with four physical D7s. Local charge cancels at each fixed point. The probe and its image still source the bulk. Keep the other four internal directions noncompact for the first test.

Lift to the covering plane with fixed centers at integer lattice points in half-period units. For center $\lambda/2$ in physical period coordinates the 37 displacement is $Y-\lambda/2$, while the invariant 33′ displacement is $2Y-\lambda$. These pair sector by sector under $t=\tau/4$. Probe-to-identical translates have zero relative flux. Assume the flat untwisted lattice, no extra phases and the same disk normalization. For real position z on one axis, choose the half-period mass $M_0$ with $2\pi\alpha'M_0^2=1$. In $\alpha^2/M_0^4$ units the [local coefficient](surfaces.md) predicts

$$D(z)=\sum_{i,j\in\mathbb Z}\frac{F((z-i)^2+j^2)}{((z-i)^2+j^2)^2}.$$

It is positive, periodic and invariant under $z\mapsto1-z$. For $0<z<1$, shells of maximum norm k have $8k$ sites at distance at least $k-1$. The omitted sum beyond N is bounded by $24(1-1/(N+1))^{-4}/N^2$. In [lattice.py](lattice.py) we set H to zero for $r>40$. From $K_0(t)\le e^{-t}\sqrt{\pi/(2t)}$ (bound $\cosh u\ge1+u^2/2$ in its integral), $\sigma(n)\le n^2$ and $a=2\sqrt{2\pi r}$,

$$H(r)\le128r^2\sqrt{\pi/(2a)}\left[e^{-a}+2\int_1^\infty s^5e^{-as}ds\right]<10^{-8}\qquad(r\ge40).$$

The sum is bounded by the first term plus the decreasing integral. Each term of the final exponential times polynomial decreases in this range. Thus the discarded contribution is below $2\times10^{-8}$ of the included coefficient for each such site. Quadrature and floating errors are separate diagnostics. [Refinement through 128 shells](lattice.csv) gives $D(.2)\simeq3769.026$ and $D(.4)\simeq283.646$, a ratio **0.07526**, above 1/16.

**Analytic counterexample.** At $z=1/4$ the central term is below $6\cdot256$ and the rest below $48(4/3)^4(3/2)$ by the shell bound and $\sum k^{-3}<3/2$. At $z=1/2$ retain just the two nearest centers. The alternating theta series gives $\theta_4\ge1-2e^{-2\pi x}$ at $r=1/4$, hence by convexity $\theta_4^4\ge1-8e^{-2\pi x}$. Therefore $H(1/4)>1-8/49$ and $D(1/2)>32(2+4\cdot41/49)$. These bounds alone prove $16D(1/2)>D(1/4)$. The local law measures a single separation. The global reading contains other centers.

For a four-dimensional gravitational embedding one can replace the noncompact ND directions by a large K3. In F-theory on elliptic K3 times K3, with no flux or dissolved D3 charge, the curvature tadpole requires $\chi/24=24\cdot24/24=24$ physical D3s, including the probe. See [Sethi, Vafa and Witten](https://arxiv.org/abs/hep-th/9606122). Placing the rest far away gives a charge ledger. The K3 geometry breaks the exact flat affine argument. This is **not a solved warped compactification**. A flat four-torus instead supplies no such curvature budget. The flat lattice test itself has no normalizable four-dimensional graviton. Neither model licenses adding a second copy of the exchange already included in the annulus.

## A dynamical spin-two benchmark

Supply a four-dimensional Einstein term $M^2 R/2$ in a local inertial frame of the bulk metric g, with a stabilized compactification, and retain the derivative-free probe U. This is an explicit additional hypothesis. M is the reduced Planck mass and is independent of the optical fit. Use a weak bias $F_{xy}=B$, wave vector along x, fixed DD, and $X=B^2$. The stress and first metric vertex are

$$T^{ab}=U_S F^{ac}F^b{}_c+(U-PU_P)g^{ab},\qquad
\delta L=\tfrac12 h_{ab}T^{ab}.$$

Relative to zero field in a fixed support volume the field contributes $\delta\rho=X/2-A X^2/4$, $\delta p_x=\delta p_y=X/2-3A X^2/4$ and $\delta p_z=-\delta\rho$ through quartic. Consequently $\delta R_{00}=(\delta\rho+\sum_i\delta p_i)/(2M^2)=(X/2-3A X^2/4)/M^2$ for the local field contribution to focusing. A finite source includes wall, pin and bias-current stresses. Conservation of the total stress, including reaction forces, is needed to predict an external gravitational signal. There is no self-consistent flat, static, infinite magnet assumed here.

Write $h_{yy}=-h_{zz}=h_+$, $h_{yz}=h_\times$ and $H_i=Mh_i/\sqrt2$. The mixed vertex evaluated by [metric differentiation](action.py) is

$$\frac{\sqrt2 B}{M}\left[(U_S-XU_{SS}/2)H_+\partial_x a_y+
U_S H_\times\partial_x a_z\right].$$

Divide the two coefficients by $\sqrt{K_y},\sqrt{K_z}$ with $K_y=U_S,\ K_z=U_S+XU_{PP}$ to obtain canonical mixings $\mu_i$. They reverse with B. In the weak-field range all kinetic terms are positive. The unmixed squared speeds are

$$u_y=1-XU_{SS}/U_S,\quad u_z=U_S/K_z,\quad v_g^2=1.$$

The Einstein principal part follows the closed metric. The displayed coupling has one derivative and mixes finite-frequency modes. It does not move the highest-derivative tensor cone in this truncation. In either transverse channel the frozen two-mode polynomial is

$$(x-uQ)(x-Q)-\mu^2 Q=0,\qquad x=\omega^2,\quad Q=k^2.$$

For $u=1$ the roots are $Q\pm|\mu|\sqrt Q$ despite equal principal speeds. At $uQ<\mu^2$ the lower root is negative. There curvature and support terms of the discarded order $B^2/M^2$ matter, so the branch is a warning against extrapolation. Require $B/M$ and inverse background lengths well below k, with $k\ll m,M_s,M_{\rm KK}$ and small $qB/m^2$. The two-mode model also omits gapless moduli and constraint-induced lower-order terms. Compare [photon–graviton mixing](https://arxiv.org/abs/2301.02072). An operational cavity for a graviton has not been constructed.

## A loop vertex and a rival

For a minimally coupled heavy Dirac particle the local all-plus graviton–photon–photon amplitude is proportional to $\kappa q^2[01]^2[02]^2/(90(4\pi)^2m^2)$ in [the authors' conventions, Eqs. 4.1–4.2](https://arxiv.org/abs/1203.1689). Each complex scalar contributes minus half. Hence the 37 hyper cancels that helicity and its conjugate while leaving the ordinary stress vertex and a positive $F^4$. If the vacuum has an unbroken massless gravity supermultiplet and highest-helicity photon states, commuting the helicity-raising supercharge through a gravitino-plus and two photon-plus states gives the same all-plus zero. This is a vacuum Ward constraint. We have not integrated the full unoriented closed-vertex string amplitude.

An attack invisible to this free on-shell graviton vertex is $c R_{ab}T_{\rm EM}^{ab}$. The linearized Ricci tensor vanishes on that external leg. Using the leading Einstein equation and traceless Maxwell stress, the term trades into $c(T_{\rm EM}^2+T_{\rm EM}\cdot T_{\rm other})/M^2$. Since $T_{\rm EM}^2=4(S^2+P^2)$, it shifts A by $4c/M^2$ and the scalar stress coefficient $\beta/2$ by $c/M^2$. This is a bosonic effective-theory rival with correlated matter contacts. It is not asserted to be an independent supersymmetric string counterterm. Measuring the on-shell three-point vertex alone cannot settle these terms. The next comparison requires a simultaneous amplitude and background calculation in a specified compact solution.
