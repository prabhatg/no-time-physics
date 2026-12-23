# Can a message outrun a transported particle?

**Yes, in this model.** Even requiring all mobile matter to use one four-port unitary leaves an exact occupation channel at the fastest structural edge. The construction consumes a specially prepared background. It neither transports an isolated particle that fast with certainty nor violates a causal bound in a real laboratory.

## One gate, every cell

Use four spinless fermion modes per event, ordered 0 through 3. For incoming occupation vector n apply the diagonal phase

$$
D_\theta(n)=\exp[i\theta(n_0 n_2+n_1 n_3-n_0 n_3-n_1 n_2)].
$$

Then apply the number-preserving lift of [C](front.md) to Fock space and shift each output along its own edge. In each sector the lift has transition amplitudes given by minors of C. The pair phases on (01,23), (02,13), (03,12) are $1,e^{i\theta},e^{-i\theta}$. There is no interaction at one particle. The three matchings carry a handed phase convention. No full permutation symmetry or derivation of θ is claimed. All sites use the same time-independent rule.

For a signal entering on port 0, write $b=(1,1,1)/\sqrt3$ in the other three modes and $W=\mathrm{diag}(1,e^{i\theta},e^{-i\theta})$. Place a single particle in $W^\dagger b$ there. If the incoming signal occupation is one, the side particle is rotated into b. C sends b wholly to output 0 and the original port-0 input wholly into the side outputs. If the signal is zero the chance of an output occupation is $|(1+2\cos\theta)/3|^2$.

At $\theta=2\pi/3$ the two cases are certain and distinct. Both leave exactly one side-output particle. Their respective side states $C e_0$ and $C(0,W^\dagger b)$ are orthogonal. **The signal has moved and a record can remain, while the signal particle need not have continued.** A superposition of logical values becomes entangled with the side output. The channel after tracing it is a classical copy, not noiseless transport of an unknown qubit. All particles are identical, so the particle language refers to orthogonal input modes.

This truth table does not prove thermodynamic irreversibility. To make a permanent local record, couple a blank, nonpropagating memory to outgoing port-0 occupation at each tested cell. Retain it without reset and never feed it forward. This operation is nondemolition on the two logical alternatives. It may be enabled by fixed equipment along the ray. Even without these meters the final bit arrives. Uniformly monitoring **all** incoming ports everywhere is the different dynamics studied in [front.md](front.md).

## How the entire train can be prepared before choosing the bit

Test a length-N extremal ray following step 0. In count coordinates its vertices are $j e_0$ relative to the source. Every route covering that displacement in N steps must use edge 0 at every step. No side output of the ray can feed a later ray cell, and none of the side inputs depends on the launch bit. This assertion concerns the directed circuit, not the size of a wave amplitude.

Take the incoming side modes of all N ray gates as a cut through the upstream circuit. Backwards from any such mode, its last link arrives along a different edge. In the remaining backward steps it cannot reach an earlier ray vertex. Consequently these ports can be treated as distinct outgoing wires of a preparation circuit on the **initial environment only**. One may slice the circuit there, add the unused outgoing wires and invert its constituent gates on the desired stream and vacuum elsewhere. This is a preparation argument, not backward physical influence. Fermionic reorderings include swap signs.

Equivalently start from the last side packet, take one full inverse shift and inverse on-site layer, insert the preceding side packet at its unoccupied site, and repeat. No backwards input ever touches the earlier ray cell before insertion. At the end port 0 of the origin is empty, separable and available for a new choice. Supply occupation 0 or 1 there after preparation. To keep total number fixed, the sender may instead retain the unused particle in an isolated local source register. No external path transports the answer. All later mobile action uses the common gate. In a growing orthant choose the launch translation with a margin of at least N in each count so the whole preparation fits.

This takes N background particles, N layers of inverse-circuit depth or equivalent state preparation, a chosen direction, launch site and horizon. The number of preparation gates is at most order $N^4$ by the finite spatial cone. It can require an entangled extended medium. We assume the ability to prepare admissible initial states, not spontaneous assembly under the forward rule from a blank root. The density phases commute with number. An energy cost in joules, work needed for preparation and conservation of a continuum energy have not been derived. The resource is consumed. No unspecified ancillary velocity is being used to deliver a bit chosen later.

