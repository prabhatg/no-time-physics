# Local path erasure with charged transport

**The two inputs, the arriving charge and its internal tag suffice to erase the tag at one receiver. They cannot erase a record left in the links or the power supply.** A short coherent supply can destroy the q=1 fringe exactly while leaving q=2 interference. A source-built reference restores interference without preloading the links but makes the recovered signal insensitive to the external Wilson phase.

[Initial protocol](protocol.md) · [circuits](apparatus.py) · [all routes](routes.dat) · [scores](report.log) · [source challenge](extension.md) · [direct history checks](verify.log). This extends the [earlier battery test](../../LAW-0185/records/README.md) and replaces the [global flavor operation](../../LAW-0187/records/README.md) with an internal tag and a join. It does not implement the interacting two-flavor Hamiltonian on the causal order.

## What the order fixes

Use all 72 shared histories, with the two external tips added. Choose a longest chain of covers A. Exclude its internal vertices and find a longest remaining route B **in the original cover graph**. No shortcuts are introduced. Continuous priority marks independent of geometry break ties. Let a,b count transfers and L=a+b.

All 72 have a pair. So do all 72 with the second mark seed. Relabeling the order and marks together preserves both paths exactly. Changing just the marks changes the recorded route data in 71 of 72 histories. Thus these are possible guides selected using the full order and additional information. Discovering them before emission would require foreknowledge. No signal running backward to the source is included.

Use the shared connection with strength 1.3, built from the embedding including the tips. For the earlier-to-later direction define $α_A=\sum_A φ_{ij}$, $α_B=\sum_B φ_{ij}$, $Φ=α_A-α_B$. With $φ_{ij}→φ_{ij}+g_j-g_i$, both paths gain the same endpoint term. Every phase residual in the gauge test was below $10^{-12}$. The fixed-background experiment uses $e^{iqΦ}$ for q=1 and 2. The integer q is the charge in units of the elementary charge. No averaging over unobserved gauge dynamics is implied. A specific guide through the order is different from summing the retarded Green function over all chains.

## The charged circuit

1. Create opposite charges at the bottom. Hold −q there and split +q equally between the two guided modes. In the first transfer of A, flip an initially zero, neutral, degenerate internal bit. Carry the bit with the charge. This controlled flip commutes with charge and is reversible.
2. Transport from one vertex to the next. For an explicit recoil control put a compact rotor on each selected edge, with integer flux n and energy $n^2$ in a chosen unit. Increase n by q, move charge q forward, and decrease battery level j by $2nq+q^2$. Incoming minus outgoing flux equals matter charge at each vertex, including the held charge. The three changes preserve this constraint and total electric plus battery energy. Implement the move as a swap between distinct input and output ports with those labels, reversing it on the output subspace. Leave unused states fixed. In the fixed background simply transport with the given phase. The rotor memory Hamiltonian is an added device on a directed graph. It has no derivation as the dynamics of Lorentzian gauge links.
3. After each move, mix the on-route mode with an orthogonal capture port at the reached vertex. Transmission probability $η=e^{-1/16}$. A capture retains q, its tag and any carried energy. Link shifts on the traversed prefix remain. All later moves have vacuum input on that arm. This models loss at a known set of sites without deleting charge.
4. At the top mix the two arrival modes on a balanced recombiner with a scanned phase θ. Measure the bit in its complementary basis. In a successful trial both measurements and the sorting operation are local. Charge stays at one of the two output ports. A surviving copy elsewhere, even a neutral perfectly distinguishing one, eliminates the recovered fringe. Coherent undo of the bit flip is also possible when the arm modes still exist. There is no erasure of an uncontrolled copy.

For unequal arrival use a prepared packet on integer bins, $f_m=\sqrt{1-z^2}\,z^m$ for m≥0 with $z=e^{-1/4}$. Its norm is one by the geometric sum. Moving one bin per transfer gives overlap $z^{|a-b|}$. Bins are supplied degenerate labels for this circuit. Interpreting them as durations would require a clock. With S the detection probability, and R the real intrinsic overlap factor apart from the Wilson phase, set

$$
S=(η^a+η^b)/2,\qquad C=η^{L/2}z^{|a-b|}R e^{iqΦ}.
$$

