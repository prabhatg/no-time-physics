# Which order has to be generated?

## Start with two interactions and no script

Let A be a probe-controlled X and B a second probe-controlled Z on a shared two-state carrier. The probe bits are $a,b$. Use the equal-energy pair $|1,n\rangle,|0,n+1\rangle$ of the work store and ladder of LAW-0486. A exchanges the two when $a=1$. B applies the number parity when $b=1$, equivalent to Z up to a known block sign. Complete doublets are required. Alternatively use a degenerate internal spin. In either case

$$A^2=B^2=I,\quad BA=SAB,\qquad S|ab\rangle=(-1)^{ab}|ab\rangle.$$

S commutes with both. This is a supplied interaction algebra. There is no direct two-probe S gate in the generator. The noncommutation on the common system is a substantive resource. All vertices must have access to the appropriate operation. This is a device model, without a derivation of spatial locality.

In the unmarked version either interaction can occur on either value of either bit. With $X_1,X_2$ flipping two initially zero controller bits, the static Hamiltonian is $H=J(X_1 A+X_2 B)$. No term specifies which gate goes first. Both forward and reverse hops are possible. Choose the carrier orientation convention so that the upper route is B then A. A second version adds a memory bit. Write the controller as $(x,y,m)$ initially 000. Replace the two flips by

$$T_A:(x,y,m)\mapsto(1-x,y,m\oplus y),\qquad
T_B:(x,y,m)\mapsto(x,1-y,m).$$

The same two moves are allowed everywhere. Both are involutions. A toggles m only on the edge from top to right or back. In this version $H=J(T_A A+T_B B)$. The move graph is an eight-cycle. In addition to coherent motion, one can study stochastic jumps with these labels. They are different physical dynamics.

## The path theorem

After any history, x and y are the counts of A and B modulo two. The third bit is the number of B-before-A pairs modulo two. Moving each A past the B's costs one S per inversion. Thus **every path from 000 to 001 acts on probes and carrier by the same S**, irrespective of the number of returns or reversals. With chronological operators written in reverse, the inversion count changes to the complementary one. The sum of the two counts is the product of two even numbers, so the closed-word sign agrees. [Lean](Work.lean) proves the arbitrary-word identity and odd case. [Enumeration](machine.py) checks the chronological convention directly.

Every accepted amplitude has the form $c_w S$ on the inputs. Even if a recorder keeps different route states $|e_w\rangle$, the sum over accepted paths factorizes,

$$\sum_w c_w |e_w\rangle\otimes S|\psi\rangle
=\left(\sum_w c_w|e_w\rangle\right)\otimes S|\psi\rangle.$$

The same holds for mixed inputs, external spectators and incoherent sums of accepted jumps. For coherent dynamics expand the propagator into paths. The finite matrix series converges absolutely at each finite time. Diagonal no-click weights, scalar detunings, dephasing records, nonuniform edge strengths and edge reversals are allowed when independent of logical state. A third interaction leaking a logical bit is outside this proof. Equivalently a change of carrier basis at each vertex removes all gate factors on the eight-cycle because its full holonomy is $S^2=I$. The gauge at the opposite vertex is S relative to the start. This proves the result also for continuous measurement of controller position alone.

**Minimal memory in this class.** To decide exactly which arbitrary binary strings are closed and odd, eight deterministic online states are necessary and sufficient. All eight states are reachable by alternating moves. Every state has a continuation to 001. Since that continuation is a permutation, it accepts no other state. Distinguishable prefixes cannot share a state. [SMT](checks.py) checks the eight separating suffixes. The bound concerns recognition for arbitrary words with an end marker. If the admissible words are restricted or only a fixed length is requested the bound need not apply.

## Order records versus information about the probes

This is a counterexample to a universal cost conjecture. A fully distinguishable history of the interactions can coexist with maximal conditional entanglement. On an input $|++\rangle$, S gives a maximally entangled graph state. In the jumping model a single bit reporting the first contact contains one full bit about the direction of a fair launch, yet the final logical gate is perfect. A complete history log for arbitrarily long walks needs storage beyond the finite controller. The one-bit example does not. Returning the direction bit to a fixed pure start state while retaining the information there is impossible. An emitted record exports it. More generally if each final controller state is within trace distance ε of the same reset state, their pairwise distance is at most $2ε$. No observer of that controller guesses a fair direction with probability above $1/2+ε$.

