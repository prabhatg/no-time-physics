# Can isolated recoil select a common speed?

## Model and claim

A photon speed and one unit of electric work are calibrated. Which terms in the matter equations are still free? Consider flat three-dimensional space with coordinate evolution t and no material medium. Take equal-charge scalar pairs (real and imaginary parts) in a column φ. T rotates each pair by a quarter turn. The matrices below act only on flavor and commute with T. Use a vector potential A, scalar potential Φ, magnetic field $B=\nabla\times A$ and electric field $E=-\dot A-\nabla\Phi$. Put

$$v=\dot\phi-q\Phi T\phi,\quad W_i=\partial_i\phi+q A_i T\phi,\quad
\mathcal L=\tfrac12 v^T K^{-1}v-\tfrac12\sum_i W_i^T S W_i - V(\phi)+|E|^2/(2a)-b|B|^2/2.$$

Here K and S are independent constant positive symmetric matrices, a and b are positive, q is nonzero and V is local, gauge invariant, nonnegative, stationary at zero with zero vacuum value. Use quartic V for the massless examples. The canonical momenta are $\pi=K^{-1}v$ and $-D=-E/a$. Varying Φ imposes $\nabla\cdot D=q\pi^T T\phi=\rho$. The positive local energy on the constraint surface is

$$h=\tfrac12\pi^T K\pi+\tfrac12\sum_i W_i^T S W_i+V+\tfrac12(a|D|^2+b|B|^2).$$

We hold this density fixed. Adding an arbitrary divergence can change its first moment. The model has a coordinate time, independent distance standard, three spatial directions, gauge group, internal norm and field normalization as inputs. It does not begin with a single Lorentz metric for all kinetic terms.

Put $\phi=K^{1/2}\psi,\ \pi=K^{-1/2}p$, and let $M=K^{1/2}SK^{1/2}$. Next rotate flavors orthogonally to diagonalize M. Both changes preserve the canonical pairing and charge. Write $c_i^2$ for the eigenvalues. Use $C=ab$ for the squared gauge speed. These are the principal wave coefficients from the curl equations and the scalar second derivatives. Gauge constraints remove a longitudinal photon. Mixing by a derivative-free potential does not alter the principal coefficients. The representative two-mode potential in this basis is $\lambda_V|\psi_1|^2|\psi_2|^2$, with positive coupling. Both fields interact through the gauge field as well.

**Theorem.** For smooth isolated data with vanishing boundary terms and positive finite energy, inertial motion of the centroid of h for every such preparation is equivalent in this class to

$$\boxed{S=abK^{-1}.}$$