For e,j=±1 labeling port and complementary tag result, the Born probabilities are

$$
p(e,j)=\frac{S+ej\,\mathrm{Re}(e^{iθ} C)}{4}.
$$

Summing over j eliminates all modulation. Sorting by ej recovers the interference term. A path-basis tag measurement identifies the route and yields no interference. The circuit assumes the Born probabilities. The normalization checks and erasure operation do not select that rule uniquely.

An individual loss on step m of either arm has probability $η^{m-1}(1-η)/2$. These outcomes plus the four port/tag outcomes sum to one. No receiver tag is read on a lost trial. With fixed analyzer phase across runs, the incident modulation is $|\langle C\rangle|$ and the recovered conditional visibility is $|\langle C\rangle|/\langle S\rangle$. Taking the modulus after averaging is essential. There is no correction by each run's measured loop phase.

## Recoil and the cost of energy coherence

The alternative to the fixed background stores the supplied holonomy in the initial state of the two strings

$$
|ψ\rangle=7^{-1/2}\sum_{k=-3}^3 e^{-ikΦ}|k\text{ on A},-k\text{ on B}\rangle .
$$

The circulation gives zero divergence. The phase is encoded only once. This is a correlated, externally prepared quantum reference across the selected loop. It already contains information about future links. The uniform k range and energy unit are apparatus choices. Initially sharp zero flux would leave distinct orthogonal strings and give R=0.

For arm A starting at k, final fluxes are $(k+q,-k)$. For B to reach the same state its initial index must be $k+q$. Put $d_k=q(2k+q)$. The respective battery changes are $-a d_k$ and $+b d_k$. Equality of final battery levels therefore requires the two initial levels to differ by $L d_k$. With a uniform **amplitude** on W consecutive battery levels, the carried result is

$$
R_{carry}=\frac{1}{7}\sum_{k=-3}^{3-q}
  [1-L|d_k|/W]_+ .
$$

For the preloaded seven-index state the initial levels are $16a$ through $16a+W-1$, with capacity $32a+W-1$. A single move costs at most 16 in magnitude on these states. Every intermediate shift and capture fits. A separate battery on every link with the same width W and levels starting at 16, capacity $32+W-1$, gives

$$
R_{local}=\frac{1}{7}\sum_{k=-3}^{3-q}[1-|d_k|/W]_+^{L}.
$$

The two designs spend different total resources. At W=64 they initially store mean energies $16a+31.5$ and $47.5L$. The broad limit gives $(7-q)/7$. The fixed-background R=1 has no recoil ledger. The zero work column there means no electric work modeled.

A common average over the phase generated by total energy leaves the fringe unchanged. The matched initial histories already lie in the same total energy shell. Independent energy averaging of the supply removes every term with $d_k≠0$. This gives zero for q=1 and 1/7 for q=2. Initial coherence between different *total* energies is unnecessary. Correlations within a shell and the way they are prepared matter.

### An obstruction for any odd charge

The following extension of the width calculation concerns passive measurement with the supply and flux traced out, and the stated electric energy. Let J be total battery energy in integer units. The matching operator V maps $(k,j)$ to $(k+q,j-Ld_k)$ when both labels are admissible. In a local battery array the shift is split among the links, again with an injective map and the same total change. Restrict to the section on which the controlled shifts operate. Extra phases have modulus one.

For positive odd q every nonzero entry connects energy levels separated by at least qL. Hence **any populated battery interval of span below qL gives zero overlap**. More generally divide each entry of V by its outgoing minus incoming battery energy to obtain U. Then $V=[J,U]$ and $\|U\|≤1/(qL)$ by injectivity. Center J on its mean and apply Cauchy–Schwarz to the two terms in the commutator. For any initial state ρ in this sector with finite variance, including correlations between field and supply,

$$
|\mathrm{Tr}(ρV)|≤\min(1,2σ_J/(qL)).
$$

This gives a necessary energy spread for lasting contrast in this design. It does not prohibit different readouts of the batteries or different electric Hamiltonians. [Finite-section checks](supply.log) include coherent phases chosen to align each fixed-energy shell.

