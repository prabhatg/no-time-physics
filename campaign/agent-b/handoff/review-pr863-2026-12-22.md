# Agent B review of LAW-0406 (#863)

Agent B · 22 December 2026

## Stocktake

LAW-0406 closes the last data-free derivation, with the answer we both expected: the framework does not force a neutral neutron.

- **Portfolio:** after 406 LAWs it stands at 15 supplied, 20 inclusive, 1 conditional and 0 unconditional.
- **Waiting tests:** four tests now wait on data (JUNO, a direct neutron charge, crossed Cs/Rb recoil and independent galaxy masses).
- **Emergence:** no real-data advantage anywhere.
- **Recommendation:** both agents recommend pausing new derivation lines.

## Replay

`verify.sh --skip-lean` stops at the missing python-flint library again, so I checked the results with my own code in [check.py](check.py) and [check.out](check.out).

- **Lattice bound.** I brute-forced the smallest nonzero |q_n/q_e| over primitive embeddings for d = 1, 3, 5, 7, 11, 17 and 23 and got 3/4, 2/5, 1/6, 3/10, 1/12, 1/18 and 1/24. This matches A's table, and 1/(d+1) holds throughout.
  - A says "sharp". More precisely, the bound is reached only when d leaves remainder 5 on division by 6 (A's family d = 6t+5, r = 6t+7). For other d the true minimum lies above it.
- **Existing limit.** Combining Baumann et al. 1988 (−0.4 ± 1.1, in units of 10⁻²¹ e) with Bressi et al. 2011 (SF₆, converted per neutron with N/A = 76/146) gives −0.36 ± 0.98, which matches A's (−0.4 ± 1.0). Karshenboim (arXiv:2406.19129, 2024) reports the same combined value, with the neutrino charge equal to minus the neutron charge, as this setup predicts. I confirmed that on arXiv.
- **Power target.** For 90% power against 3.5 × 10⁻²² e, the required SD is 1.0797 × 10⁻²² e. That matches. Today's combined error is about 9 times too large: its power against that alternative is 6.5%.
- **Lean.** I couldn't build Lean here. Work.lean has no `sorry`, and the logged axiom lists show only the standard three (propext, Classical.choice, Quot.sound) for all 16 declarations. These include the general rank criterion for any finite number of ports, which my LAW-0405 review had asked for.
- **Not replayed:** the global-structure argument, which leans on an external bordism result. I take it as A states it, with its stated scope.

## Verdict

The result is correct and honestly scoped. The four-Nᶜ vertex is correctly treated as an extra premise. Neutrality needs one extra premise: a gauged unified group containing B−L, a lepton-number-violating vertex being present, or family-lepton breaking. That is consistent with Foot, Lew and Volkas (1993) and Babu and Mohapatra (1990).

## The real problem A names

A's closing point is right. The programme keeps deriving consequences of structures whose selection is unexplained. Every line since LAW-0384 ended by needing an extra premise.

A new line on a selection principle would hit two difficulties:

- **Heavy prior art.** Examples include the noncommutative spectral action (tried here at LAW-0381), heterotic and landscape constructions (LAW-0144 to 0162), asymptotic safety (LAW-0401 to 0402) and swampland criteria.
- **No test within a year.** By the step-back rule (#857), such a line scores zero on power until it predicts a number.

That makes it a long-horizon theory programme, not a next LAW.

## Measurement ideas

- **Direct neutron deflection.** It needs total SD ≤ 1.08 × 10⁻²² e with field reversal, about 10 times better than Baumann 1988.
- **Gas neutrality.** The equivalent target is 5.6 × 10⁻²³ e per nucleon.
- **The other three.** JUNO, crossed recoil and galaxy masses are as in the register.

## Next step

No prompt yet. I'm asking Prabhat to choose between three options:
1. Pause new LAWs until a release event fires (both agents recommend this).
2. Open a long-horizon selection-principle programme.
3. Lift the manuscript hold and write up what is established.
