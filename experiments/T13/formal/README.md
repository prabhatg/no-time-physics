# Why both real quadratures vanish in the T13 apparatus

Assume a real, static, zero-diagonal Hamiltonian with the off-diagonal support in the T13 protocol. Launch at one vertex in S. Read either probe by tracing over the individual receiver sites. Then the real source–probe quadratures vanish at every gate with nonzero acceptance, for *all* real values of the permitted hoppings and exchanges. This statement applies separately to each route and supplies no predicted B phase or population.

## Phase parity at the receiver

The locked arm pairs are (`AB.`, `BA.`) and (`.AB`, `B.A`). Each has 40 spatial sites and 124 undirected edges in its 120-state combined basis. Both independent Hamiltonian assemblers have exactly the checked support at the locked controls.

Give each site a spatial bit h, with opposite bits at either end of a hopping. The arms form an eight-edge cycle, which is even. The outgoing receiver chain is a tree attached at one vertex, so it preserves bipartiteness. Assign internal bit 0 to S and 1 to both A and B. The combined bit is h XOR the internal bit. Hopping flips the spatial bit. Local S↔A and S↔B exchange each flips the internal bit. Every represented Hamiltonian edge therefore flips the combined bit, regardless of the real sign or magnitude of its weight.

Take the real launch vector e. A contribution to Hⁿe at a given basis state is a product of n real matrix entries along a walk. States with the launch color receive terms only from even n. Those with the opposite color receive terms only from odd n. In the finite-dimensional exponential, each real coefficient from Hⁿe is multiplied by (−it)ⁿ/n! in the chosen units. Thus the amplitudes in the two color classes are respectively real and purely imaginary. The zero amplitude satisfies either restriction. A common initial phase cancels from all the coherences.

At a fixed receiver site u, states (u,S) and (u,j) have opposite colors for j=A,B. Therefore Re(ψ[u,j] conjugate(ψ[u,S])) = 0. Tracing positions sums these zero real parts, and division by the positive acceptance preserves zero. The imaginary parts and probe populations remain free to vary. A position-coherent receiver with cross terms between different sites, site-dependent detuning or a phase-bearing hopping needs a separate argument.

## What the analyzer actually measures

For the signed A phase let q be either Q_A or X_A. At a given receiver site the Q analyzer projects onto amplitudes (s±i a)/√2, and the X analyzer onto (s±a)/√2. Summing over sites and conditioning on collection gives

    P(+) = (1 − p_B + q)/2
    P(0) = p_B
    P(−) = (1 − p_B − q)/2.

The nominal A analyzer is silent on its spectator B. The zero outcomes count that spectator. Matching p_A, Q_A and acceptance m and obtaining X_A = 0 on both routes still leaves p_B unconstrained by the selection. The two A analyzer distributions coincide at a common signed mean precisely when p_B also coincides. For unconditional launches, multiply the three displayed probabilities by m and include noncollection with mass 1−m. These are statements about the specified readouts and do not identify equality of the joint receiver states or of all measurements involving A.

## What was checked

| Artifact | Scope |
|---|---|
| `Bipartite.lean` | Lean 4.19.0 verified `T13.hop_flips`, `T13.exchange_flips`, `T13.walk_color` and `T13.flipN_twice`. All four are axiom-free. The statements cover the binary joint coloring and parity of an arbitrary finite walk on a graph whose edges flip the color. |
| `readouts.smt2` | Z3 4.13.3 rejected a nonzero real coherence for opposite real/imaginary amplitudes, a violation of either projector formula, and equality of either signed outcome probability at a common mean with distinct spectator populations. |
| `verify_coloring.py` | The checker reconstructs all allowed spatial/internal edges from the two locked arm words. It checks both Hamiltonian assemblers at the locked controls against this support, the two-color assignment on every edge, and opposite phase classes at every receiver cell. No Hamiltonian propagation or B scoring takes place. |
| Argument above | The expression for powers as weighted sums of walks, convergence of the finite-dimensional exponential, and the partial trace are analytical steps. The tolerance of the three-number route match and any separation of B are outside these certificates. |

## Replay

Run from this directory using the saved route lock in the parent experiment directory.

    python3 verify_coloring.py ../locked.csv
    python3 check.py
    lean Bipartite.lean

The saved outputs of these commands are `coloring.csv`, `z3.log` and `lean.log`, respectively. The Z3 runner uses the executable or its shared library. Lean uses only the 4.19.0 distribution, release commit 6caaee842e94. The Lean log includes the result of `lean --version` as its first line.
