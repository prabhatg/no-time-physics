# LAW-0196 · What counts as a charged threshold?

**Certified finite inequalities, conditional on the analytical reductions below.** Use the [compact face disk](../../LAW-0190/stability.md) at N=256, m=.1, every g>0. Energies refer to coarse steps. At both [LAW-0195 calibrations](../../LAW-0195/force/README.md) the lower bound on a visible isolated charge rises from .172424 to **.194267**. The new ingredient is an imaginary shift of the auxiliary phase along a single erased path. Two independent opposite charges, if present, start at or above **.388534**. The [old neutral exclusion](../../LAW-0194/disk/README.md) reaches only 1.723 times 2 asinh(.1). The shallow window remains.

| Physical channel at rest | Lower | Upper at 15/16 | Upper at 31/32 |
|---|---:|---:|---:|
| One net electric charge in a box with a conducting face, large-face limit | .194267 | 2.592960 | 2.592960 |
| One mobile, electrically neutral replica tag a−b in the original bulk | .350978 | 7.390748 | 6.809102 |
| Two independent neutral clusters a−c and c−b in the original bulk | .701956 | 14.781496 | 13.618204 |
| Two independent electric charges in the bulk | .388534 | open | open |

The first row also bounds the charged edge seen from arbitrarily deep interior sites **with time sent to infinity first**. Its upper bound permits migration to the face. The two middle rows involve only dynamical fields with distinct replica labels. They bound a screened breakup channel with no temporal Wilson spectator. A free bulk charge requires control of the reverse order of limits or a separate construction of its sector. Neither the wall state nor the screened channel supplies that missing upper bound.

**Certified reductions for exchange.** With the same matched bulk vacuum the Wilson coefficient exceeds .001. A separated, charge-conjugation-odd plaquette response is strictly positive at every fixed distance under the transfer assumptions. This gives a check against complete loss of field response even with zero asymptotic string tension. Its lower estimate decays exponentially. The long-range Coulomb coefficient remains open. Section 5 gives an equivalent shell test which cancels the self energy.

[Protocol](plan.md) · [Path design](extension.md) · [Odd detector](odd.md) · [Lean](Threshold.lean) · [Z3](smt.py) · [Independent exact verifier](check.py) · [Replay](replay.sh)

## 1. Phase shift on the erased path

Take killed finite boxes with all incident transports as in [LAW-0194](../../LAW-0194/disk/README.md). Assume positive transfer for the joint field and gauge law, reflections through the indicated layers, and a homogeneous symmetric vacuum limit with the matched plaquette mean for the bulk tests. We use the stated axes, lattice duration and pitch. A fundamental metric remains possible.

Write H for the full two-flavor precision at fixed links and disk variables and G for its inverse. The corner diagonal before K is d=1.51. At site z the two switch weights are .01 s exp(±iθ), with 0≤s<1. The older return bounds apply even when the two weights cease to be conjugate, as long as each modulus is at most .01. Absolute walk sums are dominated by the massless flat finite-box series, with diagonal bounded by one. The same-site opposite-flavor entries have modulus at most .01 F where F<3/2 by the earlier return sum. In particular the log determinant weight ℓ=−N log det H has real radial derivative bounded in absolute value by α=.0003 N.

**Improved radial moment.** At a single site put x=s². Conditional on all other variables and this angle the x density is proportional to

    exp{−N[−log(1−x)−x] − N m⁴ x/g + ℓ}.

Its ratio to exp(−Nx²/2+α√x) is nonincreasing since x/(1−x)≥x. Thus the latter normalized density dominates for increasing tests, by integrating the ordered two-point differences. For N=256 the Gaussian integral on [0,∞) is L=√(π/512), with L<.281² and integral on [0,1] above .0783. Convexity gives exp(α√x) ≤ 1+.08√x there. Integrating x on the half-line gives 1/N. Cauchy bounds the x^(3/2) integral by √L/N using the x² integral L/N. Hence

    E[s² | rest] ≤ X = (1+.08·.281)/(256·.0783).

This bound survives marginalization and iteration at distinct sites.

