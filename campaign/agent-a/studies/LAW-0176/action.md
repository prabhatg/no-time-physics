# Which loop action approaches a field strength?

**CONDITIONAL boundary of this calculation.** A compact trace and a causal pattern need no background time. Calling their limit Maxwell or Yang–Mills is a comparison with a smooth continuum field, which does. This section separates the order functional from the hidden evaluator. For other causal-set holonomy proposals see [Sverdlov](https://arxiv.org/abs/0807.2066). No claim to priority is made.

## Two shapes suffice in a marked cell

**VERIFIED obstruction.** Real trace deficits are nonnegative. A sum with one common sign cannot approach the Lorentzian kinetic invariant with both signs. A diamond with tips p,q and two incomparable internal points x,y produces the loop p,x,q,y,p. For a constant weak field the phase is half the contraction of the field with $(x-y)\wedge(q-p)$ in the parallelogram convention. In the tips' rest frame only the electric part appears. No adjustment of the scalar coefficient of this one shape can measure a static magnetic field in that frame.

**CONDITIONAL test law.** Assign the deficit $D=2d-2\Re\mathrm{Tr}(U_{\rm loop})$, with d the representation dimension. Use either the two-point interior above, or a three-point interior where both incomparable points precede a third point z. The latter compares p,x,z,q with p,y,z,q. The common final edge cancels. All other arrangements contribute zero. In a Poisson cell of design mean 3 the multiplicity probabilities for 2 and 3 are equal to $P=4.5e^{-3}$. On an individual cell use the corresponding deficit divided by P. This presumes a region selection protocol with that mean. Finding such cells autonomously without selection bias remains open. The fundamental trace expectation of the [shared preparation](shared.md) transfers with its known factor after zero-field subtraction. The scored classical trace is that response divided by the known factor. It also gives the external prescribed-link control.

**VERIFIED moment derivation.** In spacetime dimension D use unit diameter and normalized measure on the flat interval. With s the squared interval from p and r the spatial radius, write
$$
I(j,l)=\mathbb E[s^j r^{2l}]
={D(D-1) j!(D-2+2l)!\over (D+2j+2l)4^l (j+D-1+2l)!}.
$$
This follows from null coordinates $v=t+r$, $u=t-r$ where v and u/v have independent beta distributions with parameters (D,1) and (1,D−1). For an electric component, the unrestricted variance of a coordinate is $b=D/[4(D+1)(D+2)]$, with central time variance $a=1/[2(D+1)(D+2)]$. Subtract twice the comparable region by first fixing the later point y. The inner fraction is $s^{D/2}$ and the conditional squared separation per axis is $bs+(a+b+1/4)y_i^2$ by boosting the inner diamond. The phase factor 1/2 then gives
$$
c=\tfrac12[b-bI(D/2+1,0)-(a+b+1/4)I(D/2,1)/(D-1)].
$$
Thus $c_2=5/288$ and $c_4=17/1050$. In four dimensions, conditioning on z in the second shape gives volume factor $s^4$ for the two earlier points and squared area factor $s^2$. The electric square in the tilted frame averages to $E^2+(2/3)(r^2/s)(E^2+B^2)$. With three choices of z the two constants are $3I(6,0)=1/112$ and $2I(5,1)=1/3360$.

**VERIFIED conditional mean.** Denote by X and Y the two conditional mean deficits per diameter to the fourth, including the zero arrangements in their respective multiplicities. At small diameter on a smooth field, using Hermitian generator normalization $\mathrm{Tr}(T_aT_b)=\delta_{ab}$,
$$
X=c_4 E^2,\qquad Y={c_4\over3360}(31E^2+B^2),\qquad
{32X-3360Y\over c_4}=E^2-B^2 .
$$
In 1+1 use $X/c_2$. For a smooth non-Abelian connection, expansion of parallel transport around a small closed polygon gives the curvature including its commutator at order two in diameter. The trace deficit starts at order four. At fixed marked shape the next errors vanish with the diameter. This is a local mean comparison. Integrating a density still requires an unbiased cover. The four-dimensional cell action needs no individual diameter input since volume and area squared scale alike. The two-dimensional integrated action needs a scale, here only the assumed ensemble count convention. The absolute coupling remains free.

**VERIFIED numerical stress test.** [Moments](moments.log) · [sample code](sample.py) · [all scores](sample.log). Each interior multiplicity uses 64 independent batches of 16384, reused across field choices and diameters. Other Poisson strata contribute exactly zero. Counts can be reconstructed from the hit fractions in the four cells files. For U(1) use the fundamental. For diagonal SU(2) and SU(3) use respectively $(1,-1)/\sqrt2$ and $(1,1,-2)/\sqrt6$. The noncommuting case uses two normalized Pauli generators, also embedded in SU(3), with curvature norm squared 2. Electric and magnetic signs reverse between 1+1 and the spatial magnetic example in 3+1. The boosted comparison uses E=5/4, B=3/4, crossed. Pure gauge closure holds to 2e−14.

| Infinitesimal 3+1 probe | Single shape | Signed estimate ± one standard error | Target |
|---|---:|---:|---:|
| Electric |1.0007|.8687 ± .2875|1|
| Magnetic |0|−1.0092 ± .0124|−1|
| Crossed null |1.0007|−.0648 ± .3109|0|
| Boosted |1.5636|.8607 ± .4669|1|

**REFUTED precision claim.** The two terms nearly cancel for electric fields. At the frozen .05 tolerance 30 of 43 rows in four dimensions and one of 13 in two dimensions fail, counting correlated probes separately. A large Monte Carlo error does not invalidate the analytic mean. The null and boosted measurements are particularly noisy. The [single-cell success rates](readout.log) are about .208 in 3+1 and .112 in 1+1. Shrinking a cell at fixed count does not suppress its relative noise.

## Can we remove the preferred cell?

**CONDITIONAL stronger test.** At an origin p sum the same elementary trace over every future endpoint q. Accept exactly $n=k+2$ interior events forming a two-element fork followed by k totally ordered points. Other internal relations disqualify the shape. Use a signed constant per k. No time or distance goes into selection. To test the local density compare a portion of flat spacetime extending to age T at fixed T and increasing density ρ. T belongs solely to the evaluator. This calculation concerns the bare action on smooth test configurations, not the expectation of a second vacuum state. It cannot establish locality of the quantum theory.

**VERIFIED reduction in 3+1.** Put $z=\rho\pi\tau^4/24$ for endpoint proper separation τ, $H=T(\rho\pi/24)^{1/4}$. The volume element is $4\pi\tau^3\sinh^2\eta\,d\eta\,d\tau$ after angular averaging. With k positive let the fork close at the point y of dimensionless squared distance s from p and squared distance h from q inside the unit interval. Write $I_{abl}=\langle s^a h^b r^{2l}\rangle$, $b=2k-2$. The tail above y has volume fraction $h^{2}$ and ordering probability for a specified sequence $P_k=\prod_{i=0}^{k-2} I_{0,2i,0}$ by recursion. Then
$$
A_k=I_{6,b,0},\qquad B_k=\tfrac23 I_{5,b,1},\qquad
b_k=B_k/(A_k+B_k),\quad d_k=2(1+b_k)/3 .
$$
For k=0 take A=1, B=0, P=1. The Poisson factorial cancels the $n!/2$ choices of ordered tail and unordered pair. Given normalized moments $w_k$ the raw action coefficient per accepted shape is
$$
{\pi\over36}\,{2w_k\over c_4 P_k(A_k+B_k)(k+3)!}.
$$
Sum per origin times ρ to test the density. Its leading electric and magnetic coefficients are the real and imaginary parts respectively of
$$
16\int_0^{H^4}e^{-z}\sum_k{w_k z^{k+3}\over(k+3)!}
\big[(1+i b_k)J_2+(1+i)d_k J_4\big]\,dz,\qquad
J_m=\int_0^{\mathrm{acosh}(H/z^{1/4})}\sinh^m u\,du.
$$
No imaginary action is intended. For $X=H/z^{1/4}$ the two integrals have expansions
$$
J_2=X^2/2-1/4-\log(2X)/2+O(X^{-2}),\qquad
J_4=X^4/4-3X^2/4+9/32+3\log(2X)/8+O(X^{-2}).
$$
The two log coefficients in brackets are opposite, equal in magnitude to $(1-b_k)/4$. The integral of log z against a normalized gamma density is the harmonic number $H_{k+3}$ minus Euler's constant. The expansion can be integrated by splitting at $z=H^2$ and bounding the remaining exponential tail.

**VERIFIED exact solution.** With $n=k+2$, $s_n=\Gamma(n+3/2)/[\sqrt\pi (n+1)!]$, annihilate the five rows
$$
d_k/(n+1),\quad s_n,\quad d_k s_n,\quad 1,\quad d_k,
$$
and normalize $\sum w_k(1-b_k)H_{n+1}=1$. Only four rows are independent. The first working consecutive support is k=0 through 4 with
$$w=(420,-2945,20995/3,-6900,7280/3).$$
[Quadrature](bulk.log) at H=20,200,2000 gives (1.00794,−1.00304), (1.000079,−1.000030), (1.00000079,−1.00000030). The original six-shape design separately nulled the magnetic harmonic row, which is unnecessary. In 1+1 the boost leaves E invariant. With $z=\rho\tau^2/2$, $H=T\sqrt{\rho/2}$ use the difference of gamma weights $z^4/24-z^5/120$ times $10e^{-z}\mathrm{acosh}(H/\sqrt z)$. The leading log cancels and the next term gives one. In terms of the two actual shapes the coefficients multiplying the density sum $\rho^2\sum D$ are $10/(8 c_2\,24/2)$ and $-10/(8 c_2(3/25)\,120/6)$. The physical units are supplied by event volume. This is a constant quadratic-field test only.

**REFUTED naive finite-strength extension in 3+1.** At large boosts even a compact phase with flux of order $T\tau$ has hazardous higher powers after summing. The original six-shape stencil leaves a nonzero pure magnetic quartic moment [3615975/165376](tail.log). A stronger ten-shape screen cancels the leading quartic and sextic rows. In [tail.py](tail.py) these are the $\sinh^4\eta$ fourth-power term with the two surviving gamma factors, the $\sinh^2\eta$ term with the second factor, and the $\sinh^6\eta$ sixth-power term. In the mixed fourth power the additional angular row is light(2) minus 4/5 of next4. The weights are extremely large. A simpler exploratory control replaces the deficit by $3D(U)/2-3D(U^2)/20+D(U^3)/90$. In each eigenangle this keeps the quadratic and eliminates fourth and sixth powers. For constant commuting fields the remaining eighth-order contribution is bounded by a constant times $\rho^2\int \tau^3 e^{-z}\mathrm{poly}(z)(T/\tau)^2(T\tau)^8d\tau=O(T^{10}/\sqrt\rho)$. No uniform infinite-age or noncommuting result follows.

## A decisive locality failure

**REFUTED for any nonzero finite choice of these stems.** Take the *quadratic* response to a spatially uniform electric field varying as $t^j$ from p, j positive. Its local density at p is zero. In the large boost region each inner fork is long in one null direction. Its closing time is proportional to the longitudinal fraction $v=t_y+r_y\mu$ of the endpoint time, where μ is uniform on [−1,1]. The leading squared flux is proportional to the inner proper diameter squared times closing time to the power $2j+2$. To see the scaling, choose a transverse potential proportional to $t^{j+1}$ and integrate along each straight edge. Longitudinally collinear displacements cancel around the loop. Transverse displacements scale as the inner proper diameter. The residual is nonzero on an open set of transverse forks for every j. The normalized inner shape and its axis are independent of the outer tail. Averaging orientations gives a common positive factor. The squared time and proper factors supply $s\,v^{2j+2}$ in addition to the interior probability $s^4$. The leading divergence is proportional to $\rho T^{4+2j}$ times
$$
\sum_k {w_k L_j(k)\over (k+3)(A_k+B_k)},\qquad
L_j(k)=\langle s^5 h^{2k-2} v^{2j+2}\rangle,\qquad L_j(0)=1.
$$
The inner expectation here is over y and μ. Integrating μ first leaves a difference of beta products. Put $m=2j+2$, $D(x)=\mathrm{Beta}(x+1,2k-1)$. For k positive,
$$
L_j(k)=12[D(5)D(7+m)-D(6)D(6+m)]/(m+1).
$$
As j grows this is a positive constant times $m^{-2k}$ because $D(5)>D(6)$. The smallest k with nonzero weight therefore dominates. No such finite set cancels every pulse. At j=1 the five-shape residual is **760/3927**. The six- and ten-shape versions give −.66875 and +.70623. [Exact moments](tail.py) · [results](tail.log) · [five-shape check](bulk.py). The previous constant-field success is insufficient. Infinite smearing, additional loop shapes, causal changes of the propagation kernel and jointly localized detectors remain open. The pulse is a falsifying external configuration, not a time variable offered to the event rule.
