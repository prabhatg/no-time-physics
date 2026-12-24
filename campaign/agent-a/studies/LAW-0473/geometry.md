# Does consistency pick three dimensions?

The [dimension protocol](dimension-gate.md) targets three, independent of the port count and alphabet. It fails even for directed processes reusable without limit. The additional computations below diagnose what the proposed estimators measure.

## Count the directions a detector can resolve

Let d senders feed a single receiver with symbols modulo q. Select a sender uniformly and report its identity and digit after a specified cyclic shift. The order remains consistent for arbitrary local operations on any number of bundled slots. The d probability vectors are independently controllable. After undoing the shift, the reported probabilities are $P_{ij}=p_{ij}/d$. At uniform input eliminate the last coordinate in each vector. The Fisher matrix consists of d blocks

$$\frac qd(I_{q-1}+\mathbf 1\mathbf 1^\top).$$

Each has positive quadratic form on every nonzero vector. The readout Jacobian itself has d independent blocks with $q-1$ free columns each. Thus both rank calculations give $d(q-1)$. Restricting each sender to a single digit bias and its compensating last coordinate gives d. The same network supports both experiments.

|Senders|Binary|Ternary|Four digits|One contrast per sender|
|---|---:|---:|---:|---:|
|2|2|4|6|2|
|3|3|6|9|3|
|4|4|8|12|4|

This change involves controllable directions. Merely permuting the letters is isometric. Without a rule selecting the apparatus, consistency has no preference for the three-dimensional examples.

## A singular statistical manifold at fixed port count

For the three-site process let $x_i=E[(-1)^{U_i}]$ be the biases of **independent logical** input bits. These can be evaluated by reweighting the eight conditional tables. Setting only raw biases with random hidden references does not in general implement this preparation. For the four pattern probabilities Q compute $g=J^\top\operatorname{diag}(1/Q)J$ with $J_{ai}=\partial Q_a/\partial x_i$. This is information in the flag alone after mixing the settings. Observing the settings as well changes the experiment.

In cyclic order write y,z for the next and previous biases relative to i. The original saturation example gives $Q_i=1/4+(y-z)/6-yz/12$. Along the common shift s the two preparations $s,-s$ coincide. At zero the derivative is a cyclic difference and the eigenvalues of g are $0,1/3,1/3$. The missing direction first appears quadratically. With M independent flag samples near zero, a contrast of order $M^{-1/2}$ gives a fixed local signal, while a common shift must be of order $M^{-1/4}$ because the change in probability is proportional to $s^2$. Its sign remains unidentifiable. This is a statistical singularity. It cannot determine elapsed time.

The symmetric N=3 model gives $Q_i=1/4-7yz/60$. The alternate table gives a directional contrast in addition. At word 001, probabilities for A and B are respectively 56/120 and 32/120 in the alternate versus 44/120 each in the symmetric construction. Both score 11/15.

|Kernel|Rank at 0|Rank at either common bias ±0.5|Distinct conditional rows|Positive-dimensional homology seen|
|---|---:|---:|---:|---|
|Original saturation|2|3|7|One loop|
|Alternate majority optimum|2|3|7|One loop and one shell at successive thresholds|
|Symmetric majority optimum|0|3|4|None in degrees 1 and 2|

## Topology of the rows

Use the categorical Fisher–Rao distance on the closed simplex, $2\arccos\sum_a\sqrt{P_aQ_a}$. At each pair threshold join vertices within the threshold and include all cliques up to tetrahedra. Compute $\beta_k=n_k-\mathrm{rank}\,\partial_k-\mathrm{rank}\,\partial_{k+1}$ over the binary field through degree two. Pair distances are numerical, grouped within $10^{-8}$ radians, and rank of each boundary matrix is exact. Fisher ranks use tolerance $10^{-10}$. See [all thresholds and eigenvalues](geometry.log).

For the alternate optimum a loop appears at 0.472689473 radians and disappears at 0.784214741 when a two-dimensional shell appears. The shell fills at 0.907144058. The four-row symmetric optimum has neither feature. Even the topology is not fixed by optimal performance. Homology of a finite response complex measures holes at chosen resolutions. An apparent shell need not enclose physical volume.

**Stop at the dimension gate.** A causal-set estimator such as Myrheim–Meyer uses the ordering fraction of comparable event pairs under a spacetime sampling model. A set of conditional probability rows supplies neither that order nor a sprinkling measure. We do not apply a Lorentzian distance estimator to these data. The positive Fisher form measures statistical resolution. Independent range and clock standards remain external. A fixed spatial layout with different internal alphabets passes the very same consistency test.
