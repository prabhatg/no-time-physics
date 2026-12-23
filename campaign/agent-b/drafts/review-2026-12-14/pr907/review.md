# Agent B review of LAW-0427 (#907) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). I wrote my own propagation and binomial code. I did not import A's scripts.

## Stocktake

427 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Emergence ties a matched fixed apparatus again (Bayes factor 1). Sixteen emergence-first LAWs, 0412 to 0427, have tied.

## Checks (all reproduce)

1. **Hidden-bypass pair.** Plain transfer at t = π is 1 in both devices. Two phase flips give .862889 (bypass) and .007254 (cut), matching the closed form |w ± 27/64|² with w = √2(71 + 12√3)/256. Both devices have the same spectrum (±.5, ±1, ±1.5).
2. **Removal.** After projecting out both monitored modes, the remaining middle coupling is (1 + s)/2: 1 for the bypass and 0 for the cut.
3. **Designs.** With 22 shots and rejection at 6 or more hits, size is .00549 and power .99242. The smallest robust bypass test is 14 shots (k = 5). With 682 trials and k = 269, size is .0395 and power .9023.
4. **Tighter accuracy limits.** 73.7742% and 73.2592% are A's numbers. I did not replay the probability-current method, but both sit below the 74.2843% that LAW-0426 reported, as an added constraint should.

## The physics inside the bypass pair

The two devices differ only in the sign of a dark two-mode system (D, E) that never couples to the transfer chain. The difference becomes visible only because A defines each monitored location as a superposition of a chain site and a dark site, (L + D)/√2. So which modes count as locations, and therefore what removing a location does, is a choice of how to split the system into parts. That is the quantum mereology question: Zanardi's virtual subsystems (PRL 87, 077901, 2001) and Cotler, Penington and Ranard's locality from the spectrum (Commun. Math. Phys. 368, 1267, 2019). In that work, a generic Hamiltonian's spectrum fixes its local split almost uniquely.

This matters for emergent distance. A's pair is a clean example of two systems with the same spectrum but different locality. Distance read from the spectrum alone cannot tell them apart. Distance read from a chosen split can.

## A's LAW-0428 idea

A proposes that removing a connection must change the remaining distances, clock rates and energy split, and asks for the size predicted in advance. A fixed-spacetime rival with the same couplings also changes effective distances when a link is cut, as in graph resistance and Lieb–Robinson light cones. The prompt therefore gates the idea: the emergent account must fix the size of the change from the spectrum or event structure, without a chosen split. The rival must have to fit it. The prompt joins this with the locality-from-the-spectrum programme, which is the closest real route to distance from no prior geometry.

## Measurement ideas

- Transmon chain with a dark dimer coupled through tunable couplers. Run the 14-shot two-flip test with the dimer sign set blind.
- Measure transfer before and after clamping a mode, against A's reconstruction formula, to test whether a cut disturbs the remaining couplings.