**Single line.** Expand a charged G into switch visits separated by charged propagators. Chronologically erase loops on the site sequence, retaining each last departure, ignoring flavor for the erasure. In each summand, shift the angle at every retained site so that the retained oriented switch has modulus .01 s² and the opposite switch .01. Zero radii have measure zero. The shift is legal on the punctured annulus by absolute domination of the inverse throughout the deformation, including when all retained sites are shifted together. One can do this path by path in a finite box. All unshifted series converge absolutely and the bounds below sum the shifted terms.

The total variation of the two moduli along a monotone shift is .01[(s−s²)+(1−s)]≤.01. Differentiating the determinant along that contour costs at most exp(α/2) per distinct retained site by the opposite-flavor bound. Restore the original positive law after taking absolute values. Extra visits in the erased excursions cost at most maximal switches. An excursion at a retained site z contributes at most

    1 + .01 D(z,z) ≤ 1.01

including the empty excursion, by summing all return walks after its initial switch, where D is the flat massless inverse. The initial flavor fixes every later orientation once the visit sequence is specified. Dropping parity restrictions introduces no second choice per switch. Integrating the mandatory s² factors now gives the charged comparison inverse

    (Δ + .01(1−q))⁻¹,    q=1.01 exp(α/2) X.

This argument applies to any link dressing of modulus at most one. For fixed polynomial endpoint probes, extra contractions are bounded pointwise by one even on the contour. Endpoint switch monomials stay bounded as well. The zero spatial momentum sum of the comparison inverse has rate 2 asinh(.1√(1−q)), strictly above .194267.

**Two forced lines.** Replica U(1) phases are separately conserved by both flavor switches. A polynomial carrying +1 on a and −1 on b forces at least two time-crossing contractions in its two-point function. Erase each separately. At a site retained on only one line make the shift above. At a site shared by the two retained paths leave both moduli unchanged and pay E[s²]≤X once. Visits in erased excursions still use the maximal bound. Thus each line can use q=1.01√X, since exp(α/2)X<√X. Its rate exceeds .175489. The sum of the two rates bounds the replica sector from below. These spectral conclusions concern visible states in the transfer closure of the indicated probes. Fixed polynomials suffice in the usual slice space with compact links, bounded auxiliary variables and Gaussian matter tails. Center insertions can also be integrated out at the endpoints by Gaussian conditioning. Spatially integrated thresholds use the positive comparison kernels or a limit of localized packets.

## 2. Net electric charge with a conducting face

Use an open spatial box with matter retained on its outer face and links tangent to that face, including time links there, fixed to one. Fix gauge transformations on that face. Constant matter rotations now carry physical charge relative to the boundary. Assume the positive time transfer with these time-independent conditions. This is a boundary test at the bulk couplings. No additional Wilson probe runs in time through the interior. The preceding lower bound is uniform in this geometry.

Take the field at depth R joined by a spatial string to that face. In its two-point function retain one straight K route to the wall at each end, canceling the two spatial strings. This costs a factor (108 d)^(-2R) apart from fixed endpoint normalizations. In the wall between these routes keep every hop via faces tangent to the wall, plus self hops via faces involving the normal with identical outgoing and returning paths. All retained phases cancel. Every omitted term has nonnegative average by the positive character expansion at fixed radii, which also holds with pinned links.

The tangent operator is the three-axis flat product walk with total weight 1.5·27/81=.5. The extra self weight is

    cₙ = Σ_{k=1..4} binom(3,k−1)/(54 k!).

Take an inset rectangular patch of wall corners at least one coarse step from each tangential edge. All its incident tangent paths lie on the pinned face. Kill motion leaving this patch, keep all diagonal returns and place the rail end inside it. The lowest retained rate tends to acosh(6(d−cₙ)−2) < 2.592960. Indeed the two tangential spatial factors are (2+cos p)/3 with lowest Dirichlet momenta tending to zero. The temporal factor continues to (2+cosh E)/3. For finite face dimensions use their actual spatial factors in the denominator of 6(d−cₙ). The positive lowest spatial mode has nonzero overlap at each wall site. The prefactor can vanish exponentially with depth. A wall-supported low state is therefore a real loophole for taking the vacuum limit first. No bulk isolated state is inferred.

## 3. Two mobile, screenable clusters in the unmodified bulk

