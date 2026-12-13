# D4 gravity and curvature matching

Two limits of the D3, O7 and four-D7 system address different questions. Use the [normalizations and field definitions](modes.md) throughout. Denote $32\pi^2 f^2(c,\eta_D,\eta_Y)$ by $(c_*,h_D,h_Y)$. These multiply Ricci couplings to Maxwell stress and scalar gradients in a specified metric source frame. Use the curvature sign with a positive Ricci tensor on a sphere, a separate Weyl-tensor coefficient, and an operator basis reduced by the leading matter equations. No independent irrelevant curvature terms are inserted into the UV source action.

| Limit | $\bar A=\bar B_D$ | $\bar B_Y$ | $c_*=h_D$ | $h_Y$ |
|---|---:|---:|---:|---:|
| Classical D4 throat, leading in N | $8N$ | $8N$ | $-8N$ | $-8N$ |
| Rigid weak one-loop, external metric, relative Y | $8N+6$ | $8(N+1)$ | $-(8N+6)$ | $-8(N+1)$ |
| Same, probe diagonal with free center | $8N+6$ | $8N$ | $-(8N+6)$ | $-8N$ |
| Rank one with free center, N=0 | 6 | 0 | −6 | 0 |

The relative row requires N≥1. The curvature extension of the weak calculation is exploratory. The leading throat row cannot resolve order-one differences. The overlap of these two limits is a comparison of coefficients of N, without assuming a common controlled regime for all corrections.

## Classical throat with dynamical five-dimensional fields

Use [Aharony, Fayyazuddin and Maldacena](https://arxiv.org/pdf/hep-th/9806159) and [Aharony and Tachikawa](https://arxiv.org/pdf/0711.4532). For D4, $d=2$, the internal space is $S^5/\mathbb Z_2$. In the local constant-coupling normalization let

$$L^4=4\pi g_s d N\alpha'^2,\quad T_3=1/[(2\pi)^3 g_s\alpha'^2],\quad
h=L^4/\rho^4,\quad z_0=L^2/\rho,\quad f=\sqrt{T_3}\rho.$$

The quotient reduces the internal volume by d at fixed radius. Flux quantization fixes $T_3 L^4=dN/(2\pi^2)$ at this order. The D3 determinant in canonical variables has stiffness $K=T_3/h$. Locally its density is $-K\sqrt{-\det(g+F/\sqrt K+\sum dq_i\,dq_i/K)}$ plus the Wess–Zumino potential that cancels the static force. Neither the vacuum energy nor its subtraction measures the stiffness. Expanding the determinant gives $A=B_D=B_Y=1/(2K)$, or $4dN$ in barred units. This is a probe in the field of N background branes. Finite probe backreaction and localized seven-brane corrections are of interest precisely where this leading approximation loses accuracy.

For a curved Dirichlet boundary metric the five-dimensional Einstein solution in Fefferman–Graham gauge, with fixed sources for the other bulk fields, has

$$ds^2=(L/z)^2[dz^2+g_{\mu\nu}(z)dx^\mu dx^\nu],\quad
g(z)=g-\tfrac{z^2}{2}({\rm Ric}-Rg/6)+O(z^4\log z).$$

