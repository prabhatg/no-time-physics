# Finite energy audit · why a mean is insufficient

The independent reviewer received the LAW-0422 five-site design, the proposed qubit population bound, the suggestion to optimize adaptively by a Bellman penalty and the requested mean populations. No primary code, target outputs or measured data were used. [Integer certificates](math423.py) · [Results](math423.log)

## Physical assumptions

The late pair is fixed across all 24 rounds. Its sources are trusted qubits with energies 0 and Δ in the X basis. The pre-readout population e is the probability of the excited state |−⟩. The measured bit is a trusted Z projection. All side information available outside the emitting site at the deadline is bounded by the complement before emission and subsequent processing without additional influence from that site. Latches cannot be edited later. Each round's entire past may affect the next preparation. The only budget here is an **expectation** of summed pre-readout excited population at a fixed late endpoint, divided by 24. This is neither a pathwise limit nor the work spent by a controller or a thermometer reading on one selected run.

After purification, write the conditional state as $|+⟩u+|-⟩v$ with $\|u\|^2=1-e$ and $\|v\|^2=e$. For a binary guess represented by an observable G with norm at most one on the complement, the success probability is $1/2+\operatorname{Re}⟨u|G|v⟩$. Cauchy bounds it by $1/2+\sqrt{e(1-e)}$. Giving the guesser the purification can only help. A round in which all 20 guesses are correct requires at least one particular late guess to succeed, even if arbitrarily correlated with every other guess.

The upper bound is **sharp simultaneously in both directions** in the one-late-pair layout with ideal timely transmission on the other links. Prepare the two late sources in

$$
\sqrt{1-e}|++⟩+(-1)^L\sqrt e|--⟩ .
$$

Share a uniform sign bit L in advance. Each apex guesses its own Z result flipped if L is one. The two guesses win or lose together. Averaging L makes the public source bits jointly uniform conditional on prior history. Set the other three sources to |+⟩. This strategy uses coherent pair preparation, an accessible sign label, inter-round communication of outcomes and time to reprepare. Its sharpness is conditional on allowing these resources. A finite controller needs only a round number and a success count plus a fixed policy table, but preparing entanglement with exact phases and resetting hardware need additional resources. A branch phase shifted by π/2 instead has fair late parity for these same guesses. Swapping only the final-round phase leaves the entire distribution of pre-readout energy conditions unchanged. For mean .0001 and threshold 17, this changes rejection from .0506043 to .0462280. The control is sensitive to a phase reference, not just an energy label.

## Certificates

For any price λ>0 take terminal value one on rejection, zero otherwise. At an earlier node let a be the continuation after failure and b after success. The optimized value with λ times energy subtracted is

$$
F(a,b)=\frac{a+b+\sqrt{\lambda^2+(b-a)^2}-\lambda}{2}.
$$

This is the top eigenvalue of the two-by-two matrix with diagonal $(a+b)/2,(a+b)/2-\lambda$ and off-diagonal $(b-a)/2$. Monotonicity in the count ensures $b\ge a$. The optimized value plus $24\lambda\bar e$ is an upper bound on the desired tail for any adaptive strategy. For the matching lower bound choose a rational pair amplitude ratio t per node. Direct propagation with $e=t^2/(1+t^2)$ and $q=(1+t)^2/[2(1+t^2)]$ provides feasible energy and rejection probability. This requires no assumption of independent trials or of exact duality.

The script rounds Bellman values upward and forward probability flows both ways on a grid of $10^{-30}$. It uses integer square roots and integer ceilings. Bisection searches for feasible policies. The stated brackets follow from each feasible policy and independent upper inequality, without assuming bisection found the true optimum. The numerical lower and upper certificates differ by less than $10^{-19}$ before outward decimal display. The exact-rejection reference at constant q is computed by rational binomial tails. The final lines bracket the largest allowed mean by comparing a dual safe threshold with the energy of an explicit policy just above the target tail.

|Mean e|17/24 fixed q|17/24 adaptive|18/24 adaptive|19/24 adaptive|
|---|---:|---:|---:|---:|
|.0001|.039630|.050604|.023135|.010319|
|.001|.061310|.099297|.056887|.033023|

At .0001 the adaptive strategy spends up to .01382 on pivotal histories and saves energy elsewhere. A per-history .0001 cap would exclude this strategy. For size .05 the 17/24 expected-population threshold is approximately .00009403289843. Reserving .01 for external audit failure lowers the threshold to .00002021415669. A trusted random energy challenge requires its own stopping rule and error accounting.