For distinct replicas the local field φ₁ₐ* φ₁ᵦ has two-point function E|G₁₁(x,y)|². It has no disconnected term. Take both paths strictly forward in coarse time with any common spatial displacement per step in {−1,0,1}³. Within a step retain all corner-center transports independently in the two paths, and include arbitrary runs of self hops with identical outward and return paths. The self weight is

    c₀ = Σ_{k=0..4} binom(4,k)/(54 k!).

Thus a matched hop from u to v contributes |K(u,v)/(d−c₀)|². An overall d⁻² endpoint factor suffices. Nonnegative Fourier coefficients after Haar projection justify dropping the other walks. For a block of T steps sum the products over all matched endpoints and intermediate corners, starting at a fixed origin, with expectation H(T). By translating the middle corner to the origin, the lower block summed over all starts is the reflection of the upper block summed over all ends. Reflection Cauchy with the vacuum gives H(2T)≥H(T)². This uses no independence across slabs. Dyadic repetition and the positive spectral representation give an upper edge bound −log H(1).

With a denoting the number of active axes including time, the number of endpoints is binom(3,a−1)2^(a−1). A k-face containing both endpoints has binom(4−a,k−a)2^(k−a) choices and path-pair weight 1/[54·2^k(k!)²]. Close each pair against the fixed minimal active face transport with both permutations in increasing order. A reference pair on the larger face appends identical spectator orders, which cancel. If A adjacent swaps suffice to reach any such reference, the [four plaquette classes and triangle bound](../../LAW-0195/force/README.md) give a mean real closed phase ≥ max(0,1−4A²/M). Sum those bounds times the path weights, divide by d−c₀, square by Cauchy and sum over endpoints. [Independent breadth-first enumeration](check.py) gives H(1)>.0006169349 and .0011036841 respectively.

For a third label c use the two local channels a−c and c−b. In the independent cluster limit their rest energies add. Interpreting that convolution as a physical continuum assumes vacuum clustering and independent asymptotic packets. A bound state lower than the convolution is allowed. Each cluster can move and is electrically neutral. Identifying either cluster with one isolated electric charge would miscount the quantum numbers.

## 4. A strict odd field response

**Bare coupling.** In the [prior entropy test](../../LAW-0195/force/README.md) the matter budget per corner is at most 512·.133. For sufficiently large regular boxes there are at most 192 fine plaquettes per corner in the total count. At b≤.001 the additional oscillation of the Wilson log density is ≤384·.001 per corner. The sum is below the Haar cost 48·1.43 or 48·1.79 required by the two targets. Therefore .001<b≤17 for either matched family, with a strict budget margin that persists in the limit.

**Odd detector, analytical reduction.** Take a spatial fine plaquette P at fine time zero and its parallel translate Q at fine time one. Write sin P for the sine of its circulation. A test against sin Q couples to an odd field component. Charge conjugation gives zero one-point function. Construct a bounded detector on the nonpositive half, including the plane of P.

* Let A be all matter corners whose corner-center paths can touch the four links of P. All these corners have fine time zero. Multiply sin P by the indicator that the joint complex matter vector at A has norm ≤δ, divided by the volume of this ball.
* Also multiply by exp(−b Σ cos f) over all fine plaquettes touching those four links **except** the four temporal faces from P to Q. These deleted interactions lie in the nonpositive half. There are at most 24 of them. Call the resulting detector Jδ.

At fixed disk variables and links, the matter density at the origin of this vector is ρ₀=π^(−p) det(G_AA)^(−N), p=2N|A|, where the block includes both flavors. Its ball average lies between exp(−3.02 δ²)ρ₀ and ρ₀ since the marginal precision is bounded by ||H||≤3.02. Hadamard and the diagonal return bound give π^(−p)≤ρ₀≤(3.02/π)^p. Thus replacing the normalized indicator by its zero-density limit in E[Jδ sin Q] costs at most

    3.02 δ² exp(24·17) (3.02/π)^p .

Multiplication by ρ₀ replaces det(H)^(−N) by π^(−p) det(H outside A)^(−N), by the Schur identity. This restricted precision is independent of the four links of P. In the tilted integral only the four forward Wilson faces involve these links. Conditional Haar integration maps sin P to [I₁(b)/I₀(b)]⁴ sin Q, since the four time-edge phases cancel around the rim. Hence the mixed moment becomes a strictly positive weight times a mean of sin² Q.

