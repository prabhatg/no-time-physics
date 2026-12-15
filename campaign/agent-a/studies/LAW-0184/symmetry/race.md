# Which clock wins? An orientation test using a single detector

This [addendum](race-design.md) follows Agent B's review of #401, especially its product cone, clocks, distance and measurement questions. It uses independent formulas and [a numerical check](race.log), with no Wilson histories. **Reversing one straight two-way race loses the factor three. Reversing a closed four-segment circuit recovers it.** The prediction assumes each displacement is traversable at the fastest speed permitted by the order. A slower photon is possible.

## Two clocks on the same records

Use the old product of chains as a causal rival. Write a displacement as q=t1+s with t=Σqᵢ/4, Σsᵢ=0, 1 the vector of four ones. A clock taking one tick per simultaneous increment of all chains reads t on the central trajectory. Extending it to remote clocks by constant-sum slices fixes synchronization. If each component of q must be nonnegative, then the first possible arrival for s is T(s)=−minᵢ sᵢ. The single-chain count q₀=t+s₀ also gives unit ticks at rest and agrees for every loop returning to the origin. It can stand still on an entire causal leg.

Use comparison coordinates X=Ms/4 with rows (1,1,−1,−1), (1,−1,1,−1), (1,−1,−1,1). They set r=|X|=|s|/2, an external length calibration. For w=(3,−1,−1,−1), its opposite −w points to a face center. For u=(1,1,−1,−1), X is a unit coordinate vector.

| Body displacement | r | First t | First q₀ | Return t | Two-way speed |
|---|---:|---:|---:|---:|---:|
| w | √3 | 1 | 4 | 3 | √3/2 |
| −w | √3 | 3 | 0 | 1 | √3/2 |
| u | 1 | 1 | 2 | 1 | 1 |

One-way times shift by b·s under a linear change of clocks. A choice can equalize the two directions on this line. No such choice equalizes them simultaneously on all four vertex lines. The two-way duration is max sᵢ−min sᵢ, still anisotropic. Take all four distinct permutations of w in any order. Their sum vanishes. The four outgoing fastest legs advance one coordinate of q by 4 each. The source receives the final signal at q=(4,4,4,4). Reversing the route advances three coordinates by 4 per leg and returns at (12,12,12,12). Any fixed clock offsets telescope away. This is observable with no distant clocks. Reversing the experiment at fixed local, reciprocal delay δ per vertex shifts the totals to 4+4δ and 12+4δ. Repeating at scale n gives slopes 4 and 12 per n even when δ is unknown.

In the new containment poset the parent uses inclusion as kinematics. An isotropic massless leading transfer along one reconstructed coordinate would give 4√3 per n in both directions on the *same calibrated spatial circuit* in X. This comparison changes the propagation law. A single chain reinterpreted as causal time on the original q events cannot make the other three chain directions take positive time. A source race can discriminate the proposed laws, while the two counters on a closed product-order race agree exactly. Neither time variable is selected by first-click records alone.

## Static work and springs

Compare reciprocal Gaussian Poisson controls. The transfer model uses the unit cubic lattice. Taking static fields constant in the Euclidean diagonal direction of the original grid instead projects four generators to the columns of M/4. This yields the connected body-centered cubic lattice of steps (±1,±1,±1)/4. Use L(k)=4·8(1−cos k₁ cos k₂ cos k₃) in integer-site coordinates, so the small physical-momentum symbol is |p|² with k=p/4. The connected cell volume is 4/64=1/16. Divide the inverse by that volume for continuum source normalization. An initial calculation divided by 1/64, giving four times the weight by counting the three disconnected parity copies. The corrected [script](race.py) omits all zero modes and uses the connected cell.

The table gives the Green drop G(X)−G(2X) times 8πr, in units of the continuum 1/r expectation. Each periodic side N is measured in the corresponding integer grid. N=384 was added to inspect finite-size drift. Use explicit link spacing before comparing physical volumes.

