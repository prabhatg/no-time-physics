# Curvature enters the inverse, and the path matters

[Protocol](gauge-plan.md) · [Replay](gauge.py) · [Diagnostics](gauge.log) · [Raw endpoint data](gauge.dat)

Multiply each strict past entry of [the scalar C](plan.md) by the parallel transport from sender to receiver along a prescribed causal path. Write $D=∂-iA$, $F_{uv}=∂_u A_v-∂_v A_u-i[A_u,A_v]$. For each local unitary frame change $Q_i$, the edge transforms by $U_{ij}↦Q_i U_{ij}Q_j^†$. The whole inverse transforms by block conjugation, exactly on any finite order. A pure gauge collapses by telescoping to endpoint rotations of the scalar answer. Silence outside the causal future is exact by transitivity. None of these tests selects the coupling uniquely.

## Three limits of the same covariant prescription

Let $s=0,+1,-1$ denote straight transport, a u step followed by v, and the reverse. At a receiving event with past displacements a,b, apply the [single-probe theorem](../LAW-0339/remote.md) to the smooth deterministic field $U(a,b)f(u-a,v-b)$ componentwise. Its mixed derivative at zero gives the mean-square limit of $(r+m^2)(I-C)f$. Ordered null transport acts as $e^{-bD_v}e^{-aD_u}$ on sections for $s=+1$, hence contributes $D_vD_u$, with the other order for $s=-1$. Straight transport follows one combined directional derivative and symmetrizes the cross term. The limit is

$$
L_s=\tfrac12(D_uD_v+D_vD_u)+m^2+s\,iF_{uv}/2.
$$

Only the straight path among the three is minimal for arbitrary connections. The orientation-dependent term also illustrates why requiring a symmetry exchanging the two null directions could matter. Even equal-weight averaging of the two broken transports gives minimal coupling at this derivative order, although the average need not be unitary.

## A perturbative theorem on the inverse itself

I derived this analytical extension after the initial numerical tests. It uses the scalar spectral input of this LAW and the [independent comparison proof](proof.md). For displacement $(u,v)$ from a source with first coordinate $u_0$, set $A=uv>0$, $k=J_0(2m\sqrt A)$. At prescribed comparable probes, the normalized off-diagonal inverse has the following **coefficientwise** limits in probability under the same smearing and sampling hypotheses as that proof.

* For U(1), $A_u=0$, $A_v=B u_{\rm site}$, the coefficient of B at zero is
  $i(u_0v+A/2)k+s(i/2)∂_{m^2}k$.
* For SU(2), $A_u=λ X$, $A_v=λ Y$, with Pauli matrices X,Y,Z, the linear coefficient is $i(uX+vY)k$. The coefficient of $λ^2$ is
  $-(u^2+v^2)kI/2+s\,i Z∂_{m^2}k$.

These are also limits of the inserted Poisson mean coefficients. In particular $∂_{m^2}k=-A$ at zero mass. The shifts in the inverse agree in sign and magnitude with the curvature terms in $L_s$. There is no uniform remainder bound here for fixed nonzero B or λ.

**Proof.** Integrate over chains from the source to the probe as in the scalar comparison. Write $(a_j,b_j)$ for the consecutive displacements in propagation order. The Abelian phase divided by B is exactly

$$
u_0v+A/2+\tfrac12\sum_{j<l}(a_j b_l-b_j a_l)+\tfrac s2\sum_j a_j b_j.
$$

In the ordered SU(2) product, $XY=iZ$ and $YX=-iZ$. Expanding through degree two gives the displayed scalar quadratic term, plus $iZ$ times the last two sums without the factors 1/2. Reversing the list of displacements preserves the scalar integration measure, limits and edge factors, and cancels the antisymmetric sum. At fixed r the chain series is absolutely summable also with these bounded insertions.

Use causal convolution on the positive quadrant, $P(t)=1-2t+t^2/2$, and define

$$
T_r(a,b)=2r^2e^{-rab}P(rab),\quad M_r=abT_r,\quad
R_r=((r+m^2)δ-T_r)^{-1}=δ/(r+m^2)+k_r .
$$

Here $k_r$ is exactly the normalized scalar strict Poisson mean. In each chain, marking one edge by its area yields $R_r*M_r*R_r$, including the end contacts. This follows directly by expanding the two inverses around their contact terms. We show that this expression is uniformly bounded on the unit box and tends to $-k*k=∂_{m^2}k$ at each fixed positive displacement. The last identity follows by differentiating the continuum scalar resolvent $1/(pq+m^2)$ in double Laplace variables.

By the scalar spectral result, $k_r$ is a positive mixture of $J_0(2\sqrt{t A})$ with mass at most two, and tends pointwise to k for $A>0$. In particular the kernels are bounded. They are uniformly Hölder under **relative area dilation**, $|k_r((1-h)A)-k_r(A)|≤C\sqrt h$ for $0≤h≤1$. Indeed $|J_0(z)|+|J_1(z)|≤C/\sqrt z$ for $z≥1$ by the usual Bessel asymptotics. For $h≤1/2$ the derivative and value bounds give $C\min(h\sqrt z,1/\sqrt z)$ for large z, and the small arguments and larger h are immediate. Thus $H_r=k_r*k_r$ has the same bound for relative decrease in either coordinate, by rescaling its convolution integral to the unit square. It also carries a bounded area prefactor.

