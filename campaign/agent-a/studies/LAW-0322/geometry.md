# What an interval action misses

[Search](search.py) · [Extension protocol](extension.md) · [Finite proofs](Transfer.lean) · [Exact determinant](exact.py) · [Intervals](exact.log) · [Full order checks](orders.log)

## Two switches, different conclusions

The first [planned](plan.md) construction concatenates two unequal incoming and outgoing chains in a future region. The long and short segments have r(n+1) and r(n−1) events at each end, with density 20r. Keeping the matching gives lengths 2r(n±1). Crossing it gives two lengths 2rn. The crossed order loses 4r² comparable pairs. For a chain of length L the local action $L-2N_0+4N_1-2N_2$ equals L for L≥3. The local action agrees, but the smeared action at ε=.2 differs by up to .1455. The physical review correctly identified a leak. With $z=1-1/(2\rho)$ the summed mass-one retarded response lost on crossing, divided by density squared, is

$$\frac12 z^{2r(n-1)}\left(\frac{1+z+\dots+z^{2r-1}}{\rho}\right)^2.$$

This follows by summing the chain kernel over every ordered pair. The maximum relative errors against $2e^{-(n-1)/20}(1-e^{-1/20})^2$ are 2.36%, 1.17%, .58% at r=1,2,4. This is a limit of chains embedded in a product order. It does not give a continuum diamond.

## The stronger six-event pair

Sort by one null coordinate, use the second permutation (1,3,5,0,2,4) for A or (1,3,4,0,5,2) for B. Event i precedes j if both ranks increase. Use B indices (0,1,5,3,2,4) in A label order. Only four entries of the strict order matrix C change. Senders 1 and 3 exchange receivers 2 and 4. Past/future degree pairs stay (0,4), (1,2), (2,0), (0,2), (2,1), (4,0). Both orders have nine comparable pairs. Six intervals are empty, two contain one event and one contains two. All higher interval counts vanish. The nonempty chain polynomials, counting chains with j vertices by the coefficient of $x^j$, are

$$ P_A=6x+9x^2+4x^3,\qquad P_B=P_A+x^4. $$

The initial [search](search.py) returns a weaker pair without degree matching. The permutations above were selected by additionally requiring the joint degree lists to agree. Z3 searches all transitively closed upper-triangular Boolean relations at sizes 4 and 5, and verifies the named pair at six. Every finite partial order admits this labeling. At smaller sizes, pairs are the total number of intervals and three-chains are the sum of interval interior sizes. Thus **six is minimal for equal interval histogram and different chain polynomial**. Minimality does not concern all other spectral observables. [SMT and witnesses](gates.py)

Give every vertex an identical internal order D of h events. Inside a module the interval counts match automatically. For comparable modules each open interior has the strict future of its first endpoint inside the first module, the strict past of its last endpoint in the last module, and h times the old interval size. This proves matching after substitution. Adding common incoming and outgoing antichains preserves matching by the degree lists. This covers any linear or nonlinear function of the global histogram, including any smoothing scale. It does not preserve individual interval assignments or all local kernels. Positive reciprocal rank boosts by 1,4,16 preserve comparisons.

For the three temporal regions the sizes are $6rn_0,6rn_1,6rn_2$, with density $30r$ and $h=rn_1$. This future geometry is a separate output of a preparation calibrated on three spatial links. Direct counting gives $W_i=n_i/5$. Row-normalized kernel smoothing confined to each region preserves the total by construction. With unrestricted comparable neighbors across the incoming and outgoing boundaries even this stronger pair leaks up to .001295 in W at the tested sizes (first and last coarse counts 3 and 7). Claims of exact matching concern counts and actions. For global smoothed equality use three disjoint fixed regions, changing only the middle copy. No sender weight can leave its region. Then the exterior antichain transmission experiment requires added probes and is a different test.

## Retarded propagation

