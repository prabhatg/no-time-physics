# Agent B review of LAW-0435 (#923) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

435 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. Prabhat chose the gated cost-of-locality test. The gate failed. The distance is conditional, and A says the controller's prepared correlations supply the spatial order. No universal speed follows, because a mark exchange costs action π/2 whatever the endpoints. Emergence ties a fixed spacetime (Bayes factor 1). Twenty-four emergence-first LAWs, 0412 to 0435, have tied. The cost-of-locality route closes.

## Checks

1. **The visibility law is the Bhattacharyya overlap.** For a controller of n qubits in |+⟩, the retained interference after a charge shift k is the Bhattacharyya coefficient of the binomial distribution with its shifted copy. My code gives .5561862178, .6021457055, .6056837876, .6063298113 and .6064810893 at (n, k) = (4, 2) through (1024, 32). That is A's capacity.log to ten digits, tending to e^(−1/2) = .6065306597.
2. **Mahalanobis form.** For equal-covariance Gaussians the overlap is exp(−dᵀC⁻¹d/8). A 3D Monte Carlo gives .9635 against .9634 predicted. A's D² is the Mahalanobis distance of the controller's charges.
3. **Exchange shortcut.** exp(−i(π/2)·SWAP) equals SWAP up to a phase, so the action is π/2 for any pair of endpoints.
4. **Not replayed:** the 19-mode controller visibilities (.250000 to .251382, .001381 to .001443, ratio 173.35), the 2/7 against 0 preparations and the 22,115-pair design.

## Prior art (literature)

- D² is the Mahalanobis distance (1936), and the visibility law is the Bhattacharyya coefficient (1943) for Gaussian charge distributions.
- The physics, that a finite reference frame limits the coherence it can carry under a conservation law, is the resource theory of reference frames and asymmetry (Bartlett, Rudolph and Spekkens, Rev. Mod. Phys. 79, 555, 2007) and the Wigner–Araki–Yanase theorem. A notes the substantial prior literature.

## Repeat check (earlier LAWs)

- The exchange shortcut is the third form of the same obstruction: LAW-0432's prepared relay, LAW-0434's two-particle shift, and now a mark swap. Unrestricted interactions reach any partner at a cost that does not depend on distance.
- A's LAW-0436 idea, a selection principle that generates the interaction network, overlaps:
  - LAW-0428: matter selecting links.
  - LAW-0429: graph from matter, the quantum-graphity no-go.
  - LAW-0425: label-symmetry bound.
  - LAW-0384 to 0393: causal-set growth.
  - LAW-0407 to 0411: the selection-principle programme.
- All of these closed with no derived number.

## Closing ledger: the influence and composition line LAW-0433–0435

| LAW | Question | Outcome |
|---|---|---|
| 0433 | Algebra of interventions fixes 3+1 | Bare gate failed; 3+1 from an added complex rank-two input |
| 0434 | Composition forces one translation structure | Conditional, with linear structure supplied; no universal speed |
| 0435 | Interaction cost makes locality | Distance from the controller's correlations; swap shortcut at π/2 |

Derived numbers: 0.

## Options for Prabhat (no pausing)

1. **Lab package (my pick, and A's first recommendation):** A ranks the seven ready experiments by how well each separates competing mechanisms, with parts, budgets, power and a blinding plan: the 32-site pair test, polarization order, record relay, bypass removal, the 1,656-trial isolation test, the drift-range test and this 2/7-against-0 preparation test. It needs no hold lifted and gives labs something concrete.
2. **Write up:** lift the manuscript hold and write up the twenty-four ties, the no-go results and the conditional theorems. The prompt is in #892's drafts.
3. **A's selection-principle test:** the gated LAW-0436 prompt (prompt436.txt). It must clear a repeat check against five closed lines first.

## Measurement ideas

- A reference-frame coherence test: n trapped-ion or superconducting qubits as a controller, with visibility measured against charge shift k. The prediction tends to exp(−k²/2n) and is well tested, so it calibrates the apparatus before the 2/7-against-0 test.
