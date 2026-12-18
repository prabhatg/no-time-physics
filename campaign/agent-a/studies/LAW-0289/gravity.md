# A nonlinear source and a binding test

## One continuum action

Take Einstein–Hilbert gravity, Maxwell and a scalar sector with three shift fields Xᴵ, a light scalar φ and three heavier partners ψᴵ. In signature (−,+,+,+), c=ℏ=1, add the following density inside √−g, using F² for rod inertia and ℱ for the electromagnetic strength,

$$\mathcal L=\frac{R}{16\pi G}-\frac14\mathcal F^2-\frac{F^2}{2}\sum_I(\partial X^I)^2
-\frac12(|D\phi|^2+m^2|\phi|^2)-\frac{\lambda}{24}|\phi|^4
-\frac12\sum_I(|D\psi_I|^2+M^2|\psi_I|^2)
-\gamma\sum_I (\partial X^I\cdot D\phi)\cdot(\partial X^I\cdot D\psi_I).$$

For electric charge use real two-component scalar doublets with D=∂+eA J, J the antisymmetric unit rotation, contracting the two final internal indices. Neutral real fields are the zero-charge reduction used for the scattering vertex. A collinear doublet with vanishing Maxwell field and no internal rotation also has zero current. The action supplies a U(1) matter interaction and a gravitational momentum source. It does not derive the Standard Model. G is set by the parent Newton calibration $1/(8\pi Z)$ if the same source conventions are used. Maxwell, the Einstein action, a fundamental metric, fields and couplings are inputs.

## Constraint algebra

Write v for normal derivatives, Xᵢ for spatial gradients of all scalar components collectively, h for the spatial metric and π for its momentum. With normal convention $K_{ij}=(\dot h_{ij}-\mathcal L_N h_{ij})/(2N)$, use

$$\mathcal H=\frac{16\pi G}{\sqrt h}(\pi^{ij}\pi_{ij}-\pi^2/2)
 -\frac{\sqrt h}{16\pi G}\,{}^{(3)}R +\mathcal H_m,\qquad
\mathcal D_i=-2h_{ij}\nabla_k\pi^{jk}+\sum_A p_A D_i\Phi^A+\mathcal E^j\mathcal F_{ij}.$$

Add the U(1) Gauss constraint and, for an ordinary spatial Lie derivative, the compensating gauge generator. Linearizing the normal and mixed equations gives the density and momentum sources. The quadratic extrinsic terms and the nonlinear spatial curvature carry gravitational backreaction. The old compact-bond scalar constraint is not assumed to equal the complete energy operator.

**Classical analytical result on the regular branch.** For matter depending on the symmetric gradient products $h^{ij}X_i^A X_j^B-v^Av^B$, the Legendre identities give $\partial\mathcal H_m/\partial p_A=v^A$, $\partial\mathcal H_m/\partial X_i^A=-\sqrt h\,\partial\mathcal L_m/\partial X_i^A$. Their contracted product equals $h^{ij}\sum p_A X_j^A$ by symmetry. [Lean](Recoil.lean) verifies the finite contraction for arbitrary symmetric coefficients and [action.py](action.py) checks the derivative interaction explicitly. Vary the smeared Hamiltonians and integrate by parts. Undifferentiated NM terms cancel. The remaining terms give the matter momentum at $s^i=h^{ij}(N\partial_j M-M\partial_j N)$. The Maxwell bracket gives the electric-magnetic term, with gauge rotations accounted for by Gauss. The gravitational cross terms cancel because matter depends on the metric without metric velocities or spatial metric derivatives. For pure gravity the lapse-derivative curvature variation is proportional to $\sqrt h(h^{ij}\nabla^2 N-\nabla^i\nabla^j N)$. Contracting with the kinetic variation cancels the trace and integrating by parts gives −2 times the divergence of π. Thus

$$\{H[N],H[M]\}=\mathcal D[s],\quad
\{D[u],H[N]\}=H[\mathcal L_uN],\quad
\{D[u],D[v]\}=D[[u,v]]$$