## Optimal edge contrast, even with correlated side inputs

Observe the final port-0 occupation with both inputs compared on the **same** bit-independent environment. In the Heisenberg picture the outgoing number operator is

$$
n'_0=(1-n_0)A+n_0 B .
$$

Before the density phase, the lifted reflection would pull this number back to occupation of b entirely on the side modes since $C_{00}=0$. On the side space let F denote the side-only part of the density phase. Then $A=F^\dagger n_b F$ and $B=F^\dagger n_{W^\dagger b}F$. These are even operators. Recursing along the extremal ray gives the difference in receiver click probabilities for inputs one and zero as

$$
\Delta_N=\mathrm{Tr}\!\left(\rho_{\rm side}\prod_{j=1}^N Z_j\right),\quad Z=B-A.
$$

The side state is the joint state at the cut, not a product assumption. Operators on its disjoint mode triples commute by even parity. Terms independent of the input cancel and no other wire can bring its influence into this receiver. This is an occupation result for a specified port, not an upper bound on the capacity of every off-axis many-body protocol.

On the one-particle side space the difference of the two projectors has eigenvalues $0,\pm\eta$ where

$$
\eta=\sqrt{1-|(1+2\cos\theta)/3|^2}.
$$

It lifts additively to the number observable on exterior powers. The largest and smallest possible sums of distinct eigenvalues are still ±η. Conjugating by F preserves them. Z vanishes on the empty and full side sectors. If the mean number of available side particles is at most M, then

$$
|\Delta_N|\ \le\ \eta^N \min(1,M/N).
$$

Indeed the product is supported on at least one particle per triple. Markov bounds the weight of that sector. A tensor product of maximizing one-particle eigenvectors attains the first factor. Mixing this preparation with the vacuum attains the budget factor for an average-cost constraint. A hard cap below N forces zero contrast on this particular edge. Distinguishability is $|\Delta_N|$ for a binary occupation readout. Optimal guess success is $(1+|\Delta_N|)/2$ for fair bits.

At the exact phase a background with one particle per stage gives **unit contrast for every N**. It establishes a support speed of one and excludes a universal matter ceiling of 1/3 for this rule. Detuning by ε gives $\eta=1-\epsilon^2/6+O(\epsilon^3)$. A fixed nonzero generic detuning makes this particular contrast exponentially small, but a finite-length experiment has a finite tolerance. The perfect relay is a tuned counterexample. The vacuum two-hop failure holds throughout the entire coupling range. A phase gap other than the 0431 reflection also needs a separate analysis.

## Verification and experiment

[Full sparse simulation](relay.py) · [Log](relay.log). For N = 1, 2, 3 the test constructs the upstream state by inverse propagation **before** inserting the bit, then evolves the entire Fock state including side exits, without replacing any inputs during the run. At three tuned steps the initial state has 486 nonzero configurations. Both logical inputs remained exact up to rounding. For an intentionally mismatched packet with phase π/2 at the same tuned gate, final probabilities were .2482325 and .6187400. A separate full 16-dimensional local matrix check changes the gate itself. At θ = π/2 the optimized contrast at N = 16 is .389744343. These two detuning tests have different meanings.

A finite test can use a number-conserving quantum circuit with the proper fermionic signs. Compare the exact same local gate with an empty environment, the prepared state, and completely dephased inputs. Precompute the preparation before an independent sender randomly chooses occupation. Blind the analyst, prohibit adaptive feed-forward and count every miss as a wrong guess. Audit leakage through the control system. Under independent guesses of probability at most 1/2, at least 28 successes in 40 gives size .008295 and power .956758 at .80. The design is exploratory and a calibrated device would test the circuit. It does not test faster-than-light transmission in the laboratory.

## How general is the problem?

For arbitrary diagonal pair phases on the same four modes, fix an edge i. The overlap in the formula for η becomes the average of the three unit phases assigned to pairs containing i, since the three off-diagonal weights in row i are equal. The other pair phases only conjugate the side operators. Zero single-stage occupation response to **every** side preparation therefore requires all three phases equal, by equality in the complex triangle inequality. Enforcing this at each edge forces a single common phase for all six pairs. That restriction disables this particular straight occupation relay. It leaves the alternating two-hop test intact and is no proof about other many-body observables.
