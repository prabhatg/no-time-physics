# How much can tuning every null branch buy?

**Independent challenge.** Even an ideal detector-aware choice of every Poisson rate still requires over **1.84 billion expected descendants** at mT=10 for relative RMS .1. Directly sampling a resummed continuum Green function beats this bound by paying for additional information.

[Shared proposal](../null.md) · [Design](design.md) · [Independent calculation](test.py) · [Arb bounds](test.log)

## Optimize over the whole tree

Assume positive intensities with respect to the forward null measure H. Each intensity may depend on the ancestral path, prospective child and detector endpoint. Given a parent and its history, siblings form a Poisson process and descendant subtrees are independent. Restrict to t≤T, integrating over all space. Write Pₙ for the product of intensities on a path of n steps, dλₙ for the product of the corresponding H measures restricted to the gate, and s=T−tₙ for time left after its last step. The estimator adds (−m²)ⁿ⁻¹/Pₙ per descendant. Count generated descendants as work. Intensity sampling, memory, arithmetic and time to complete a rare large tree are free in this idealization.

H integrates spatially to t dt. Repeated convolution gives the total path-time density t^(2n−1)/(2n−1)!. Inverse intensities cancel the mean sampling factors even for adaptive choices along a path. Hence the expected sum of absolute weights is (cosh(mT)−1)/m², and the signed mean is μ=(1−cos(mT))/m² for m>0. Conditional on a node, its own estimate plus the expected estimate of all its descendants is its weight times 1−m²μ(s)=cos(ms).

Reveal one generation at a time and take the conditional expectation of the final gate. Its martingale increment is a compensated Poisson sum of these conditional subtree values. Orthogonality of increments and Poisson variance give

    C = Σₙ ∫ Pₙ dλₙ ,
    V = Σₙ ∫ m^(4n−4) cos²(ms)/Pₙ dλₙ .

For finite variance this follows by mean-square convergence of the conditional expectations. Conversely if the displayed variance sum is finite, the martingale converges in mean square and the limit agrees with the integrable gate. The cosine factor is essential. Simply adding squared individual weights ignores cancellation among descendants.

Cauchy–Schwarz across all path spaces gives **CV ≥ A²**, with

    A = Σₙ ∫ m^(2n−2) |cos(ms)| dλₙ
      = ∫₀ᵀ sinh(m(T−s)) |cos(ms)| ds / m .

Equality is possible for Pₙ=c m^(2n−2)|cos(ms)|, c>0. Use first intensity c|cos(ms)| and subsequent intensity m²|cos(ms_child)|/|cos(ms_parent)|. Exact nodes of cosine are null sets and can be assigned arbitrary finite positive rates there. This choice has C=cA and V=A/c. Finite expected work guarantees a finite tree almost surely inside the gate. Near a cosine zero rates can become extremely large, so the optimum assumes unrestricted resources per preparation. It also supplies the endpoint T and a preferred detector frame to all branches. The bound continues to apply under a ban on this information. Attainability then remains open. Sibling correlations, control variates and merged paths fall outside the proof.

Averaging independent equal preparations multiplies cost and divides variance by the same number. For relative RMS ≤.1 the sharp relaxed minimum expected work is 100(A/μ)². At a zero of μ a relative target is undefined. A grows as exp(mT) times a positive constant at fixed m, by dominated convergence after rescaling with exp(−mT). Thus even arbitrary path-dependent Poisson tuning cannot remove the exponential cost of fixed absolute precision. For m=0 keep only direct children. A=μ=T²/2 and 100 expected events suffice.

| m=1, T | μ | A | Minimum C | CV/A² at κ=1 |
|---:|---:|---:|---:|---:|
| 1 | .459698 | .501389 | 118.961 | 1.00986 |
| 3 | 1.98999 | 6.50677 | 1069.124 | 1.16608 |
| 6 | .039830 | 143.978 | 1.30671×10⁹ | 1.16621 |
| 10 | 1.83907 | 7898.77 | 1.84468×10⁹ | 1.16624 |

For independent regression at fixed κ and m=1, summing the displayed path formulas gives C=cosh(√κ T)−1 and V=(cosh(T/√κ)−1)/2+(cosh(T/√κ)−cos(2T))/(2+8κ). Arb checks the product bound at the 16 frozen points. For A, split at the zeros of cos s, integrating each signed segment by the primitive [−cosh(T−s) cos s+sinh(T−s) sin s]/2. The optimization and martingale derivations are analytic.

## A rival that spends geometric information

For a test function on the gate, analytically sum the paths first. The four-dimensional Klein–Gordon measure has a unit null term H and an interior density −m J₁(m√u)/(4π√u), u=t²−r² (see [dimension test](../measure/README.md)). Sample a single null point with distribution 2H/T² and a uniform interior point in volume πT⁴/3. Weight each by the corresponding measure divided by its sampling probability density. This uses an explicit continuum cone, properly normalized four-volume and the exact massive propagator.

For the constant gate, the null term contributes T²/2 deterministically. The absolute interior contribution is bounded by m²T⁴/24, using |2J₁(x)/x|≤1 from the average of exp(ixX) over a unit disk with first coordinate X (expand the exponential and integrate its moments). Thus 2 ceil[100(m²T⁴/(24μ))²] sampled events suffice. At m=1, T=10 the interval calculation gives a conservative ceiling of **10,266,216** events. The rival saves over a factor of 179 in sample count at that gate. For the integrated scalar alone one could also return μ analytically with zero sampling. Neither shortcut establishes a microscopic source, quantum state or conserved stress on the tree.

The reviewer received the shared proposal, then froze a separate test before independent calculations. Replay with bash replay.sh using the parent Python environment. No new Lean or solver results are counted here.