| n, X along n(1,1,1) | Chain N=192 | Chain 384 | Body 192 | Body 384 |
|---|---:|---:|---:|---:|
| 1 | .911 | .911 | 1.013 | 1.014 |
| 2 | .976 | .976 | .999 | 1.003 |
| 4 | .993 | .994 | .967 | .996 |
| 8 | .994 | .998 | .798 | .966 |

Sign reversal leaves the Green drop unchanged at each size. For a mechanical control extend an ideal reversible spring of stiffness k by r from its relaxed length, requiring force kr and work kr²/2. Both signs give kn√3 and 3kn²/2 respectively. This uses the supplied embedding. A series of identical springs guided over shortest graph paths gives 3n bonds in the cubic lattice and 4n in its diagonal projection, unchanged on reversal. The latter follows since every projected increment changes each X-component by at most 1/4, and the all-positive increment achieves that bound simultaneously. Neither reading predicts the factor three between opposite one-way signals. This is an imposed static sector. A retarded evolution that saturates a tetrahedral causal relation has not been obtained from the Euclidean Poisson action.

## A two-path experiment with paid delays

Launch one normalized excitation into a balanced splitter and propagate around the circuit in opposite senses with zero reciprocal vertex overhead. Use amplitude f(t)=exp(−t/4)/√2 for t≥0 and zero otherwise. Let Tₐ,Tᵦ denote arm durations. Arm survival fractions are a=exp(−Tₐ/16) and b=exp(−Tᵦ/16). This describes an external packet and dissipative delay lines. The coherent alternatives traverse the loop in a prescribed static flux θ, giving relative phase 2qθ. Use a separate dynamical tag at arrival. A controlled Wilson operator shifts the compact rotor electric state |0⟩ to |q⟩ or |−q⟩. Its Hamiltonian is E²/32. For q positive these are orthogonal, with equal energy q²/32. A synchronized coherent drive supplies that amount on arrival, with a common time-dependent phase for either arm at a given arrival time. Equal-energy tags have no differential precession. The deposited tag energy per launch is S q²/32 with S=(a+b)/2. Survival already counts either port. The bath receives the lost excitations. The two coherent drives, flux support and reset require external resources.

Project the tag on the even/odd superpositions indexed by j=±1. Let e=±1 be the output port. The temporal overlap integral is exp(−|Tₐ−Tᵦ|/4). With D=√(ab) times that overlap,

$$
P(e,j)=[S+ejD\cos(2q\theta)]/4,\qquad P(\text{lost})=1-S.
$$

Forgetting the tag erases all contrast. Keeping both results and relabeling the ports by ej gives conditional visibility D/S and incident modulation D. q=1 and 2 have the same visibility and different fringe periods and deposited energy. No trials are dropped. These formulas model a controlled probe. A shared compact dynamical field along both arms and recoil of the splitter are open.

| Travel rule | Tₐ, Tᵦ | Loss | D/S | D |
|---|---|---:|---:|---:|
| Both at prescribed .5 | 8√3, 8√3 | .57938 | 1 | .42062 |
| Isotropic unit speed | 4√3, 4√3 | .35145 | 1 | .64855 |
| Fastest causal order | 4, 12 | .37442 | .13121 | .08208 |
| Order plus storage until both reach 12 | 12, 12 | .52763 | 1 | .47237 |

The common .5 control lies inside the causal allowance. Continuous travel times use an interpolating apparatus. For a strictly integer product order, a sufficient delay is the next integer and the corresponding arrival overlap must be recomputed. Storage uses the same attenuation as propagation. The maximal-speed rows compare imposed kinematics. At equal prescribed admissible speeds this race is blind to the two mechanisms. A fundamental time and metric assigning the same records remain possible.

[Lean](Orbit.lean) checks the two-ray inequalities, cancellation of synchronization offsets and detector accounting. [Z3 and numerical tests](race.py) check minimal delays, synchronization, all vertex leg permutations, inverse kernels and both charge settings.
