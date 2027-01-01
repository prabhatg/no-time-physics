# Why a charged signal at one link does not establish a particle

[Decision record](bridge-gate.md) · [Code](bridge.py) · [Results](bridge.log) · [LAW-0508 source analysis](../LAW-0508/insertions.md)

The lead specified the ensemble, the change of source and the challenge of comparing a mass response to propagation. This independent check derives two short-distance sum rules and tests path dependence and the overlap of sampling measures. The numerical protocol precedes the Haar draws. Extra flux, sum-rule and curvature checks are exploratory.

## Which propagator?

Use the [LAW-0507 hop](../LAW-0507/flux.md) with V sites and $N=4V$ spin and site components. Lengths are link counts. Write $T_j v(x)=U_j(x)v(x+\hat j)$, $G=\gamma_5$, $P_j^\pm=(I\pm\gamma_j)/2$ and

$$B=3I-\sum_j(P_j^-T_j+P_j^+T_j^\dagger)=QR,\qquad R=|H|,\quad H=GB,\quad Q=G\,{\rm sign}(H).$$

For $D_m=I+Q+m(I-Q)/2$, the ensemble is $w_m=|\det H|\det D_m$ against product Haar measure, with $Z(m)=\int w_m$. Select **D** for the matter propagator. For Grassmann action $\bar\psi D_mR\psi$, the change $\chi=R\psi$ gives a determinant factor $\det R$ in the measure and $\langle\chi\bar\psi\rangle_U=D_m^{-1}$. This changes the physical source. A local instrument coupled to $\psi$ need not realize it. Locality of the dressing on rough links and positivity of the full theory require separate arguments.

Let $c_0,c_1$ denote the constant and linear coefficients of $w_m$ and $J=|\det H|\,{\rm adj}(D_0)$ the unnormalized source. Ignore the null set of singular H. Denote $D_0$ by D.

* On $c_0>0$, $J=c_0(I/2+K)$, $K^\dagger=-K$ and $GKG=-K$. Indeed $Q$ is unitary and $GQG=Q^\dagger$, so $D^{-1}+D^{-\dagger}=I$. Thus K has zero spin trace on **every** site block. For separated endpoints the scalar trace vanishes even with a link-only Wilson line between them.
* With exactly one zero mode v of D of unit norm, $J=c_1vv^\dagger$. D is normal, the zero eigenvalue changes to m and all other eigenvalues have nonzero product. The kernel is invariant under G, so v has definite chirality. Every vector spin trace of J vanishes because each $\gamma_j$ flips chirality and parallel transport preserves it.
* With two or more zero modes both J and $c_1$ vanish.

Thus **all** the linear mass derivative comes from sectors contributing zero to this massless vector signal. Conversely the separated scalar signal comes entirely from those sectors. These statements hold with arbitrary bounded link-only probes. Either signal alone is insufficient evidence of a propagating mass pole.

## Two uniform short-path sum rules

**Scalar.** Assume $Z'(0)>0$. For a straight path of k links define $C_k$ to be the average of $\Re\langle v,T_j^k v\rangle$ over directions and the normalized $c_1$ measure. For separated endpoints this equals the corresponding scalar trace of J integrated and divided by $Z'(0)$ with a sum over starting sites. The physical normalization by $Z(0)$ and by V instead gives $C_k Z'(0)/(V Z(0))$. The prefactor remains unknown. For paths closing on the same site the $c_0 I/2$ contact must be removed.

Since $Qv=-v$, taking the real part of $\langle v,Bv\rangle$ two ways gives $3-\sum_j\Re\langle v,T_j v\rangle=-\langle v,Rv\rangle$. Therefore
$$4C_1=3+\mathbb E_{c_1}\langle v,Rv\rangle>3,\qquad C_2\ge2C_1^2-1>1/8.$$
The second inequality averages $\cos(2\theta)=2\cos^2\theta-1$ over each unitary spectral measure and applies Jensen. These bounds permit decay over longer distances. They express rigidity of the indexed mode conditional on that sector.

A local gauge connection limits saturation. Write $u_j=\Re\langle v,T_jv\rangle$. Then
$$\tfrac12\|[T_i,T_j]v\|^2=\sum_x(1-\Re U_{ij}(x))\,\|v(x+\hat i+\hat j)\|^2\le 8(2-u_i-u_j).$$
Expand the commutator as $(T_i-I)(T_j-I)-(T_j-I)(T_i-I)$ and use $\|T_i-I\|\le2$ and $\|(T_j-I)v\|^2=2(1-u_j)$. This concerns flux near the mode in the **derivative** ensemble. An unrelated vacuum plaquette average cannot replace it.

**Vector.** On any invertible D background with periods at least two, let
$$W=\frac1{4N}\sum_j\Re\,{\rm Tr}\,\gamma_j T_j D^{-1}.$$
Because $D^{-1}Q=I-D^{-1}$, $\Re\,{\rm Tr}\,D^{-1}B={\rm Tr}\,R/2$. Expanding B instead gives $3N/2+4NW$. The scalar part of each hopping trace vanishes by separation, and forward and reverse vector terms combine using $K^\dagger=-K$. This proves
$$W=\tfrac18({\rm Tr}\,R/N-3),\qquad 0\le W\le(\sqrt{13}-3)/8.$$
Here $\operatorname{Tr}\,R\ge\Re\,{\rm Tr}\,B=3N$ and $\operatorname{Tr}\,R^2=13N$ by orthogonality of shifts in the trace and complementary spin projections. Even when a direction has period two the projections kill cross terms in this second moment.

