# Why equal axes help and what happens when they differ

**A common speed follows from a common regular second-order tensor for gapless modes.** Axis reflections kill the cross terms. Axis permutations equate the diagonal entries. Continue the chosen temporal momentum to iE. Each such inverse then starts with $Z(-E^2+|k|^2)$, independent of Z. For a vector this statement applies on the physical transverse subspace given the usual local gauge-invariant quadratic form. For a fermion it applies to the squared leading Dirac symbol. This argument requires regularity, a gapless point and the symmetry of the state. Thermal boundary conditions, plates and massive on-shell expansions do not have those hypotheses. A microscopic axis postulate can protect equality without a speed fit. A partial order does not on its own supply four equivalent axes.

## Three independent perturbations

1. In the Wilson operator multiply all spatial hoppings, including their diagonal Wilson terms, by η. Bare time hopping stays one. At $h=\log(1+m_f)$ the free small-k coefficient is $c_f^2=h e^{-h}(η+η^2/\sinh h)$. It gives .997177 for the speed at η=1 and .806384 at η=.8. A massive packet has zero group velocity at rest. The speed here is the coefficient after rest subtraction.
2. On temporal faces change just the scalar hops and corresponding diagonal terms on the two temporal edges to λ. Let $D=1+λ+x^2$. The determinant is $(D^2-1-λ^2)^2-2λ^2(1+\cos φ)$ by expansion around the four-cycle. After removing constants this gives $b_t=(D^2-1-λ^2)^2/(2λ^2)-1$ and $K_t=1/(b_t-1)$. Spatial faces keep λ=1. The squares have no independent propagating speed.
3. The unmodified model has no independent bare photon. To perturb one separately we explicitly add $J_s(1-\cos φ)$ on spatial faces and $J_t(1-\cos φ)$ on temporal faces, $J_s=1, J_t=1/.9^2$ in the rival. Its isolated speed is .9. A free photon parameter in the primary would count the induced term twice.

[Flow data](flow.log) at x=.10652. For the compact face reduction, use the [size protocol](flow.md), two starts and a delete-block error on $\sqrt{h_s/h_t}$. This measures response anisotropy, with finite-size and topological errors. It is not a pole fit or a Wilsonian renormalization map.

| inputs | L4 | L6 | L8 |
|---|---|---|---|
| symmetric | .9984 ± .0024 | 1.0001 ± .0035 | 1.0006 ± .0032 |
| λ=.5 | 1.1574 ± .0031 | 1.1688 ± .0032 | 1.1542 ± .0044 |
| λ=.5, extra cosine | 1.0995 ± .0015 | 1.0995 ± .0012 | 1.0992 ± .0015 |

There is no approach to equality within 1%. On L4 none of these streams accepts a winding move. Use no extrapolation to an infrared fixed point from those sizes.

## Momentum dependence with the Wilson determinant

For the flat action differentiate $-\log\det D_W$ twice at an x-polarized link with external momentum q along another axis. In the Clifford trace let $d=(η\sin p_1,η\sin p_2,η\sin p_3,\sin p_4,M)$ and $M=m_f+\sum_i t_i(1-\cos p_i)$ with $t=(η,η,η,1)$. Set $v=\partial_x d$, $R=d^2$, and ± for $p±q/2$. The second variation is
$$
 Π(q)=4\int_{BZ}\frac{d^4p}{(2π)^4}
 \left[\frac{2(v·d_+)(v·d_-)-η^2 d_+·d_-}{R_+ R_-}
 -\frac{d·\partial_x^2d}{R}\right].
$$
The contact term cancels the zero-momentum current susceptibility by periodic integration. Evaluate the subtracted curvature $[Π(q)-Π(0)]/[4\sin^2(q/2)]$ separately for a spatial and temporal q. The zero-q derivative in [infrared.py](infrared.py) is analytic before quadrature. [flow.py](flow.py) compares q=1,.5,.125,.03125,.00390625 with graded 22,32,40 point product rules per axis. At η=.8 and $m_f=.1$, small-q spatial and temporal contributions are .03135 and .04766. Transverse time and space inverse coefficients are $A=K_t+J_t+Π'_t$ and $B=K_s+J_s+Π'_s$. At λ=.5 with the extra cosine, $\sqrt{B/A}$ falls from 1.18556 to 1.18455, while the carrier secant rises from .65747 to .80638. At equal axes the field ratio is exactly 1. Finite q reports ratios of Euclidean responses. Only the leading local terms can be continued this way to infer a speed.