For $M_r*H_r$ set $a=ux,b=vy,L=rA$. The scaled weight is $2L^2xyP(Lxy)e^{-Lxy}$. Its total mass is $-1+(1+L+L^2)e^{-L}$, and its signed x marginal is $L^2 x(1-Lx)e^{-Lx}$, likewise in y. Replace $H_r(u-a,v-b)$ by its corner value plus the two single-coordinate differences. Their integrated errors are $O(L^{-1/2})$ for $L≥1$ by the signed marginals and relative Hölder bound. The remaining mixed difference is bounded by $C\min(\sqrt x,\sqrt y)≤C(xy)^{1/4}$. Its absolute integral is $O(L^{-1/4}(1+\log L))$ by $t=Lxy$. At $L≤1$ all terms are bounded directly. Therefore the limit at fixed positive displacement is $-k*k$, using dominated convergence for $H_r$. The one-contact terms are $O((1+\log(1+r))/r)$ by integrating the absolute scaled weight against bounded $k_r$. The double-contact term is $O(1/r)$ since $|M_r|≤Cr$. This proves the claim.

Finally represent the truncated Taylor series of each edge by upper triangular block matrices with diagonal $U_0$, first superdiagonal $U_1$ and, for SU(2), second superdiagonal $U_2$. Multiplication is truncated series multiplication. These deterministic marks are uniformly bounded. The argument above bounds their mean inverse blocks uniformly even for small A. The matrix extension of the comparison proof now applies and gives the claimed coefficient limits. This last step does not require interchanging a derivative with a probabilistic limit.

**Exact finite check.** Under a [supplementary protocol](gauge-coeff-plan.md), [gauge_coeff.py](gauge_coeff.py) multiplies truncated edge coefficients including both Pauli cross terms and independently sums scalar chains with an area mark. Each pair of reversed orders cancels the antisymmetric remainder exactly, across all 874 permutations with zero through six interior points at each of two mass shifts. On individual six-point orders the remainder is nonzero in 616/720 cases at either shift. This is a check of the reversal argument, using supplied rank coordinates and no continuum approximation. The [log](gauge_coeff.log) uses unnormalized inverse entries for the remainder before division by b. Run `python -B gauge_coeff.py > gauge_coeff.log`.

## Finite-field tests

For unit impulse at the origin, impose the parallel transports on the two outgoing null boundaries. The continuum retarded candidate is the resulting interior solution times both step functions. The mixed derivative produces the point impulse and the covariantly constant boundary values cancel the single-boundary distributions. In U(1) use $g=e^{iBA/2}h(A)$ with $h(0)=1$ and

$$
A h''+h'+(m^2+s i B/2+B^2 A/4)h=0 .
$$

At $B=4$, zero mass, endpoint $(1,1)$ the amplitudes are $e^{2i}J_0(2),1,e^{4i}$ respectively. Even their intensities distinguish straight (.05013) from either broken path (1). For SU(2) at $λ=1$ the interior equation is $g_{uv}=iXg_v+iYg_u-(m^2 I+s iZ)g$. At zero mass the two ordered solutions are $e^{iuX}e^{ivY}$ and $e^{ivY}e^{iuX}$ respectively. The calculation propagates the first basis vector. The series through degree 26 in each coordinate passes an independent integral-equation quadrature check at the endpoint to $1.5×10^{-14}$ across both groups and masses.

For each solution apply the exact inserted Poisson **mean operator** at the endpoint, $(r+m^2)g-\int T_r U g_{\rm past}$. This smooth test inserts the receiver only. At $r=65536$ all twelve norms are below .00047 and smaller than at 16. Wrong-path differences on the straight solution agree with $s iF_{uv}g/2$ within .00060. The largest constant-section error is .00403, including the Abelian minimal term $-2i$ in this gauge. Doubling Gauss–Legendre panel resolution from 32 to 64 changes results by less than $4.1×10^{-8}$. The exponential tail beyond $rab=64$ is omitted. These are floating-point consistency checks.

In contrast, the actual **finite inverse** misses the .05 absolute error target in every sample mean at n=1024 ($r≈5.66$). Each mean decreased from n=64, with several nonmonotone intermediate results. Entries are mean Euclidean endpoint errors against each path's own candidate over 12 iid orders, with one standard error. All paths and fields use the same points at each n.

|Group|$m^2$|Straight|u then v|v then u|
|---|---:|---:|---:|---:|
|U(1)|0|.130 ± .025|.901 ± .027|.916 ± .027|
|U(1)|1|.056 ± .010|.536 ± .012|.544 ± .011|
|SU(2)|0|.199 ± .015|.400 ± .028|.391 ± .026|
|SU(2)|1|.169 ± .008|.206 ± .007|.192 ± .008|

The smallest paired excess error over straight is .0234 ± .0116 for SU(2), unit mass, v then u. Sampling uncertainty limits any population ranking or threshold inference. The frame and pure-gauge controls agree within $3×10^{-15}$ and the interior source has exact silence outside its future. Run `python -B gauge.py > gauge.log` in this directory to regenerate both output files.

The supplied fields, representations, path choices and normalized mass are inputs. The order supplies interval counts and causal support. Both durations and lengths in these tests use a prescribed null coordinate square and density. A fundamental metric yielding the same records remains allowed. Neither charge quantization, dynamical Yang–Mills theory nor nuclear binding follows from transporting a probe in an external field.
