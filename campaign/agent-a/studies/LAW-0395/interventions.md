# Does the apparatus expose the graph?

**Correcting the 0394 interpretation.** Success $3^{-24}$ applies to insisting on one Bell outcome string. It is not an unavoidable property of the longer graph. All outcomes can be corrected by local shifts and phases. A short and a long connected graph can even have identical costs in the operation count below.

[Protocol](protocol.md) · [Exact graph generator](wires.py) · [Determinants, cuts and probes](wires.log)

## Resources and accessible information

Every four-leg star is the equal-amplitude ternary state with words $C=(a,b,a+b,a-b)$, amplitude 1/3, up to local leg permutations and signs. Contract a pair of ports by a complete generalized Bell measurement. In the computational basis an outcome is a shift u imposing $x-y=u$ and a phase $3^{-1/2}\omega^{v x}$, $\omega=e^{2\pi i/3}$. A controller stores two trits per measurement. It can send known Weyl corrections to the output stations before release. Count one star preparation, one joint measurement and one stored classical trit at a time. Pad the local correction and controller slots to a common maximum. Equal primitive counts do not establish equal energy in joules, losses, wiring length or latency.

The corrected four-port resource is a Choi state for the code. Teleport a half of the nonflat source into its logical port. It has maximally mixed logical marginal **before** teleportation, so the usual nine known teleportation outcomes are equiprobable and their logical Weyls are correctable on the outputs. The remaining half and second branch are common to both designs. Bell measurement, messaging, feedforward and reset must all be funded. Logical registers may be degenerate during the phase test. The physical transition Hamiltonian in the gap test is a separate input.

**Exterior equivalence.** If every accessible classical flag and conditional output state agree, the entire classical-quantum state agrees. Applying a common quantum instrument gives identical probabilities and conditional states by linearity. Induct on the classical history for adaptive experiments. This includes the calibrated 12 filter and its 13 response, even its failure probabilities. It does not include tomography of a coherent controller, failed hardware, or addressing internal wires.

## Why every outcome works

For N stars and E internal edges there are $2N=E+2$ independent ternary variables before matching. Form the square matrix whose first E rows are the ordered edge differences and whose last two rows are two independent external values A,B. All matrices below are invertible modulo three. Consequently for each shift string and each A,B there is exactly one internal word. Four exterior values are a fixed injective linear function of A,B plus a known translation. Subtract the translation. The product of the Bell phases is a constant phase times a linear character of A,B, removable by two single-site phase gates. Each of nine outputs has amplitude of modulus $3^{-N-E/2}$. The probability of every complete record is $9\,3^{-2N-E}=3^{-2E}$. Summing over all $3^{2E}$ records gives one. This proof covers the entire syndrome space.

### Frozen test with seven stars

Use the [original long patch](../LAW-0394/gravity.md) with four rows, three columns and the three code constraints C,C,D. D is $(a,b,b-a,a+b)$. Use a direct star plus six spectator stars on an octahedron for the short implementation. Both use twelve Bell measurements, 24 record trits and seven prepared states. Increasing-neighbor leg orders and the spectator permutation are in the generator. The matrix determinants are −4 and −22. At zero shifts the terminals of both are C. The two marked terminals on the direct star need two edges. In the long implementation they need four.

* A forced all-zero record occurs once per 282,429,536,481 attempts in expectation **on either budget**. An unpadded bare star would have no such cost.
* Keeping all records gives probability one on both. All terminal min-cuts remain those of the original four-port star. The verifier enumerates all terminal and internal bipartitions.
* Use the third exterior value $s=A+B$ as logical input. The physical coordinates can be ordered and signed as $(A,-(A-B),-B)=(r,r+s,r-s)$. Calibrate one exterior output with a diagonal phase $U_\theta=\mathrm{diag}(1,e^{i\theta},e^{-i\theta})$. Measure code survival. Then apply the same phase on the lower-index side of edge 35 before the Bell readout. In the padded model its value depends only on the syndrome. In the long patch it is $-A+B$ plus a syndrome shift. Edge 36 is a negative control in the long patch.

A single physical site obeys $V^\dagger U_i V=\mathrm{tr}(U)I/3$. Translation or reflection of its basis leaves this trace unchanged. For a phase depending on a physical coordinate the code survival is therefore

$$P_{\rm code}=(1+2\cos\theta)^2/9.$$

For a syndrome-only phase it is one. In particular θ=$2\pi/3$ gives **zero versus one**. The phase commutes with a Bell readout on the logical input when it acts on an output leg, and the final Pauli correction only permutes the physical basis or adds a phase. These are predicted probabilities per ideal completed trial. No physical shots are reported.

### Exploratory connected pair with nine stars

The stronger result requires no unused spectator component. Start with a complete bipartite graph on rows 0–4 and columns 5–8. Delete 05, 27 and 38, then delete 06 for short or 16 for long. Fill missing row ports with terminals. Every vertex uses C on increasing neighbors then exterior ports. Each network needs 16 Bell readouts and 32 stored trits. Both admit a two-level orientation without transitive shortcuts. The unit-length paths between terminals A and B have lengths two and four respectively. The measured graph is a contraction graph. Paths are not an estimate of elapsed circuit time.

At zero shifts the short exterior word is C. The long word is $(A,B,A-B,-A-B)$. Swap the last two terminals and negate the new third. Choose logical $s=A-B$ in corrected coordinates, with physical ports $(B,A,-(A+B))$. This preserves the physical interpretation of A, B and A+B up to fixed labels and signs.

|Case|Determinant|Wire 15 calibration|Wire 25 held out|Wire 07 follow-up|
|---|---:|---:|---:|---:|
|Short|−16|0|1|0|
|Long|8|0|0|—|
|Long with a changed leg order|8|0|1|1|

Entries are code survival at $2\pi/3$. The last rival swaps the **first two port assignments** at site 4 in the long graph and negates its last exterior value at readout. Wire 25 becomes syndrome-only while the path still has four hops. The first two probes therefore do not select distance over arbitrary leg assignments. Wire 07 was chosen after seeing the counterexample. No claim of universal three-probe identification. The simple proof and matrix construction arose during independent review.

## What to measure on a simulator

Measure a syndrome-resolved code projector after a calibrated phase. Sweep to θ=2π/3, logging every resource, flag, erasure and correction latency. Use the same input source and exterior channel before switching to a named interior coupler. Under an independent symmetric classification error at most .1, threshold the observed survival at .5. A one-sided Hoeffding bound gives at most $\exp(-.32n)$ decision error per specified hypothesis, below .01 at 15 shots. This bound assumes completed independent trials and a previously justified error model. A hidden relabeling, correlated errors or selection on outcomes breaks it.

For the much smaller filter test, estimating two individual sector probabilities to .005 each with simultaneous 95% coverage takes 87,641 successful preparations **per setting** by a conservative union bound, or about 97,379 attempts in expectation with .9 acceptance. That budget barely resolves a .01 change. A decisive difference needs tighter errors or paired readout. Measure the herald rate too. The state alternatives have no fitted spectral parameters once specified. For decoded unfiltered outcomes the expected log likelihood advantage per sample of tilt over flat under tilt is .087208, and the reverse under flat is .095894. The corrected graph rivals have exactly zero expected log advantage from exterior data. Charging an arbitrary extra routing function would require a specified prior. No laboratory Bayes factor is inferred.