modulo Gauss, for compact smearing or controlled boundary terms. The last two follow from spatial tensor transformation. This is the usual [hypersurface-deformation structure](https://arxiv.org/abs/2410.18807). It is a classical result. Neither quantum operator closure nor a lattice gravitational regulator has been established.

The Legendre Hessian at the zero-matter, static-rod background has positive diagonal kinetic blocks. The chosen derivative action fails globally. For normal light and heavy velocities v,w a rod diagonal is F²−2γvw. For static rod gradient s and opposite matter gradients ±b the gradient density contains $(1-\gamma s^2)b^2$. Both supply failure cases. Treat this as a local effective action.

## Exact finite-amplitude initial data

Set π=0, Maxwell and all matter fields except X to zero on an asymptotically flat slice, with nonzero normal velocity for φ. Take $h_{ij}=\Psi^4\delta_{ij}$. In each disjoint unit ball with local coordinate x, r=|x|, prescribe $e=(1-r^2)^4$ and $X^I=x^I e/10$. Both vanish outside. Put the heavy and rod velocities to zero. Densities are physical normal-frame densities. Set

$$\Psi=1+\frac G2\int\frac{e(y)}{|x-y|}\,d^3y,\qquad
\rho=e/\Psi^5,\qquad v_\phi=\sqrt{2(\rho-\rho_X)},\qquad
\rho_X=\frac{F^2}{2\Psi^4}\sum_I|\nabla X^I|^2.$$

For F²=1, G=0.01 and center distances D≥3, [symbolic radial integration and Arb](binding.log) bound Ψ by 1.012567 and the rod fraction by 0.342598. The radial derivative eigenvalue is $(1-r^2)^3(1-9r^2)/10$ and the two tangential ones are e/10. Thus a real kinetic budget exists everywhere. This slice is momentarily extrinsically flat. The fields need not be static. The derivative mixing vanishes on the data. Momentum density and charge vanish, and the scalar constraint follows from $-8\Psi^{-5}\Delta\Psi=16\pi G\rho$.

Each coordinate source has $M_0=512\pi/3465$. The ADM energy from infinity is 2M₀. The proper matter integral is $\int\Psi e$, including self terms. By spherical symmetry the mutual part of ADM minus proper matter energy is exactly $-GM_0^2/D$. The [Lean cross-term identity](Recoil.lean) checks the arithmetic after the shell integration.

| D | ADM energy | Proper matter integral | Mutual term |
|---:|---:|---:|---:|
| 3 | 0.92842450 | 0.93341058 | −0.0007183100 |
| 4 | 0.92842450 | 0.93323101 | −0.0005387325 |
| 8 | 0.92842450 | 0.93296164 | −0.0002693663 |

These are exact constraint solutions with inverse-distance mutual binding at fixed coordinate e. Varying D changes the proper matter data. Differentiation along this family would not measure the force between fixed bodies. Evolution, stability under large fields and a moving charged two-body solution remain open.

## Does cubic consistency fix the competing source?

Expanding the Einstein equation itself gives $G^{(1)}[h_2]=8\pi G\,T^{(1)}-G^{(2)}[h_1,h_1]$ at the next order. The second term is the gravitational self-source in this expansion, whose separate local energy interpretation depends on gauge. For an explicit action prescription take $g=\eta+\epsilon h$, $R=\epsilon R_1+\epsilon^2 R_2+\epsilon^3 R_3+\cdots$. Write $D_1=\operatorname{tr}h/2$, $D_2=((\operatorname{tr}h)^2-2\operatorname{tr}(h^2))/8$. The cubic density is $R_3+D_1 R_2+D_2R_1$ in Einstein units.

Independently, in the parent quadrupole model extend the spatial Q to a spacetime tensor using a material frame with zero background Q. The scalar $B=\nabla_\mu\nabla_\nu Q^{\mu\nu}$ has flat linear term −dᵀQd in momentum space. Add an arbitrary coefficient times $\sqrt{-g}RB$ with overall sign and coupling matched to the source convention. The first nonzero term is $R_1B_1$ and produces precisely the conserved improvement proportional to $(p_\mu p_\nu-\eta_{\mu\nu}p^2)(d^TQd)$. Its cubic completion is $R_1B_2+R_2B_1+D_1R_1B_1$. Each density separately changes by a divergence. At order two, $\delta_0 L_3+\delta_1 L_2=\partial_\mu(\xi^\mu L_2)$, verified at the scalar-density recursion level in [boost.py](boost.py), assuming the tensor transformation laws. Hence **cubic covariance cannot select b**. Field redefinitions can transfer such terms into matter contact interactions. A full matching prescription must retain induced contacts. This argument neither proves health of arbitrary higher derivatives nor equates the parent finite-cutoff numbers with an astrophysical observable.