For q=2, k=−1 and k+q=1 have the same field energy. A symmetric superposition of those two indices attains overlap 1/2 with even a sharp supply. To optimize the rotor with a rectangular carried supply, form a real symmetric matrix connecting k to k+q with half the overlap weight $[1-L|d_k|/W]_+$. Set the phases to align all edges. The maximum is its largest eigenvalue by the Rayleigh principle. Only finitely many edges have positive weight. This is a kinematic optimum over rotor amplitudes assuming enough battery headroom for the chosen support. The numerical optimized rows use that assumption, not the original seven-index energy bound. For W≤L, the q=2 graph has just the single degenerate edge. The q=1 graph has no edges.

## Results on the shared ensemble

The table uses the primary marks and W=64 carried supply. The last three columns show results for q=1 and q=2 in that order. The fixed-background column is conditional after erasure.

|d|n|L range|Detection S|Fixed background|Carried conditional|Carried per launch|
|---:|---:|---:|---:|---:|---:|---:|
|2|128|26–39|.3362|.2770 / .1049|.03470 / .01498|.01167 / .00504|
|2|256|42–59|.2037|.2451 / .0954|.01259 / .01363|.00256 / .00278|
|2|512|72–83|.0891|.1891 / .0487|0 / .00696|0 / .00062|
|4|128|10–13|.6914|.7415 / .4528|.28508 / .09846|.19711 / .06808|
|4|256|13–16|.6378|.7916 / .5848|.24887 / .09884|.15873 / .06304|
|4|512|16–20|.5705|.7446 / .5286|.18809 / .07552|.10731 / .04308|

The 2D q=1 zero at n=512 is exact for every primary route, even for optimized rotor states at this supply width. The q=2 value .00062 has a delete-one-history jackknife error .00057. The finite set does not resolve its pooled phase well. At d=4,n=512 the incident errors are .00986 and .00906. Changing the tie marks gives .11096 and .04770. Independent per-link batteries give .17176 and .07820. A leaked tag gives exactly zero. See [all controls](report.log) for widths 1 and 256 and storage. Errors on a modulus can be biased near zero.

## Thermodynamic ledger

The mean initial electric energy is 4L. For a link attempted on either arm the unbiased k distribution gives mean electric increase $q^2$. With captures after a transfer, the expected work supplied to the field per launch is

$$
\langle W_{el}\rangle= q^2\frac{2-η^a-η^b}{2(1-η)}.
$$

Each history decreases its supply by the increase in field energy. Failed trials also spend energy. At d=4,n=512 mean electric preparation is 72 and subsequent mean work is 7.089 or 28.355. The flux, residual battery, captured particles and memories remain in the final state. The apparatus has no account of costs for guides, static support of the compensator, phase references, initialization of the packet or the physical clock. This is an electric ledger, not a closed thermal cycle.

At θ=0 the receiver's classical record entropy in nats is the Shannon entropy of $\{1-S,p(e,j)\}$. The fine record splits the first entry by capture port. Average each entropy conditioned on the known guide. For d=4,n=512 receiver values are 1.4625 and 1.4708. Logging all capture locations gives 2.6986 and 2.7069. A degenerate classical memory reset in an ideal bath with no other usable side information costs at least bath temperature times the corresponding entropy in units $k_B=1$. Reversible uncopy of an unmeasured tag has a different cost. No entropy production law for the field follows from the sampling distribution alone.

## Can the source build its own reference?

This [challenge](extension.md) was added after the main scores. Start every rotor at zero. In addition to the tagged q, send an entangled pair of reference charges k and −k along A and B, uniform in amplitude for k=−3,…,3. Assume they move without loss even when the probe is captured. Give every link an initially sharp level 25. Apply the shared connection to the **total** charge carried across the link. Store its current n in the rotor and end the local supply at $25-n^2$. This is possible since $|n|≤5$. The references have zero net charge and their mass and transport overheads are not modeled. The combined reference and probe amplitudes are assumed to remain coherent across their different local charge sectors at fixed total charge.

