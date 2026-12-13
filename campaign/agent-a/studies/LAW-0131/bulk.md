# Can the guide law survive three spatial dimensions?

This extension is exploratory. A guide samples at most two independent field-gradient directions. The following result needs **an additional hypothesis about waves off the guide**.

## Spectral scalar theory

Use signature $(-,+,+,+)$, a real $4\times N$ gradient matrix $U_{\mu i}=\partial_\mu\phi_i$, $Q=-U^T\eta U$, and N≥4. Assume the Lagrangian is a symmetric $C^2$ function of the eigenvalues of Q on a neighborhood of zero, normalized by $\mathcal L(0)=0$ and first term $\operatorname{tr}Q/2$. This is a restriction on dependence on the invariants, stronger than just differentiability in U. Assume **all N modes on each common cone for every sufficiently weak constant background and propagation direction**. We show that on the attainable local spectra

$$\boxed{\mathcal L=\frac{1-\sqrt{\det(I-\kappa Q)}}{\kappa}.}$$

**Proof by adding one background direction at a time.** There is at most one positive and at most three negative eigenvalues by the inertia of η. Every allowed list has a diagonal representative, including the purely spatial case. For the action value no classification of null orbits beyond the assumed spectral dependence is needed.

1. Choose two active fields depending on t and x. With no other gradients, the [guide theorem](selection.md) fixes $\mathcal L(a,b)$ on one positive and one negative eigenvalue including their axes.
2. Give a third field a constant y gradient with eigenvalue z≤0. Under variations of the two active fields depending only on t,x, Q stays block diagonal. The active block of the full contracted Hessian is precisely the Hessian of the restricted function. N independent polarizations make it vanish at the common characteristic. The guide theorem therefore applies with a possible constant, scale and coupling that depend on z.
3. More generally let Z be the list of fixed orthogonal spatial backgrounds. The slice must be $H_Z(a,b)=H_Z(0,0)+\alpha_Z h_{\kappa_Z}(a,b)$, with $\alpha_Z=2\partial_a H_Z(0,0)>0$. The previously determined one-axis function $H_Z(a,0)$ fixes the constant, $\alpha_Z=\sqrt{\prod_{z\in Z}(1-\kappa z)}$ and $\kappa_Z=2H_{Z,aa}/H_{Z,a}=\kappa$ at the active origin. Substitution gives the determinant with the additional factor. This step also covers κ=0 by its free limit.
4. The first spectator gives the previously unknown value with two negative eigenvalues and one positive or zero. Now use two spectators along y and z. Step 3 fixes the full list including three spatial eigenvalues. Spectral symmetry and continuity cover zeros and coincidences.

Use a sufficiently small common box so that all slices and their axes are regular. The proof is local in the invariants. It does not fix a function on unattainable rank-five spectra. It does not infer bulk propagation from a collection of planar experiments.

## Direct check of sufficiency

Let $g=\eta+\kappa UU^T$ and $C=I+\kappa U^T\eta U$. The determinant ratio D is $\det C=\det g/\det\eta$. The action gradient in U is $-\sqrt D\,g^{-1}U$. Vary U by $\xi z^T$ and contract the result with ξ. The term from differentiating $\sqrt D$ cancels one inverse-matrix derivative. The remaining internal matrix uses $I-\kappa U^Tg^{-1}U=C^{-1}$. Consequently

$$\delta^2\mathcal L[\xi z^T,\xi z^T]=-\sqrt D\,(\xi^Tg^{-1}\xi)(z^TC^{-1}z).$$

Where g is Lorentzian and C positive, all polarizations share this cone. For a ray l null in g, $\eta(l,l)=-\kappa\|U^Tl\|^2$. Requiring no faster-than-vacuum rays on all backgrounds would constrain the sign. The effective metric describes characteristics on a supplied flat spacetime. It has no independent gravitational equation here.

[Exact second variations](bulk.csv) compare direct determinant expansions against the factorization on 54 non-diagonal choices. [Collective checks](collective.csv) use four orthogonal distributed backgrounds and an inverse of size four to test up to 4,096 components. The supplied spectra and ranks are explicit. These tests do not constitute a proof by sampling.

## A rival that hides from every rank-three test

Add $(64/9)e_4(Q)^2$, where $e_4$ is the fourth elementary symmetric polynomial. Cauchy–Binet gives $e_4(Q)=-\sum_{|I|=4}\det(U_{:,I})^2$. At any rank below four the additional action starts at fourth perturbative order or higher. All such stresses and linearized wave tests, including oblique ones, agree.

At κ=2 use four independent diagonal gradients giving eigenvalues $(1/4,-1/2,-1/2,-1/2)$. For propagation along x the two fixed spectators multiply the unperturbed active square root by 2. The correction in that block becomes $(4/9)Y^2$. [Full differentiation](challenge.py) yields the determinant of the half-symbol

$$\frac{(4c^2-1)^3(25c^2-4)}{384}.$$

Three modes have positive speed 1/2 and one has 2/5. This is a finite regular example of how to falsify extrapolation from lower rank. The rival violates the assumed all-background principle. The calculation makes no large-gradient stability claim.

## Gauge and scalar comparison

First take a transverse Abelian vector potential $(A_y,A_z)(t,x)$ with temporal and longitudinal potentials zero. The usual two electromagnetic invariants $(|E|^2-|B|^2)/2$ and $(E\cdot B)^2$ become X and Y. For the even invariant action the longitudinal displacement vanishes, satisfying the source-free Gauss constraint. This identifies a genuine electromagnetic sector of the guide law.

A candidate shared 3+1 action uses the same determinant with matrix

$$\eta+\kappa U U^T+\sqrt\kappa\,F,$$

where F is a gauge field strength and U here contains **neutral** scalar gradients. Use positive κ and the ratio to $\det\eta$. In the transverse guide the spatial y,z block is the identity. The Schur complement adds both transverse potentials to the list of scalar amplitudes, with exactly the same scale. [Symbolic check](action.py) uses one scalar plus two gauge polarizations. Mixed-channel excitation and held-out polarization calculations use this common normalization. The full gauge plus matter action is a candidate. The scalar theorem alone does not derive it. Charged matter introduces transverse covariant derivatives and sources, which may spoil this truncation.

For example $\lambda [*(d\phi_1\wedge d\phi_2\wedge F)]^2$ respects the gauge and shift symmetries and vanishes on the entire transverse guide restriction. Independent scalar gradients and a longitudinal magnetic field $F_{yz}$ expose it. This rival is one reason to move the next test beyond guide scattering.