See [de Haro, Solodukhin and Skenderis, App. A](https://arxiv.org/pdf/hep-th/0002230), translating the curvature convention. A transverse traceless metric source at Euclidean momentum Q gives an independent sign check. The interior-regular solution of $K''-3K'/z-Q^2K=0$ is $(Qz)^2 K_2(Qz)/2=1-(Qz)^2/4+\cdots$. The scalar and Maxwell kinetic terms vary as $\delta g_{\mu\nu}T_i^{\mu\nu}/2$. Ignoring traces, this yields

$$c=\eta_D=\eta_Y=-z_0^2/4=-dN/(8\pi^2 f^2),\qquad \eta_D-\eta_Y=0\quad\text{at leading order}.$$

The FG expansion is a low-gradient source calculation, $Qz_0\ll1$. Using the local induced metric instead absorbs these universal pieces. Holographic source conventions matter.

In the minimal constant internal harmonic, the [type IIB kinetic action, Eq. 2.3](https://arxiv.org/pdf/hep-th/0105097), gives $-M_5^3|\partial\tau|^2/(4\tau_2^2)$. The D3 Maxwell factor $Z=\tau_2/\tau_{2,0}$ gives $\chi_5=M_5^{3/2}\ln Z/\sqrt2$, hence $\lambda_5=M_5^{3/2}Z'/\sqrt2=1$ at the vacuum for this field orientation. The axion couples to P. An actual bulk wave uses the value of its normalized profile on the brane. In Poincaré coordinates the normalizable timelike radial solution is proportional to $z^2J_2(mz)$, continuum normalized. At zero four-mass the branches are constant and $z^4$. The second fails in the interior. The first has

$$M_4^2=M_5^3L^3\int_0^\infty z^{-3}dz=\infty.$$

The same UV divergence affects the constant dilaton. The boundary metric is a source and bulk gravity propagates. There is **no normalized four-dimensional constant mode** in this uncut Dirichlet problem. A UV wall at $\epsilon$ with appropriate boundary conditions would instead yield $M_5^3 L^3/(2\epsilon^2)$ and $|\lambda_4|=1$ for matched constant measures and no localized kinetic terms. That is an extra model choice. Profiles, stabilization and localized terms change it. No universal four-dimensional $\lambda$ follows here. The exceptional quotients require their own monodromy analysis.

## Exploratory curvature calculation at weak coupling

This calculation specifies the external metric dependence of the rigid theory. It uses minimal conformal sources for the microscopic fields. It does not introduce an Einstein term to infer a four-dimensional observable.

**Radial check.** The curved Euler Wess–Zumino term of [Komargodski and Schwimmer, Eq. 2.13](https://arxiv.org/pdf/1107.3987) contributes $-4\Delta a\,G^{\mu\nu}\partial_\mu\tau_{\rm WZ}\partial_\nu\tau_{\rm WZ}/(16\pi^2)$, where $\tau_{\rm WZ}=-\ln(\Phi/f)$ and $\Phi=f+x$. Thus $h_D=-8\Delta a$. The bulk axiodilaton and this Coulomb compensator are distinct fields.

**Mixed source check.** In a minimal local Weyl completion set $\tilde g=(\Phi/f)^2g$, $n=Y/\Phi$ for the ND field Y. Take $\rho_Y\sqrt{-\tilde g}\,\tilde R^{ab}\partial_a n\partial_b n$ so $\eta_Y=\rho_Y/f^2$. At forward null momenta $p,-p$ for x and $k,-k$ for Y use

$$\tilde R_{ab}=R_{ab}-2\nabla_a\nabla_b\Phi/\Phi+4\Phi_a\Phi_b/\Phi^2
-g_{ab}[\Box\Phi/\Phi+(\partial\Phi)^2/\Phi^2].$$

With flat sources only $[6x x_{ab}+4x_a x_b]Y^a Y^b$ survives in the forward matrix element, where $Y^a=\partial^a Y$ and the prefactor is $\rho_Y/f^4$. Terms with $p^2,k^2$ vanish. The first contraction contributes −24 and the second +16 in units of $(p\cdot k)^2$. The contact $B_{xY}(\partial x\cdot\partial Y)^2$ contributes $4B_{xY}$. Hence $B_{xY}=-2\eta_Y/f^2$. The [forward Ward argument](modes.md) transfers this coefficient to $B_Y$. In this basis the trace Ricci term contains $\Box\Phi$, the covariant scalar box is proportional to $\Box Y-Y\Box\Phi/\Phi$, and $n^2\tilde R_{ab}^2$ contributes zero at forward transfer. For photons the factor $(f/\Phi)^2\tilde R_{ab}T^{ab}$ gives the same ratio by stress conservation. Thus $c=-f^2 B_D/2$. These statements assume the indicated local source basis. They do not classify every curved supersymmetric completion.

**Independent determinant check.** In the Euclidean background Feynman gauge of a short maximally supersymmetric pair use the dimensionally reduced vector, chiral spinor and ghost operators. Their log weights for two roots are $1,-1/2,-2$. Separate the common scalar mass and Laplacian. The vector endomorphism contains $\mathrm{diag}({\rm Ric}, R\,{\bf1}_6/6)-2i\mathcal F$, with $\mathcal F_{\mu i}=g\,\partial_\mu Y_i$ or $\mathcal F_{\mu\nu}=g F_{\mu\nu}$. The squared spinor has scalar $R/4$ and the spin representation of the same field insertion. Ghosts are scalar. The supertrace of the identity vanishes. For a single antisymmetric plane the vector generator V and chiral generator D obey $\mathrm{tr}_{10} V^2-\mathrm{tr}_{16}D^2/2=0$. Orthogonal planes give zero mixed trace. This cancels the quadratic insertions without explicit vector Ricci curvature, including their covariant derivative terms and the mixed gauge and spin connection term. A scalar mass variation has no free spacetime index. The terms proportional to scalar curvature are outside the traceless projection. With two external gradients of Y or two F's, the surviving traceless term has one vector Ricci insertion and two field insertions. The log factor $1/3$ cancels the three cyclic positions. Its coefficient is

$$4g^2\int \frac{d^4p}{(2\pi)^4}(p^2+m^2)^{-3}
=\frac{g^2}{8\pi^2m^2}.$$

Continue the Euclidean action back to the stated Lorentzian sign. With $m=gf$ this gives $-4$ in starred units per pair for both species. The ND derivative is the actual difference of the two positions.

For a single hyper the Dirac gradient insertion in a real radial background has weighted trace $-2g^2(\partial x)^2$. Expanding the two-propagator bubble with first moment $\int_0^1 t(1-t)dt=1/6$ gives $-2(\nabla\nabla x)^2/(192\pi^2 f^2)$ in Euclidean convention. Integration by parts uses $\int(\nabla\nabla x)^2=\int[(\Box x)^2-{\rm Ric}:Y_x]$. The Lorentzian result is $h_D=-1/3$. For the photon use [Bastianelli et al. Eqs. 3.1–3.3](https://arxiv.org/pdf/1203.1689) and $\int(\nabla F)^2=\int[2(\nabla\cdot F)^2-2\,{\rm Ric}:FF+{\rm Riem}:FF]$. In units $1/[180(4\pi)^2 f^2]$ the Dirac Ricci and Riemann coefficients are $(−26,2)$ and the two complex scalars give $(−4,−2)$. The sum gives $c_*=-1/3$ and zero Riemann remainder. Subtracting two hypers from a maximal pair yields $-10/3$ for the W pair. The long root and fundamentals have no ND derivative. Summing and projecting as in [the flat calculation](modes.md) gives

$$\eta_D-\eta_R=+\frac1{16\pi^2 f^2},\qquad
\eta_D-\eta_{00}=-\frac3{16\pi^2 f^2}.$$

[matching.py](matching.py) checks the tensor factors, moments, source expansion and arithmetic. Choice of operators, subtraction and Ward identities are analytical inputs. These assumptions are targets for an independent full curved three-point calculation.

## Why this does not finish the gravity problem

In a minimal canonical four-dimensional Einstein truncation the specific Ricci contribution to a gap would rescale its flat value by $1-f^2/(2M^2)$ with the above matching. Promoting the **conformal source** changes the problem. For example the improvement coupling $-R[(f+x)^2+Y^2]/12$ gives a Jordan coefficient $F=M_0^2-[(f+x)^2+Y^2]/6$ of $R/2$. At the vacuum $F=M^2$, transforming to the Einstein frame contributes $3F_i F_j/(2M^2)$ to the kinetic matrix, so $Z_D=1+f^2/(6M^2)$ while $Z_Y=1$. This already changes the canonical radial response at the same order. A field redefinition can move a Ricci term into matter contacts. All legs, light exchange, boundary terms and the gauge completion of the subtraction must be matched in the same frame. The rigid one-loop gap and leading throat equality are the controlled answers in their respective limits. An absolute finite-N gravity-corrected phase remains open.