## A conditional route to equality that loses charge strength

Even after separating the masses there is another obstruction to a naive massless limit. Near the single small-p Wilson corner, rescale spatial momenta by η. The integration measure contributes $η^{-3}$, two spatial vertices give $η^2$, and two spatial derivatives give another $η^2$ for B only. For η=1, combining two continuum denominators with parameter u, shifting p and subtracting at q=0 gives the logarithmic part
$$
 8\int_0^1 u(1-u)\,du
 \int_{m_f\ll |p|\ll1}\frac{d^4p}{(2π)^4 |p|^4}
 =\frac{\log(1/m_f)}{6π^2}.
$$
Irrelevant Wilson terms soften the infrared degree and the remaining corners are gapped. At fixed carrier anisotropy the leading increments obey
$$
 A\mapsto A+ℓ/η,\qquad B\mapsto B+ηℓ,\qquad
 c_g^2-η^2=\frac{B-η^2 A}{A+ℓ/η},
 \quad ℓ=\log(m_{old}/m_{new})/(6π^2).
$$
Thus the leading log leaves $B-η^2 A$ unchanged. For unequal initial speeds exact locking at finite ℓ fails. As ℓ diverges both the speed mismatch and the electric coefficient $1/(4π A_{new})$ vanish. The proportionality is exact in this truncation. The [Lean identity](Ground.lean) uses cleared integer variables, [Z3](guards.log) handles positive real coefficients. Neither proves the logarithmic approximation in the compact dynamics.

[Infrared scores](infrared.log). With η=.8 the last mass decade down to .00001 gives 1.00123 and 1.00119 times the predicted increments. For λ=.5 and the extra cosine the speed falls only to 1.17685. Formally extending just that log from the endpoint would require about **10168 further mass decades** to get within 1%, with $4π A$ around 6319. This is an illustration of how slow the truncation is, not a physical scale prediction. Holding x fixed does remove the earlier $1/x^2$ divergence from *lowering the carrier mass*. It leaves logarithmic screening in the zero-momentum Hessian. This order of limits takes q→0 at each positive bare mass. Physical Wilson mass renormalization, fermion self-energy, running η, finite probe frequency, compact defects, additional charged sectors and non-Abelian effects can change the inference. No claim of universal impossibility.

## Statistics, high flux and residual checks

Replacing the square boson by a scalar Grassmann integral gives Fourier weights proportional to $(2b,-1,-1)$ on 0,±1. A single unit flux on a grounded link or a unit winding around an odd periodic spatial cycle is negative. Positive spatial multiplication preserves a negative direction by congruence in that gauge reduction. On a closed even square the four negative factors multiply to a **positive** number. A single such square would miss the failure. Neither this control nor the positive bosonic coefficients prove uniqueness of the microscopic matter content. Each corner mass is an input to an isolated four-site integral. In zero flux its eigenvalues are $x^2,x^2+2,x^2+2,x^2+4$ with six independent complex rings per periodic site. There is no four-dimensional scalar particle pole or six Klein–Gordon species implied by that count.

For a change of flux by a signed plaquette the electric cost is $a\sum_j(|E_j+s_j|-|E_j|)$. A uniform nonzero same-sign chamber has zero cost for elementary redistributions, but repeated magnetic shifts leave that chamber. The [fixed-winding calculation](field/README.md) at .10652 finds secants .29385, .21789, .11817, .05285, .01844 for mean flux 0,2,5,10,20. The first pole retains magnetic weight at each tested field. Suppression survives. Exact finite-field freezing does not in this ring. A field along only one axis still leaves the two initially zero transverse links with positive cost. Neither the ring nor the hot-start runs test the general strong-field vacuum with dynamical charges.