This is a converse test within a restricted kinetic class. Uniform motion of the energy centroid is a substantive extra physical principle. In particular, it is already a consequence of conventional special relativity for a closed system with symmetric conserved stress-energy. See [Boyer on the center of energy](https://arxiv.org/abs/physics/0501134). We do not derive relativity from translation invariance alone.

## Total conservation versus centroid inertia

Work in temporal gauge. Denote the covariant derivative by $\mathcal D$. The matter momentum of mode i and the gauge momentum are

$$P_{i,j}=-\int p_i^T\mathcal D_j\psi_i\,d^3x,\qquad P_g=\int D\times B\,d^3x.$$

The source is $j_l=-q\sum_i c_i^2(\mathcal D_l\psi_i)^T T\psi_i$. The scalar equations give charge continuity by antisymmetry of T and invariance of V. The Maxwell equations $\dot D=b\nabla\times B-j,\ \dot B=-a\nabla\times D$ preserve Gauss. Integrating the gauge momentum derivative gives $-\int(\rho E+j\times B)$. In the scalar sum the force has the opposite sign. The potential term integrates to a boundary gradient. Thus total momentum P is conserved even when speeds differ. Translation invariance provides the full local stress balance. For example with $w_{il}=\mathcal D_l\psi_i$ the spatial momentum flux is

$$\Pi_{lm}=\sum_i c_i^2 w_{il}^T w_{im}+\delta_{lm}\mathcal L_{\rm matter}
+\delta_{lm}h_g-aD_lD_m-bB_lB_m.$$

Energy conservation follows locally by differentiating h. Gauge work is $-j\cdot E$, matter work is $+j\cdot E$. The energy fluxes are $C D\times B$ and $-c_i^2 p_i^T\mathcal D\psi_i$. With $H=\int h$ and $X=H^{-1}\int x h$, integration by parts gives

$$H\dot X=C P_g+\sum_i c_i^2 P_i,\qquad H\ddot X=\sum_i(c_i^2-C)\dot P_i.$$

If every coefficient equals C, the centroid coasts. Conversely, conservation of P alone does not require the weighted sum to be constant. For example choose a=b=1, K=I, $S=\operatorname{diag}(1,16/25)$ and the quartic above. The equations have a preferred frame, positive energy, coupled charge and momentum exchange, with characteristic speeds 1 and 4/5. A medium carrying uncounted support momentum would be a different explanation.

## A compact force reversal isolates each coefficient

Choose a smooth compact function h₀ with $\rho=\partial_x\partial_y h_0$ nonzero. Its total charge vanishes. Use just one scalar eigenmode with $\psi_i=(f,0)$ where f equals one in a neighborhood of the support and then tapers to zero. Set $p_i=(0,\rho/q)$ with T oriented accordingly. At the initial instant A=B=0 and

$$D_\lambda=(h_{0,y}+\lambda\rho,-\lambda h_{0,xx},0).$$

Its divergence is ρ for every λ. The extra field is a free transverse initial datum, with λ in length units. A restriction to static longitudinal fields would remove this test. With $I=\int\rho^2>0$ one has $\int \rho h_{0,y}=0$ by parts. Hence

$$\dot P_{g,x}=-a\lambda I,\quad \dot P_{i,x}=a\lambda I,\qquad H\ddot X_x=(c_i^2-C)a\lambda I.$$

Every inactive mode has both zero momentum and zero gradient at this instant, so its momentum derivative vanishes even if the potential later mixes modes. The two signs have equal H. Inertia at nonzero λ implies $c_i^2=C$ separately for every mode. This proves the converse without an assumed ability to impart arbitrary forces or individually switch off the couplings. It is an initial-data theorem. It assumes local solutions and includes no source fixture after preparation.

More generally in the normalized basis prepare any real unit flavor vector u, with the same profiles multiplied by u. Differentiating the scalar part of the integrated energy current gives the factor $u^TMu$. The gradient and kinetic terms are divergences, and the potential contributes the integral of $G'(f)\partial_x f$ with $G'(s)=\nabla V(su)^TMu$ in the chosen real direction. Thus the signed defect measures $u^T(M-CI_d)u$. For mixed directions include the full potential energy in H.

A uniform bound ε on the absolute normalized defect is exactly an operator-norm bound on the symmetric matrix $M-CI_d$. With errors in acceleration bounded by η, one measurement bounds the squared-speed defect by $\eta H/(a|\lambda|I)$. A two-sign difference rejects a common additive offset in the energy-weighted reading. For $H=H_0+a\lambda^2 L/2$ and $L=\int(\rho^2+h_{0,xx}^2)$ the best amplitude at fixed η is $\sqrt{2H_0/(aL)}$. This assumes the error budget stays fixed when amplitude changes.

[Exact force table](force.csv) uses unit charge, a=b=1, one eigenmode and zero V on its axis. Take $h_0=\prod_j(1-x_j^2)_+^5$. The taper of f on each unit outer shell uses $z^5(126-420z+540z^2-315z^3+70z^4)$ with $z=2-|x_j|$. These compact profiles are sufficiently differentiable for the integrals and can be smoothed. At λ=1 the slower mode gives $\ddot X_x=-0.0469612$ in model units, flipping sign upon reversal. [Independent cubature](quadrature.csv) integrates the time derivative of field momentum directly using the curl. Degree 20 per axis suffices, so order 11 is exact in exact arithmetic. Orders 6 through 10 fail the numerical tolerance. All four higher orders pass.

## Why isolated calibrations fail

For d flavors set $M=(1+g)I_d-g\mathbf1\mathbf1^T$ with $g=9/[25(d-1)]$. All diagonal tests return one. The uniform mode has speed 4/5, and orthogonal directions have squared speed $1+g$. With 4,096 modes, every two-flavor unit vector has defect at most $1/11375$, yet the collective defect is .36. The [exact computation](flavor.csv) checks the rank-one action without dense diagonalization. Resolving each of the 8,390,656 independent entries only to .08 would be inadequate. The uniform mode test is decisive for this structured rival. Unknown orientations require a bound on the full quadratic form. Exact diagonal and mixed sums reconstruct it by polarization. Entrywise error δ only guarantees spectral error at most dδ in general.

For a broader system suppose each component has integrated current $k_iP_i$ and one can isolate exchanges of equal and opposite nonzero momentum between adjacent components. The same calculation equates the two coefficients on each edge. Equality propagates along every connected path. This graph extension requires the exchanges and the current factorization. A completely isolated species can coast at any speed. The scalar construction proves the necessary edges for its own class.

## A second consistency test

For $H[N]=\int Nh$, canonical brackets reduce after the product rule to the lapse combination $N\partial_l M'-M'\partial_l N$ contracted with minus the energy current, using the physical momentum signs above. Terms without derivatives on the lapses cancel. In the original variables the matter coefficient is $\pi^T KS W_l$ and the gauge term is $-ab(D\times B)_l$. Demanding one common coefficient multiplying minus the total momentum density for every pair of smearing functions forces $KS=CI_d$ and $ab=C$. Choose $N=f$, $M'=x_l f$ to localize with weight $f^2$. Gauss allows the needed local jets, for example φ=0, arbitrary π and gradient, with divergence adjusted. This is a local algebraic consistency requirement akin to the [Dirac–Schwinger approach](https://doi.org/10.1103/PhysRevLett.110.011603). It does not construct gravitational constraints or derive their algebra. Compare the distinct gravitational program of [Barbour, Foster and Ó Murchadha](https://arxiv.org/abs/gr-qc/0012089).

Both tests fix ratios in the specified quadratic theory. The [nonlinear counterexamples](background.md) preserve these current identities while changing the propagation of disturbances.
