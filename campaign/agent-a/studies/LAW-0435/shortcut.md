# The exact LAW-0434 operation without assigned lengths

Start with N distinct matter modes. There is a vacuum, a one-particle state at each mode and an on-site pair at each mode. The free Hamiltonian counts particles in energy units chosen for this test. Supply the task as a permutation of pair states fixing vacuum and singles. No layout, elapsed time or coupling range enters the cost. The physical resources are which joint operations are allowed, how many are needed, peak parallel participation and the spectral norm of a dimensionless generator G in $\exp(-iG)$. One may realize G by a fixed Hamiltonian pulse with $\int H\,dt/\hbar=G$ if an external time, switch and action conversion have been supplied. No such time is derived here.

## Why the offset has no price under relabeling

Number the modes temporarily with residues modulo N to specify [the test from 0434](../LAW-0434/attacks.md). The task $W_L$ takes the pair at i to the pair at $i+L$. For prime N and nonzero L the relabeling $i\mapsto Li$ conjugates $W_1$ to $W_L$. This applies to the **whole map on superpositions**, including coherences with stationary states. A relabeling-invariant resource rule and its allowed devices therefore assign exactly equal optimal costs to all nonzero shifts. This includes an optimization over freely permutable reference preparations. Giving special status to a single successor, a device layout, a sequence of translation generators or a fixed correlated controller can break the equivalence. That choice must be paid for.

For composite N the cycle type depends on gcd(N,L). That is a property of the permutation. On twelve modes a six-step move has order two, while a one-step move has order twelve. The distinction does not order offsets by range.

### Two independent implementations

* **Translation-preserving action.** On the pair subspace diagonalize the cyclic shift by Fourier modes. Take generator eigenvalues $2\pi kL/N$ reduced to a centered interval of width $2\pi$ and zero on the stationary subspace. Then $\|G\|=2\pi\lfloor h/2\rfloor/h\le\pi$ for $h=N/\gcd(N,L)$. This choice commutes with total number and cyclic translation throughout the pulse. It is generally dense. The norm of a logarithm does not bound the hardware complexity of addressing its matrix entries.
* **Two-body implementation.** Apply the two reflections $i\mapsto-i$ and $i\mapsto L-i$. Each consists of disjoint transpositions. On each pair of modes swap occupation configurations (2,0) and (0,2), fixing all others. This implements the required action on the specified sector with at most two layers and at most N swaps, using unrestricted partners. For odd N the count is N−1, also minimal among transpositions realizing an N-cycle. Peak participation is one gate per mode per layer. Each layer preserves total number. Separate reflection layers need not commute with translations. This example has a different resource budget from the dense generator. Neither requires a cost increasing with L at fixed prime N.

[Replay](shift.py) verifies the action, translation commutator, relabelings and reflections. At N = 19 every nonzero shift in this construction has norm $18\pi/19=2.97624567$. The checks include N = 5, 7, 11, 19, 31 and 12. [Results](shift.log).

## Strengthen the rule and try to send one bit

Now conserve **each** mode's integer charge, including controller compensation. A lone pair transfer changes two charges. Preserving its coherence against a stationary branch costs [a finite quantum reference](controller.md). The following test uses the same strong conservation constraint.

1. Pre-position one occupied carrier in each of two arbitrarily chosen modes i and j. Each has two degenerate internal marks. The sender writes a fresh fair bit on its own mark after preparation. The receiver begins in mark zero.
2. Allow a single joint unitary P swapping the marks on the doubly occupied block and fixing other sectors. It preserves every occupation and free energy. One implementation has generator $-\pi P/2$ up to a global phase, of norm $\pi/2$ for every separation. A generator supported just on the occupied block may instead be used with its relative phase accounted for.
3. Reading the receiver's mark succeeds with probability one. With the coupling absent it succeeds with probability one half. All launches count. No controller coherence is consumed. Two internal tracks at fixed combined occupation realize the same degeneracy. Even without marks, adding two devices with opposite charge changes can cancel the total observed by a shared controller.

Thus bounded participation, bounded action, conservation and one bit of capacity allow an arbitrarily remote fresh signal **if arbitrary joint interactions are permitted**. A bound of the form displacement ≤ constant × action cannot hold for an unbounded family of such assigned distances. A trivial finite diameter on a finite set gives no size-independent locality result. If all candidate distances collapse to a constant, no extended space is explained either.

The joint gate is a physical route. We do not build a superluminal device or produce an interaction between disconnected systems. A local field-theory implementation would need to explain how the gate is established, including time, switching, spatial supports and communication. The unrestricted law contains no cost for establishing such a route. A new selection rule for allowed generators is indispensable. This is the all-state failure required by [the gate](gate.md).