Here positivity is uniform in the volume. The total tilted weight before inserting the sines is at least exp(−24·17)π^(−p) in vacuum units. After integration over P the four side normalizations are constant. Let B be the remaining matter corners whose paths touch Q. Relative to deleting B as well, the conditional determinant factor lies in [3.02^(−2N|B|),1] by the same principal-block bounds. The remaining Wilson interactions touching Q have oscillation ≤48·17. Thus the conditional sin² Q mean is at least exp(−48·17)3.02^(−2N|B|)/2 by Haar comparison. Finally I₁/I₀≥(.001/2) exp(−17). Denote the product of these lower factors, with the Bessel ratio raised to the fourth power, by L>0. Choose fixed δ>0 making the preceding error less than L/2. This step precedes the vacuum limit and requires no singular detector in that limit.

Let C(r) be the correlation of sin Q and its parallel translate by r coarse steps normal to the plaquette. Reflection Cauchy at time zero gives

    C(1) ||Jδ||∞² ≥ |E[Jδ sin Q]|² ≥ L²/4 .

Reflection on successive planes yields C(r+1)²≤C(r)C(r+2). Hence C(r)≥C(1)^r>0 for positive integer r, using C(0)≤1. For an explicit bound the verifier counts at most eight corners touching P and sixteen touching Q, by enclosing every path in the fine unit cube about its corner in the sup norm. Thus p≤4096 and 2N|B|≤8192. Using π<4, e<4 and 2000<2¹¹ gives L≥2^(−27205). Choose δ=2^(−15000). Since 3.02<π the error is below 2^(−27206). The complex ball volume is π^p δ^(2p)/p!, so ||Jδ||∞≤2^[816+(12+30000)p]. The resulting conservative lower bound is C(r)≥2^(−246000000 r). Its purpose is to certify strict positivity. It gives no useful estimate of the amplitude.

By axis symmetry one can use spatial separation and a plaquette containing the time axis. The field response is the derivative of a sine expectation with respect to a local sine source at the other plaquette. This differs from a force between static unit charges. The lower bound is compatible with a massive field.

## 5. A shell test for Coulomb strength

Keep the [LAW-0195 static work](../../LAW-0195/force/README.md) V(R), including its additive self cost. Its increments F(R) are nonnegative, decreasing and summable. Define D(R)=R[V(2R)−V(R)]. For any finite d≥0,

    D(R) → d    if and only if    R² F(R) → 2d.

For the forward implication sum missing work over dyadic shells. R[V(∞)−V(R)] equals Σ_{j≥0} 2^(−j)D(2^j R), so tends to 2d with error at most twice the supremum shell error beyond R. For 0<s<1 the preceding and following secants through (1±s)R bound F(R) by monotonicity. Use integer rounding and the missing-work limit to put the liminf and limsup of R²F(R) between 2d/(1+s) and 2d/(1−s), then send s down to zero. Conversely sum F over [R,2R) and compare the inverse-square sum with its integral. No fit to a presumed screening length enters.

Both controls V=1−1/(R+1) and V=1−2^(−R) have V(1)=1/2, V(∞)=1 and zero string tension. Their shell limits are 1/2 and zero respectively. The odd-plaquette estimate alone does not decide between those force tails. Even d=0 would leave exponential screening and a faster power law to be distinguished.

## Verification scope

**Proved in Lean** are the scaled switch budget, finite cylinder seam constraint, finite shell telescoping bound, rational-grid block doubling and propagation of strict positivity and its scaled bound. The seam lemma retains an earlier even-cylinder route superseded by the odd detector. **Certified** are finite scalar implications by Z3, the detector, radial, entropy, spectral margins and path counts by independent exact arithmetic. [Proposal code](derive.py) uses floating point only to nominate bounds. [The table](table.txt) lists two per-line floors and a wall ceiling in millionths, then M, H(1) floor in ten-billionths and one-tag ceiling in millionths. The contour, transfer, determinant, detector and large-distance arguments are analytical reductions outside the provers. The bulk limit, its symmetries and positive transfer remain assumptions. Run `bash replay.sh` here with Python, Z3 and Lean 4.19.