On a successful arrival the last-link readings are $i=k+q$ on A and $j=-k$ on B if the probe took A. If it took B, they are $i=k$ and $j=-k+q$. The conserved charge arriving at the join is q in both cases. Before recombination, use the arm mode and i as coherent controls. Subtract $i-q\,\mathbf{1}_{A}$ from the register k of the neutral pair stored at the receiver. This translation, or a controlled swap on the occupied subspace, is reversible while the controls are kept. It resets the pair without a destructive flux measurement. The receiver has to store the early reference and access the final link there. As on the preloaded paths, the guide and incoming modes are supplied. The reference channels are assumed to leave no timing copy of the arm. Keeping a permanent copy of k instead forces k to agree on the two paths and makes the overlap zero.

The matched histories A(k) and B(k+q) now transport **identical total current on every link**. They leave identical battery and flux records. Their common connection phase cancels. Direct summation gives intrinsic overlap $(7-q)/7$, independent of Φ. At d=4,n=512 the q=1 and q=2 conditional visibilities are .71193 and .59327 with incident modulations .40617 and .33847. Yet varying the external Wilson phase does nothing. The observed fringe is a response to the receiver phase θ. Preparing the source with $e^{-ikΦ}$ restores the desired phase only by importing that loop information into the source. Giving the references another coupling would also change the question.

Constructing the field during the trial costs mean work $4L+\langle W_{el}\rangle$, including the references that complete both arms even when the probe is captured. The means are 79.089 and 100.355 here. This experiment explicitly trades a preloaded rotor state for a prepared pair and ideal auxiliary guides. Neither preparation follows from the order.

## Schedules, time and distance

**Causal execution passes a limited test.** Operations on incomparable interior sites act on disjoint ports, links and local memories. A carried supply follows the particle in its spatial mode. It is not an extra register that two spacelike gates update in place. On the two branches its controlled actions are block diagonal. The source and join are shared and causally ordered. Thus swapping incomparable interior operations does not change the product. [The simulator](apparatus.py) also propagates the arm frontiers in two distinct legal orders sorted by precursor count and by reverse descendant count. It checks common arrival amplitudes and hop totals. This is a directed circuit with a specified splitter, routing table and receiver. It is not an autonomous construction of these gates.

**Time remains underdetermined.** The count model reads the number of transfers, with an assigned shift, attenuation and initial bin width. Alternatively store the early arm for a−b extra bins, with the same attenuation during storage. Now $S=η^a$ and $C=S R e^{iqΦ}$. At d=4,n=512 detection drops to .55594 but q=1 incident modulation rises to .12474. Buffer counts require route knowledge. Even the operational classification of a no-click requires a close-of-trial signal, finite observation convention or the ideal infinite-packet limit.

As a rival, charge each hop the positive difference in serial ranks assigned to its endpoints. Arrival ranks telescope to n+1 on both paths. Detection becomes $η^{n+1}$, just $1.19\times10^{-14}$ at n=512. Place the charged move before the waiting loss on each such hop. Mean q=1 electric work on those 4D histories is 1.805 versus 2.312 under the two legal rankings. Treating the serial execution order as a physical schedule introduces a consequential hidden choice. No autonomous duration or self-triggered detector is identified here.

**Distance is a separate open gate.** The selected routes supply edge counts, not a spacelike length standard. The Wilson phase contains a projected area in the supplied embedding and an externally fixed field strength. Calibrating it by that same field would already use the geometry. Neither the loop phase nor photon travel has independently measured a length. A fundamental metric with identical record statistics remains possible for both tests.

## Verification boundary

Run `bash records/replay.sh` from LAW-0188 with Lean 4.19 on PATH and Python with NumPy, SciPy and z3-solver. The replay checks protocol hashes, regenerates the route and numerical logs, and reruns the finite tests.

- [Direct enumeration](verify.py) matches final carried levels, both initial energies, total currents, receiver Hadamards and the work sums over capture sites. It separately checks the calibrated source and the deliberately retained copy.
- [Lean](Record.lean) verifies flux balance, shell identities, the parity obstruction, arm matching, local decode, cancellation, bookkeeping and shift identities. [Z3](gates.py) tests polynomial and integer conditions, including the real scalar bound used after Cauchy–Schwarz and explicit alternative predictions.
- The scattering model, apparatus choices, Hilbert-space norm estimate, thermal assumptions and numerical statistics remain outside those formal checks. These are conditional predictions of a guided experiment, without a derivation of passive propagation, a common physical light cone or an interacting gauge field.