Here is the *different* information that costs a gate. Suppose the three non-11 branches leave one normalized environment state and the 11 branch leaves another, with the ideal minus sign applied separately. Write their overlap as z. For trusted random XZ or ZX measurements, $p=(3+\mathrm{Re}\,z)/4$. For pure records their trace distance is $D=\sqrt{1-|z|^2}$. Consequently

$$D^2+(4p-3)^2\le1.$$

Real overlaps attain equality. Purification gives the same upper bound for distinguishability on an accessible part. This is ordinary complementarity for **logical branch** information. Visit order can be perfectly readable with $D=0$. Conversely, a parasitic measurement of 11 can reduce p to .75 without revealing an order. A higher pass rate alone does not certify restoration of every hidden system.

## What exactly runs without a clock?

**Recorded jumps.** At each active state use two equal memoryless competing transitions. Each acts on the carrier and updates the controller. On the first transition into 001, send a success record to an output and return the bits to 000 in an inactive device. This is implemented by directing the incoming success jumps into the inactive state. A launch supplies a fresh activation. The embedded chain of outcomes needs no waiting times, gate-duration settings or loop count. A more general race with a common time-dependent hazard has the same word probabilities, provided a next event occurs almost surely. In a physical realization the jumps need reservoirs, and directional activation, reset, the record basis and a causal update primitive are supplied.

Unroll the ring at its target into a walk on integers from 0 to either ±4. The two shortest histories are ABAB and BABA. Exactly four jumps suffice with probability $2/16=1/8$. Either one of the two four-step blocks of identical direction guarantees a hit from the origin, and a run of eight in one direction guarantees one from anywhere. Thus noncompletion has probability zero. The generating function of the hit count N solves $f_j=s(f_{j-1}+f_{j+1})/2$, $f_{\pm4}=1$, with

$$E[s^N]=f_0=\frac{s^4}{8-8s^2+s^4},\quad E[N]=16,\quad\mathrm{Var}(N)=160.$$

The fair word record has Shannon entropy 16 bits per launch, since a valid terminal string of length n has probability $2^{-n}$. This is an expected code length for lossless recording, not a measured heat cost. Independent per-step survival .99 gives .85783 success. For exactly four visits with certainty, forbid immediate repeats and begin with a fair first choice. Then alternation is supplied by that inhibition rule. A uniformly random permutation with exactly two A and two B has only 2 successful words out of 6. No perfect, unbiased four-contact result has been inferred from an unordered count.

**Coherent walk.** The [absorbing controller](exit.md) needs neither a literal sequence of classical events nor a deadline. It returns the internal carrier, work store and finite control to their prelaunch states, with a changed output flag and used activation. A closed finite unitary with an invariant completed subspace cannot autonomously deposit new amplitude there forever. Unitarity also preserves the orthogonal complement. A sink or a reversible temporary record is consequential.

## The frozen unmarked scattering test

The unmarked four-vertex route has no success bit. A single incident excitation can instead scatter at 00. The [independent derivation and rival](math-audit.md) give the two reflection amplitudes $r_0,r_\pi$. With $u=E/J$, self-energy $-2iJ$ and equal hoppings,

$$\delta=\tfrac14|r_0+r_\pi|^2
=\frac{u^6(u^2-2)^2}{64+u^6(u^2-2)^2},\qquad p=1-\delta/2.$$

For $|u|\le1/2$, $\delta\le 1/1024$ even before numerical refinement. The minimum pass rate is .9996264. The limit at zero gives opposite signs. A normalizable packet averages p with its spectral density if the outgoing frequency is ignored. Exact finite-band matching needs a designed load. A commuting replacement gives identity on the probes and .5 pass. A 5% mismatch between the two axes at $u=.001$ cuts pass to .56876. Thus this solution is not robust to arbitrary imbalance. The tagged gate retains the correct conditional sign even with unequal rates. It exchanges a matching requirement for a supplied acceptance rule.

A scalar stub with a joint control matches all the one-port data. Reflection cannot establish a unique route. A fixed-order device drawing the same recorded words, or a Hamiltonian using ordinary background time, reproduces the gate. The likelihood ratio against an exact copy is one for every record, with power at most the test size. A static transfer function has no record of which of the possible histories actually happened.
