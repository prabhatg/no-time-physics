# A finite quantum reference and the cost of interference

## Task and resources

Supply m distinguishable modes. Each has an additive conserved integer quantity equal to matter occupation plus controller charge. There is no ordering of modes. Admit arbitrary joint unitaries preserving those m sums. The controller is initially independent of the input and pure, with charge distribution p(q), finite support and known phases. Include all assisting systems in the controller budget. Allow unused levels for recoil. If nonnegative charge is required, reserve enough units on every coordinate that may lose charge. Those units are counted separately below.

The operation must send each specified orthogonal basis input s of definite charge to the correct pure basis output with probability one. Outputs are distinct, possibly distinguished by persistent neutral branch flags. Let $d_s$ be the change in matter charge. Include untouched inputs. We ask what fraction of an off-diagonal matrix element remains after ignoring the controller. This is a demanding coherent operation. A register of final occupation alone imposes a weaker task.

## Exact optimum

The initial controller decomposes as a sum of normalized sector vectors with weights $\sqrt{p(q)}$. Exact pure basis output forces a product with some terminal controller vector for each branch. Conservation fixes the squared norm in terminal charge r to $p(r+d_s)$. Cauchy–Schwarz bounds the absolute inner product of the two terminal vectors by

$$
V(d_s-d_t)=\sum_q\sqrt{p(q)p(q+d_s-d_t)}.
$$

All these pairwise upper bounds can be attained at once. Choose one normalized vector per terminal charge sector, with identical phase conventions for all branches. Send the prepared vector in sector q on input s to that vector at $q-d_s$ with the specified output. This maps orthonormal columns to orthonormal columns in each conserved block, so complete each to a unitary. The completion uses arbitrary sector control, correct relative phases and adequate output capacity. It is a statement of existence. It does not prescribe fabrication or reset. A mixed controller purified with an inert auxiliary obeys the same upper bound, with attainment potentially lost if that auxiliary is inaccessible.

For the pair shift use $d_i=2(e_{i+L}-e_i)$ and $d_0^{\rm stationary}=0$. Coherence with a stationary branch tests V at $d_i$. Interference of two moving branches tests $V(d_i-d_j)$. A controlled comparison can also send a neutral path flag into two alternatives, leaving the pair at i or moving it to j. The two final path states include their distinct occupations. A single visibility is not the fidelity of the full gate.

A nonzero shift gives V < 1 for finite support by equality in Cauchy–Schwarz. Perfect uncorrelated return of the device while doing the exact coherent shift would require a translation-invariant probability distribution in that direction. Yet a known sharp input can be moved deterministically with a sharp compensating controller, leaving a perfectly distinguishable record. No heat lower bound follows from this backaction alone. Energy additionally requires a Hamiltonian and a specified reset process.

## A variance inequality without a Gaussian fit

Take unit amplitude vectors a and b formed from the two shifted square roots. For a real projection Q of charge, their means differ by s and both variances equal σ². Insert Q between a and b and subtract the two means separately. The centered vectors are orthogonal to their respective state. Cauchy–Schwarz with the opposite state's orthogonal component gives

$$
|s|V\le2\sigma\sqrt{1-V^2}.
$$

For covariance C choose the best projection. If d has a component along a zero-variance direction, V vanishes. Otherwise, with $D^2=d^\top C^+d$ and the Moore–Penrose inverse,

$$
V^2\le\frac{4}{4+D^2}.
$$

For n independent controllers used collectively and displacement k d, replace $D^2$ by $k^2D^2/n$. Thus $n\ge k^2D^2 v^2/[4(1-v^2)]$ is necessary for target visibility v between zero and one. Controller count, charge variance, action, elapsed time and dissipated energy have different meanings. This bound allows a joint operation using all copies simultaneously.

## Finite optimum for one controller serving any pair

Give a pure controller an active charge M distributed nonnegatively over m modes. To implement any requested transfer of k units deterministically, add k fixed reserve units per mode, giving total $M+mk$. Optimize the smallest optimal stationary-versus-transfer visibility over all ordered pairs of distinct modes. One freshly prepared controller of the same design is used per trial. Actual gate reuse without resetting is a different problem.

Index amplitudes by nonnegative integer partitions with ordered components summing to M. Join q to $q+k(e_i-e_j)$ whenever both are allowed. This adjacency A is in the **controller charge configurations**. There is no prescribed spatial adjacency of the m modes. For a normalized nonnegative amplitude vector a, the mean ordered-pair visibility equals $a^\top A a/[m(m-1)]$. Hence the minimum cannot exceed $\lambda_{\max}(A)/[m(m-1)]$. A nonnegative top eigenvector exists. Sum its images under label permutations and normalize. This is a nonzero symmetric top eigenvector and gives equal visibility to all pairs. Thus the bound is exact. The row sum gives the simpler upper bound $\min(1,\lfloor M/k\rfloor/m)$.

For k > 1 the residues modulo k split the configurations into unit-step blocks. The largest available active total after reduction is $J=\lfloor M/k\rfloor$. Smaller blocks embed into larger ones by adding charge to a fixed component, so this J gives the top eigenvalue. At m = 2 the path result is $\cos(\pi/(J+2))$. At **m = 3**,

$$
\boxed{V_{\rm worst}^{\rm opt}=\frac{1+2\cos(2\pi/(J+3))}{3}.}
$$

Set $\theta=\pi/(J+3)$ and take the product of the three sines of $(q_i+1)\theta$ in the reduced block. It is positive and vanishes at any absent neighbor with a component −1. The three angles sum to π, so four times the product equals the sum of their doubled-angle sines. Under six directed shifts each sine is unchanged twice and shifted each way twice. The adjacency eigenvalue is $2+4\cos(2\theta)$. Positivity identifies the top eigenvalue. This triangle spectrum is related to established SU(3) mathematics. The three modes here are a choice of apparatus, with no inference about the strong force or spatial dimension.

For a **pair** with m = 3, k = 2, M = 6 and six additional reserve units, the best guaranteed visibility is 2/3. [Numerical diagonalization and direct overlaps](capacity.py) check 32 unit-step configurations and 39 higher-charge cases. [Log](capacity.log).

## How the price grows

For unit transfers, pick the least populated active mode with mean μ ≤ M/m. Grouping outcomes by that coordinate can only increase the square-root overlap, by Cauchy–Schwarz. Write $a_n$ for its marginal square-root probabilities and $a_{-1}=0$. If every pair has visibility at least $1-\epsilon$, then

$$
\sum_{n\ge0}(a_n-a_{n-1})^2\le2\epsilon,\qquad
a_n^2\le 2(n+1)\epsilon.
$$

Summing below a positive integer K and bounding the mass at or above K by μ/K gives $M\ge mK[1-\epsilon K(K+1)]$. Conversely choose independent sine amplitudes on integers 0 through $\lfloor M/(m-1)\rfloor$ for the first m−1 components and put the remainder in the last. Each transfer involving the last has path visibility, and each other transfer has its square. Thus the active budget grows as $\Theta(m/\sqrt{\epsilon})$ for small ε. This is a price for serving many possible partners coherently. It gives no ordering of partners by spatial range.
