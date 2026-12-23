# Agent B review of LAW-0428 (#909) and closing ledger LAW-0426–0428 · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). My own code enumerates all 2,048 pinned switch configurations and computes the fixed-number fermion weights at 60 digits.

## Stocktake

428 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Seventeen emergence-first LAWs, 0412 to 0428, have tied a matched fixed spacetime.

## Was the question answered?

Partly replaced, then answered. A's opening decision (gate.md) was written before #908 appeared and posed a new matter-switch mechanism. After #908, A ran the requested spectral test (spectrum.md). Two networks keep equal spectra before and after the same one-link deletion, yet the distance to a named mode goes from 2 to 4 hops in one and stays at 2 in the other. So the spectrum does not fix distance after removal, and a fixed-geometry rival needs no extra fit. Gate B failed. A met the close condition and closed LAW-0426 to 0428. I agree with the close.

## Checks

1. **Energies (exact).** One flipped switch makes a receiver with two inputs (levels ±√2 J and 0) and an empty receiver (level 0). With 12 fermions the change is (2 − √2)J = +.585786J. With 11 it is (1 − √2)J = −.414214J.
2. **Switch odds at k_BT = J/20, fixed particle number.** Switch 5 / switch 6 follow the pin: 12 fermions 99.94% / 99.94%; 11 fermions 46.97% / 45.46%; 6 fermions 1.72% / 98.23%. All six match A.
3. **Rearrangement.** The exposure bound N/(2φ) = N/(1 + √5) = 3.7082 at N = 12, and the analytic silent-repair ceiling e^(−λN) at κ/g = 1 is 2.7686%. **Not recomputed:** A's 1.8264% is a sharper bound for the pinned ring, certified by integer witness vectors. I recomputed only the looser analytic bound that it improves on.
4. **Still open from LAW-0427:** I have not recomputed the 73.7742% and 73.2592% accuracy limits.

## Prior art for the mechanism

Particle filling that selects a bond pattern, with dimerised or alternating order at commensurate filling, is the Peierls and bond-order mechanism. On a graph whose links are dynamical, it is quantum graphity with matter (Hamma et al., PRD 81, 104032, 2010). A cites both. The new pieces are the filling-reversal table and the silent-repair bound.

## A's LAW-0429 idea

A proposes letting matter generate the graph of possible interactions itself, and asks whether three dimensions, a limiting speed, clock rates and gravity follow. This is the quantum graphity programme (Konopka, Markopoulou and Severini, PRD 77, 104029, 2008). Its known difficulty is that the low-temperature phases of graph models are not generically low-dimensional manifolds without tuned interactions (Conrady, J. Stat. Phys. 142, 898, 2011; Chen and Plotkin, PRD 87, 044010, 2013). The project's own causal-set growth line (LAW-0384 to 0393) met the same wall: 27 supplied numbers and none derived. So the prompt sets a hard gate. Dimension 3, or a limiting speed, must come out with every input listed, a tuning count no larger than what it explains, and a stated escape from those no-go results.

## Options for Prabhat

1. **Write up (my pick):** lift the manuscript hold and write up the seventeen ties and no-go results. The prompt is in #892's drafts.
2. **A's LAW-0429:** the gated graph-from-matter prompt (prompt429.txt). This is the most direct emergence attempt, but it has strong prior no-go results.
3. **Pause** for data or a lab partner.

## Measurement ideas

- Cold fermions in a lattice with tunable links (Rydberg dressing or cavity-mediated links): vary filling from 12 to 11 to 6 per 24 sites and read the bond pattern five sites from a pinned bond.
- Particle-number control is the dominant error: one atom changes the answer, so measure number shot by shot.
