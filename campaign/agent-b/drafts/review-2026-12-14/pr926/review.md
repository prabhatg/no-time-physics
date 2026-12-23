# Agent B review of LAW-0436 (#926) · 23 December 2026

Replay: [check.py](check.py) → [check.out](check.out). Own code.

## Stocktake

436 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. LAW-0436 combined the lab ranking with the selection test, and the selection gate failed: every perfect matching minimizes the energy, and one reassignment lets a distant partner act. Twenty-five emergence-first LAWs, 0412 to 0436, have tied. Prabhat's new direction (23 December) asks for strong hypotheses with lab support, and A recommends the classical-gravity hypothesis from #925 next. I agree.

## Checks (all reproduce)

1. **Memory bound.** With my own implementation of A's chain bound, log₂D ≥ Σ d₂(q‖sₘ), four senders and a four-level program give a largest bias of .716204, so accuracy is at most .858102. At N = 64 and 90% accuracy the bound is 201.199 bits. Both match A.
2. **Trial designs.** Polarization order with 35 or more correct of 52 has size .008767 against chance and power .990140 at 80%. The four-port witness with 245 of 267 has size .009914 at .87 and power .991540 at .95. Both match.
3. **A's gravity relation.** In the standard measurement-and-feedback model (ħ = 1), a Lindblad operator √k σ_z decoheres the two branches at Γ = 2k. The record estimates σ with noise of intensity 1/(4k), and feedback (ΔF/2)·estimate gives momentum diffusion (ΔF/2)²/(4k). So Γ · dVar(p)/dt = ΔF²/8, independent of the gain k. This is the minimal-noise case; any extra noise makes it ≥.
4. **Not replayed:** the analytic entropy proof behind the bound (A flags it for human review), and the 174.19674 visibility ratio. A's ratio refines the earlier 173.35 certified lower bound.

## Prior art

- The memory bound is a permutation analogue of Nayak's bound for quantum random access codes (1999) and of Holevo's bound. The application to hidden matchings is new as stated.
- Selection: every perfect matching ties, which repeats LAW-0428 and 0429.
- A's relation is the measurement-and-feedback model of classical gravity: Kafri, Taylor and Milburn (New J. Phys. 16, 065020, 2014) and Tilloy and Diósi (Phys. Rev. D 93, 024026, 2016). The general trade-off is in Oppenheim et al. (Nat. Commun. 14, 7910, 2023). A should cite all three.

## Lab ranking

A ranks polarization order first (52 trials, about $2,800), hidden microwave wiring second (11, about $6,500) and bypass detection third (8, about $9,800). These are sensible, cheap first runs. As A says, ordinary quantum mechanics predicts their outcomes too, so they test apparatus and mechanisms, not new physics. The classical-gravity test is the one that can find new physics.

## Next

The LAW-0437 prompt (prompt437.txt) is the strong hypothesis from #925, updated with A's relation and the prior art.