When **all periods are at least three**, no two-step forward path closes and reverse projections annihilate each other. Hence $\Re\,{\rm Tr}\,B^2=9N$ and $\|B-B^\dagger\|_F^2=8N$. Further,

$$8N\le4\|B-R\|_F^2=4\,{\rm Tr}[(2I-Q-Q^\dagger)R^2]\le56({\rm Tr}\,R-3N),$$

using $0\le R\le7I$ and $2I-Q-Q^\dagger\ge0$. Thus **$W\ge1/56$** for every such background. This bound passes through any averaging on the occupied measure, even extremely rough fields. Both sum rules show why observing a nonzero short-path signal can be misleading.

## Bounded bridge and explicit stress test

For $0<h\le2$, each eigenvalue with $|z|=1$ obeys
$$|D_h(z)|^2=|1+z|^2+(h^2/4)|1-z|^2\ge h^2.$$
In the eigenbasis of Q each eigenvalue of J divided by $w_h$ is the product of all but one D eigenvalue divided by the product of all $D_h$ eigenvalues. Thus $\|J/w_h\|\le1/h$ on both sides of an index jump. Similarly $0\le c_0/w_h\le1$ and $0\le c_1/w_h\le1/h$ by the split. This removes an inverse-matrix variance problem. It does not guarantee adequate coverage of either sector.

The evaluator samples independent Haar proposals U and computes $a=w_1$, $r=c_0/w_1$, $X=J/w_1$ in two steps, rescaling a by a common factor to prevent overflow. For a linear functional F on X estimate $\int F(J)/Z(0)$ by $\sum a F(X)/\sum ar$. The intermediate $w_1$ cancels algebraically. These are direct Haar draws with a bounded conditional estimator, not draws from equilibrium under $w_1$. For each column use the standard error of the mean of $a[F(X)-\hat f r]/\overline{ar}$, with shared weights for paired contrasts. This describes observed sampling variation only. Rare unsampled events can dominate. The effective sample size is $(\sum w)^2/\sum w^2$.

| Periods | Haar draws | ESS h=1 / m=0 | Straight vector, direction 4 | Three-link staple, same endpoints | Paired difference |
|---|---:|---:|---:|---:|---:|
| 2,2,2,2 | 160 | 23.72 / 24.48 | .05191 ± .00170 | .00176 ± .00300 | .05015 ± .00308 |
| 2,2,2,4 | 64 | 14.92 / 15.13 | .04132 ± .00012 | .00022 ± .00129 | .04110 ± .00122 |

The vector entries use $\Re\,{\rm Tr}(\gamma_4 T_{\rm path}X)/N$, where the staple steps are $+1,+4,-1$. Twisted flat controls give .13502 and .10258 respectively, with identical straight and staple values. On the longer torus the two-hop vector is .00714 ± .00027. The larger volume fails the ESS criterion. The shorter one has a maximum weight share .118 and only nearest separated points along this direction. Equal endpoints with different readings reveal path dependence. Comparing the volumes is a finite-size stress test only. Fitting a mass or claiming universal propagation from them would be unjustified.

For the plaquette sum P of real elementary oriented loops, use an external bounded probe $e^{\kappa P}$ at fixed volume. Differentiate the normalized one-hop signal at zero. The estimator is $\hat d=\sum a(F(X)-r\hat f)(P-\hat P)/\sum ar$ with $\hat P=\sum arP/\sum ar$. The paired influence term is $a[(F(X)-r\hat f)(P-\hat P)-r\hat d]/\overline{ar}$. Response estimates .01024 ± .00945 and .00399 ± .00095 agree with symmetric finite differences at $\kappa=\pm10^{-5}$. Neither supplies a reliable infinite-volume flux response. This tilt does not differentiate the sign kernel and needs no missing surface term. A link-phase second derivative would still need the [LAW-0508 contact](../LAW-0508/insertions.md). No magnetic helicity modulus or photon pole is measured here.

All 224 Haar draws have index zero. Thus the observed derivative contribution of zero has **no inferential value**. As a separate positive control, put one unit of uniform flux through each of planes 12 and 34 on periods $(2,3,2,3)$, with link angles $A_{j+1}=2\pi x_j/6$, $A_j=-2\pi x_{j+1}\mathbf1_{x_j=1}/3$ for one-based $j=1,3$ and coordinates starting at zero. The numerical index is −1, minimum $|H|=.082074$, $c_1/w_1=.20764$, vector zero, and $C_1=.77359$, $C_2=.42789$ on this field. The 34 staple scalar is .38680 versus .77359 straight. The 14 staple gives the same as straight, as expected from zero 14 flux. This numerical check is distinct from the [certified crossing](../LAW-0508/source.md). Gauge transformations, a finite-mass cofactor limit, chirality, one $3^4$ vector control and split halves are in the replay. For periods two the two opposing directed hops to the same neighbor must be **added**, a potential implementation error.

**Open test.** Increase all transverse sizes, sample index sectors separately with overlap checks, compare Wilson-line and Coulomb dressings at matched endpoints and test spectral positivity of the gauge-invariant observables. The normalized scalar bound might coexist with a vanishing derivative density and the short vector bound might coexist with confinement.