Use the [Johnston prescription](https://arxiv.org/abs/1701.07212), $K=C(I+tC)^{-1}/2$, $t=m^2/(2\rho)$. Indices run from source row to receiver column. K is strictly triangular with determinant **zero**. The matrix $I+tC$ has determinant one. The finite inverse expands over all chains. For a single input and output bracketing the middle order, every nonempty sequence inside an occupied module contributes $P_D(-t)$. Hence

$$ K_B({\rm in,out})-K_A({\rm in,out})=\tfrac12 P_D(-t)^4. $$

[Lean](Transfer.lean) expands the two transfer recursions. In degree-aligned label order the difference before dividing by two for unequal module polynomials a,b,c,d,e,f factors as $[(1+a)b-d][(1+f)e-c]$. The sign can change. None of 200 independently decorated cases preserved the full histogram, although all retained a positive difference in this sample. The SMT unequal-weight sign counterexample is algebraic and need not describe those modules.

For antichain D the difference is exactly $(m^2 n_1/60)^4/2$ at every refinement. A massless probe is blind. Doubling m multiplies the response by 256. The reference at mass one gives .2800925926 versus .2801167052. This is an amplitude. For a uniform h-point random permutation diamond, the expected number of j-chains is $\binom hj/j!$. Therefore $1+E P_D(-t)$ tends to $J_0(m\sqrt{2h/\rho})$ at fixed h/ρ by absolute domination of the Bessel series. The normalized chain counts concentrate since disjoint sets of ranks have independent relative orders and overlapping j-subsets are a vanishing fraction for fixed j. The same factorial bound controls the fourth power. At m=2, h=320, the simulation gives .693383 ± .000062 versus .693437, and mean half fourth power .004420 ± .000004 versus .004416. [Refinement data](continuum.dat) test the module limit alone. The glued geometry retains nonuniform boundaries.

## A field cost with an exact obstruction

With $\Delta=K-K^T$ propose a Gaussian auxiliary field of unit bare precision and action $(\|\phi\|^2+\|\Delta\phi\|^2)/2$. Integrating it relative to the bare Gaussian gives $\exp(-\Gamma)$ with

$$\Gamma=\tfrac12\log\det(I+\Delta^T\Delta)=\log\det(I+\Delta)\ge0.$$

The second equality uses skew symmetry and conjugate eigenvalue pairs. [Lean](Spectral.lean) proves nonnegativity of the corresponding singular-value sum. The Gaussian prescription is an assumed positive two-sided cost suggested by [B](https://github.com/prabhatg/no-time-physics/pull/684). It uses future information and cannot serve as a retarded controller. There is no derivation here of a Lorentzian quantum effective action.

[Exact symbolic evaluation](exact.py) gives $64d_A=4t^4-16t^3+144t^2-176t+249$ and $16d_B=5t^4-20t^3+40t^2-40t+64$ for $d=\exp\Gamma$. At equal prior probability the new B probability is $d_A/(d_A+d_B)$. At t=1/12 its change is **−.00877576578** with a log-cost difference .03510666834. At t=1 the shift is +.01122194514. Arb independently encloses the shifts. Lean verifies the algebraic sign for $0\le t\le1/2$ and the reversal at one, conditional on those polynomials. The two positive crossings are near .870885 and 3.640833, outside the main fixed-volume runs. Even at t=0 the full cost differs, although a single massless exterior amplitude agrees.

Take k disjoint copies of each order, realizable by reversing block ranks. All interval abundances still agree. The determinant is multiplicative by blocks, so the cost gap is k times as large. **Any histogram-only prediction has worst-case absolute error per event at least $|\Gamma_B-\Gamma_A|/12$**, or .00292556 at t=1/12. This also stays positive as t tends to zero. The bound is uniform over that constructed family. It leaves open a typical-order approximation on connected, continuum-like regions, an additional invariant, or a different matter action.

The equilibrium comparison holds the external switch protocol fixed while changing the statistical field cost. If absolute *inclusive* conditional exponential work is also matched across orders, the Gibbs ratio is constant and the effect is exactly zero by [Spectral.fixed](Spectral.lean). The nonzero routing experiment in [records.md](records.md) has a different resource and a different causal interpretation.
