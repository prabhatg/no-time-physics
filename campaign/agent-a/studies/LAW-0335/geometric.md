# Differentiating the order action itself

[Pre-quadrature protocol](geometric-plan.md) · [Symbolic and numerical calculation](geometric.py) · [Output](geometric.log)

This independent calculation varies the geometry from which the order is drawn. It tests a homogeneous traceless spatial shear and a conformal profile. It does not assume that the inverse scalar wave operator is the tensor response.

## Ensemble and normalization

Take a slab $0<t<1$ with infinite homogeneous spatial sections and signature (−+++). Work per unit comoving spatial volume. Write $w=\sqrt{-g}$, and use a Poisson process of fixed **proper** intensity ρ. Set $\ell=ρ^{-1/4}$. The [four-dimensional BD layer combination](https://doi.org/10.1007/s41114-019-0023-1) counts the elements and then subtracts ordered causal pairs with weights 1, −9, 16, −8 for 0 through 3 intervening events. Given the endpoints the interior count is Poisson with mean z=ρV. Thus the pair weight is

$$F(z)=e^{-z}(1-9z+8z^2-4z^3/3).$$

Multiply the mean dimensionless action by $\ell_p^2$ under the convention $4\ell^2/(\sqrt6\ell_p^2)$ multiplying the layer count. The resulting functional per comoving spatial volume is

$$
\mathcal A=\frac4{\sqrt{6ρ}}\left[ρ\int_0^1 w(t)dt-
ρ^2\int_{0<a<b<1}da\,db\ w(a)w(b)
\int_{K_{ab}}d^3r\, F(ρV_{ab}(r))\right].
$$

$K_{ab}$ is the spatial reach of a causal curve from the first time to the second. V is the proper four-volume between those endpoints. This is the exact mean for this specified local BD process. No additional smearing or fit of the gravitational coupling is made. The slab, continuum embedding, intensity and normalization are inputs. We report the coefficient of ε², i.e. one half of the path's second derivative.

## Moving the light cones

Take $g=\mathrm{diag}(-1,e^{2εt},e^{-2εt},1)$. Here w=1. Write T=b−a and shift the time origin to the pair midpoint by undoing the constant midpoint shear with a spatial transform of determinant one. For the resulting $h(t)=t-(a+b)/2$, the support function of a reachable body along unit n on any subinterval of length A is

$$
\int \sqrt{e^{-2εh}n_1^2+e^{2εh}n_2^2+n_3^2}\,dt
=A+εI d+ε^2 J(p-d^2/2)+O(ε^3),
$$

where $I=\int h$, $J=\int h^2$, $d=n_2^2-n_1^2$, $p=n_1^2+n_2^2$. Causality bounds each instantaneous velocity to an ellipsoid. A maximizing curve picks the supporting velocity at each time, proving the support formula. The radial function in direction n minimizes the support in direction m divided by $m\cdot n$. Expanding this minimum gives radius $A+ε f+ε^2 g$ with $f=I d$ and $g=J(p-d^2/2)-I^2|\nabla_{S^2}d|^2/(2A)$. The angular averages of $d^2,p,|\nabla d|^2$ are 4/15, 2/3 and 8/5.

The ε² coefficient of reach volume is therefore $32π A(AJ-I^2)/15=8π A^5/45$. For the entire pair I=0. The motion of the outer integration boundary contributes exactly $8π T^5/45$ because F(0)=1. A constant shear instead has $AJ-I^2=0$ and is removable by a single spatial coordinate change.

## Varying the interval volume

At split time a+A let B=T−A. With χ denoting spatial indicators, $V(r)=\int_0^T(χ_A*χ_B)(r)dA$. The flat value is $V_0=π(T^2-r^2)^2/24$. Time reversal exchanges the two legs and flips ε, so the first-order variation is zero even before angular averaging.

For clarity, expand each radial indicator as
$Θ(A-r)+ε fδ(A-r)+ε^2[gδ(A-r)+f^2δ'(A-r)/2]$.
Here $I_A=-AB/2$, $I_B=AB/2$. For $A<(T-r)/2$ the first ball is contained in the second and the angular mean coefficient of the intersection volume is $8π A^5/45$. The opposite end gives the same integrated contribution. In the partial-overlap range $(T-r)/2<A<(T+r)/2$, define

$$
C=2A^2-A(r^2+A^2-B^2)/r,\quad
z_*=(r^2-A^2-B^2)/(2AB).
$$

The moving sphere's cap has area πC. Its derivative holds B fixed. Dividing by π, the angular mean ε² term integrated over the partial range uses

$$
2\left[(2A^3/45-AB^2/15)C+(A^2B^2/30)\partial_A C\right]
-\frac{2A^3 B^3}{15r}P_2(z_*).
$$

The factor two uses interchange of legs under the A integral. The cross term follows from the two shell convolution $2πAB/r$ and the rotational mean $\langle d(n)d(m)\rangle=(4/15)P_2(n\cdot m)$ for the traceless quadrupole, $P_2(z)=(3z^2-1)/2$. Integrating gives

$$
\overline V_2=\frac{π}{2160}(r^2-T^2)(7T^4-28T^2r^2+5r^4).
$$

The code derives this polynomial with rational arithmetic. It independently checks the full-space convolution identity
$4π\int_0^T r^2\overline V_2\,dr=2\int_0^T(8π A^5/45)(4π B^3/3)dA=8π^2T^9/8505$.
The shape terms can be read distributionally under the spatial integral. Contact at a degenerate cap adds no extra point mass at this order. At the moving outer boundary the flat interval volume vanishes quadratically.

Together these give the direct shear answer

$$
\mathcal A_{2,\rm shear}=-\frac{4ρ^{3/2}}{\sqrt6}\int_0^1(1-T)
\left[\frac{8πT^5}{45}+4πρ\int_0^T r^2 F'(ρV_0)\overline V_2\,dr\right]dT .
$$

The first term alone controls the negative dilute limit. Holding the causal regions fixed would omit that entire term.

## Conformal profile

For $g=e^{2ε(t-1/2)}η$ the cones stay fixed. Put $c=(a+b-1)/2$. In the flat interval the mean t relative to the midpoint vanishes and its variance is $σ^2=(T^2+2r^2)/60$. This follows by boosting the rest-diamond temporal and one-axis spatial variances $τ^2/60,τ^2/30$, with $τ^2=T^2-r^2$. Thus $V/V_0=1+4ε c+8ε^2(c^2+σ^2)+O(ε^3)$. Endpoint weighting gives $w(a)w(b)=e^{8ε c}$. In the pair integral replace F by the ε² coefficient

$$
32 C_t F+(40 C_t+8σ^2)z F'+8 C_t z^2 F'',\qquad
z=ρ V_0,\quad C_t=(1-T)^2/12.
$$

This averages $c^2$ over allowed midpoints. Use the remaining weight 1−T and replace the single-element integral by 2/3.

## Measured coefficients

|ρ in unit slab|Shear|Conformal|
|---:|---:|---:|
|1/16|−.000338|.270143|
|1|−.020343|.970980|
|16|−.359735|1.989448|
|256|.737051|2.838588|
|4096|.940011|2.960664|
|65536|.985290|2.990232|

For the local reference $\frac12\int\sqrt{-g}R$, shear has $R=2ε^2$ and coefficient 1. The conformal density is $3ΩΩ''$ in this reference and gives 3. Both approach those bulk values on the sampled high-density end. Shear passes the last-point 5% gate. Quadrature with 256 and 512 Gauss–Legendre nodes on each of T and r/T changed all entries by less than 1e−6 absolute. Run python -B geometric.py to reproduce geometric.log with NumPy, SciPy and SymPy.

**Scope.** The finite slab has time boundaries. Both paths change endpoint data and the conformal path changes total volume. No extrinsic-curvature counterterm was added. On a nonstationary background the second derivative along a nonlinear path can include a first-variation term. The sign change does not establish a propagating ghost. The two coefficients are homogeneous shape responses of the ensemble mean, not inverse propagators or independent measurements of G. Obtaining spacelike exchange needs the full momentum-dependent constrained Hessian about a stationary state, an inverse prescription and a check of fluctuations. No exchange spectral filter is justified by these numbers alone.
