# What one round can certify

[Plan](protocol.md) · [Integer certificates](math423.md) · [Finite apparatus](phys423.md) · [Reproduction](campaign.py)

## Quantity, timing and scope

Use the five fixed laboratories of [LAW-0422](../LAW-0422/fivecheck.md). In a flat 3+1 inertial frame with maximum signal speed c, let δ lower-bound every pair of station-center separations. If each local input and output is contained in radius r, clock-edge uncertainty is bounded by ε and nominal deadline is T, impose

$$
c(T+2\epsilon)+2r < \sqrt{12/7}\,\delta .
$$

The five-center diameter theorem then forces a pair that cannot exchange a newly released signal by the deadline in either direction. The actual layout need not be known to the statistician. The proof requires the energy promise at an appropriate **fixed** late endpoint. If the pair is unknown, impose the promise at every station. Pooling five stations without further analysis is insufficient. Timing, trajectory, finite supports and geometry are external hypotheses. In the earlier illustration δ=100 m, T=400 ns, ε=5 ns and r=2 m, the margin is about 4 m. No propagation claims here cover unconstrained gravity, curved or expanding backgrounds.

A signal round starts with five prepared sources. Each releases one measured bit. Four remote guesses at each site are latched by the deadline. A perfect round requires all 20 guesses correct and all source labels valid. Count every signal attempt. Missing, modified, unverifiable, late or discarded outputs fail. A missing audit ends the campaign without rejection. Bring latches together later, after influence from the missing endpoint can no longer edit them. Conditioning on successful detections would invalidate these probabilities. We are bounding an actual local prediction of a missing bit, not inferring independence from a histogram.

## Source and complement

Take a qubit with $H=\Delta|-\rangle\langle-|$, Δ>0. Ground and excited states are the X eigenstates. Read a binary Z observable that exchanges them. Let e denote excitation immediately before readout, conditional on the complete past when required. Give the late guesser the rest of the purified state. This includes all pre-existing source correlations, all other inputs available by the deadline, exterior matter and any known controller labels. In this ideal version the meter implements the specified projection irrespective of those labels. No side channel may carry the new outcome to the latch before its deadline.

Write the pre-readout state $|+\rangle u+|-\rangle v$. The vectors have squared lengths $1-e,e$. For a binary guess observable G, a Hermitian contraction on the rest, the probability of agreement is

$$
q=\tfrac12+\operatorname{Re}\langle u,Gv\rangle
\le \tfrac12+\sqrt{e(1-e)} .
$$

This follows by Cauchy–Schwarz. The real and imaginary parts can be concatenated into two real vectors. The [Lean proof](Work.lean) checks the inequality for their finite components, given their norms and the probability formula. There is no need to assume independence of the five bits. An upper bound $e\le e_0$ gives this ceiling at $e_0$ only for $e_0\le1/2$. An upper bound above 1/2 is uninformative. At e=0 the bound is exactly 1/2, conditional on the trusted state space and measurement. At e=1/2 perfect prediction is possible. This is operational unpredictability relative to the allowed exterior. It does not establish ontological creation, indeterminism or unbounded entropy generation in closed evolution.

Under ideal nonselective pinching, final mean source energy is Δ/2. Write the source energy increase as J. Then

$$
(2q-1)^2+(2J/\Delta)^2\le 1,\qquad J=\Delta(1/2-e).
$$

A nonzero energy change can bound prediction in this calibrated model. The converse fails. A maximally mixed qubit uncorrelated with the observer and half of an entangled pair may both have e=1/2 and J=0, yet give q=1/2 and q=1. With access only to an uncorrelated exterior the former gives no clue. Granting its hidden purification to the guesser would change that premise. Energy exchange depends on the instrument. It is not a universal heat bill for writing a bit. A destructive swap of a qubit into a matched store changes the energy partition without changing the read label. The [meter counterexample](phys423.md) matches even the visible instrument and energy while changing exterior predictability.

## Tight attack on the whole 24-round decision

Use the one-late-pair layout of 0422, timely delivery on the other nine pairs, and prepare the two late qubits jointly. For a preshared uniform sign L the state is

$$
\sqrt{1-e}\,|++\rangle+(-1)^L\sqrt e\,|--\rangle .
$$

The late stations each guess their own result flipped by L. They succeed together, attaining q above. The other three sources can be in the ground state. After hiding L every public input string is uniform even given the past. This is a physical extension of the previous parity loophole. It uses a phase reference, entanglement, a sign register, known layout and enough inter-round time to communicate and prepare again. The ideal supremum permits these resources and perfect timely communication. It is an upper bound if the hardware is weaker.

Consider three promises.

1. For independent identical maximal strategies, or as an upper bound if **every past history** has the same cap, use a binomial upper tail with q above. For the latter a conditional coupling to independent uniforms suffices.
2. If only $\mathbb E\sum_{i=1}^{24} e_i\le24\bar e$ is promised, use a penalty λ per unit excitation. At a node let a and b be the continuation values after failure and success, A their average and D=b−a. Monotonicity gives D≥0. Optimize $A+D\sqrt{e(1-e)}-\lambda e$ to obtain $A+(\sqrt{D^2+\lambda^2}-\lambda)/2$. This is a support function of the two-dimensional unit disk; the optimizing e is $(1-\lambda/\sqrt{\lambda^2+D^2})/2$. Start from the terminal indicator of at least 17 perfect rounds. Add $24\lambda\bar e$ to the root to upper-bound the rejection probability. Propagate the pointwise optimal strategy forward to prove achievability. The independent rational brackets avoid inferring equality from a floating minimum.
3. Without such a promise, neither a finite average measured on other runs nor a pre-readout energy label for a different subsystem gives a bound. [Random checks](audit.md) change the experiment.

|Average excitation at a late endpoint|Threshold|Independent worst case|Adaptive worst case|
|---:|---:|---:|---:|
|.0001|17|.039630|.050604|
|.0001|18|.014553|.023135|
|.001|17|.061310|.099297|
|.001|18|.024283|.056887|
|.001|19|.007940|.033023|

At .0001 the adaptive policy reaches .01382 excitation on pivotal histories. A phase of π/2 inserted in the final pair changes the .050604 rejection probability to .046228 with the same population histories. At the 17 threshold, the largest **mean** allowed for size .05 is .0000940329. For a cap on every history it is .000452707. These are different resources. An audit failure budget of .01 leaves .04 for the tail and reduces the mean threshold to .0000202142. The explanatory frame, uncertainty allowance and controller access must be fixed before selecting a cutoff. The 18 and 19 cutoffs are exploratory follow-ups. At the illustrative alternative with independent perfect-round probability .8 they have powers .8111 and .6559, versus .9108 at 17. No origin theory here predicts .8.

[Author results](campaign.log) · [Independent interval results](math423.log). Both calculations are deterministic. The charged quantity is expected population at readout. Preparing, timing and resetting the adversarial controller can cost extra. No claim of minimal total work follows.
