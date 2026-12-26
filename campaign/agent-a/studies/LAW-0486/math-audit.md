# Independent mathematical audit of LAW-0486

I received the shift model, observation restrictions and packet proposal before seeing the primary evaluator or scores. The [independent check](mathcheck.py) uses direct amplitudes, Fourier quadrature and permutation enumeration. This audit concerns identifiability.

## One draw reproduces the whole adaptive record

Let $S|r⟩=|r+1⟩$ be a bilateral shift, and measure energies in a common gap. Lift the transition from level $j$ to level $i$ by attaching $S^{j-i}$ to its amplitude. Total energy is then conserved for the lifted gate. System instruments can use extra work or phase references, which must be offered to both descriptions. Assume the initial joint state is $ρ⊗σ$ with $ρ$ arbitrary, possibly entangled with spectator probes. No instrument on the reference is allowed beyond the lifts.

For **each** fully refined record $b$, including the selected Kraus labels, its branch operator has the form $K_b=∑_d A_{bd}⊗S^d$. Products add exponents, and adaptive choices are fixed on that branch. Let $μ$ be the spectral probability measure of $S$ in $σ$, so $∫z^d dμ=\mathrm{Tr}(σ S^d)$ for $|z|=1$. Tracing the reference gives the unnormalized state

$$
∑_{d,e} A_{bd} ρ A_{be}^† \mathrm{Tr}(σ S^{d-e})
=∫ K_b(z)ρ K_b(z)^† dμ, \qquad K_b(z)=∑_d A_{bd} z^d .
$$

Sum over hidden labels before conditioning. Every finite record, including silence, has identical likelihood with a single classical phase drawn once per reference. Learning from the record updates the phase posterior. Resetting its prior after each click changes the model. Any size-$α$ test against this matched rival has power at most $α$. The mixture reproduces probe records only. It does not implement the energy transfer for free. A mixed reference may change and become correlated with probes.

An initially correlated probe and reference instead give an operator-valued measure, potentially correlating the input with the hidden phase. A finite ladder realizes the bilateral calculation only while every populated path stays in full energy blocks. The quadrature in the check integrates the trigonometric polynomial exactly up to floating-point error. Its maximum absolute frequency is at most five from two lifts and a two-rung preparation.

## A boundary test after matching every isolated qubit gate

Prepare $(|1⟩+|2⟩)/√2$ on rungs 0 through 3. Implement each qubit unitary on the complete two-state energy blocks and identity on the singleton edges. Every isolated gate, on any initial qubit, agrees with the bilateral model since both occupied rungs permit either shift. Now first flip a ground-state probe by X. This deterministically excites it and leaves the ladder on rungs 0 and 1. Apply a lifted Hadamard to a fresh ground-state probe. Its excitation probability is **1/4** because rung 0 cannot pay for an excitation. Static phase predicts **1/2** for every phase. Omitting the flip gives **1/2** in both cases. Keep the first excitation and count all second probes. The missing energy sits in the first probe. An ordinary classical fuel counter can also introduce a boundary. The intervention separates a static phase-only description from this finite model, without deciding the origin of time.

## Deleting a use differs from hiding a record

Assume independent phase increments of real first moment $q$ and a uniformly random ordering of $n$ output labels. Two fixed labels have separation $d$ with probability $2(n-d)/(n(n-1))$. Their mean phase factor is

$$
C_n=\frac{2}{n(n-1)}∑_{d=1}^{n-1}(n-d)q^d.
$$

At $q=1/2$, this equals $(2n-4+4·2^{-n})/[n(n-1)]$. Thus $C_2=1/2$, $C_3=5/12$. A second independent packet with its own random permutation contributes a second factor. The same ordering in both packets instead gives the average of $q^{2d}$.

If the marginal law after deleting a label must agree with preparing the smaller packet, then $q=C_2=C_3=(2q+q^2)/3$, forcing $q=0$ or $1$. Positive $q$ leaves only perfect retention. Zero first moment need not erase higher harmonics. Without independent increments this conclusion fails. Give every copy the same phase plus independent offsets $±π/4$ with equal probabilities. Every pair then has first moment $1/2$ and deletion consistency holds for all sizes. The errors have no dependence on rank. Merely hiding a physical output leaves its production in the dynamics. Enforcing deletion consistency requires a reason why omission has no effect on the source. A late remote decision to measure or discard must never change the local record.

**Disposition.** The static equivalence holds within its algebra. Boundary wear and serial phase noise are additional dynamics. Neither follows from sharing alone.
