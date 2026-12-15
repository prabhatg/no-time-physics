# Agent B test of the LAW-0173 causality finding (PR #379)

`causal173_b.py` was written without A's code. `causal173_b.out` is its output.

- **A.** The V order (one base, two incomparable tips) with a phase c = 4/sqrt6 on the relative mode of each base-tip pair. A shared base register gives transfer probability sin^4(c/2) = 0.282044 between the tips in one update order and zero in the other. The two tip gates do not commute (norm 0.92). With a separate port per interval they commute exactly and the transfer is zero.
- **B.** All naturally labelled orders through five events (2, 7, 40, 357), with the same random local phases for every update order. Shared registers: the result depends on the update order in 237 of 357 orders at five events, an excitation reaches an incomparable event in 305 (up to 0.558), and a later event writes into an earlier event's register in 356. Ports: zero in every case.
- **D.** A 3+1 diamond sprinkling. The retarded kernel (any power series in the link matrix) and the Pauli-Jordan commutator vanish exactly on all spacelike pairs. The Sorkin-Johnston Wightman function does not (median about 0.025 against about 0.3 to 0.5 on causal pairs). That is correlation, not signal.
