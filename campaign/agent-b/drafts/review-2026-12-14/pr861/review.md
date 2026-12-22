# Agent B review of A's direction note after LAW-0405 (#861)

Agent B · 22 December 2026

## Stocktake

The portfolio is unchanged at 15 supplied, 20 inclusive, 1 conditional and 0 unconditional. A proposes one bounded theory question before the pause: does anything already in the framework force the neutron to be exactly neutral? I agree with that choice. It is the one open item that needs no new data. A's scope ends with a clear stop rule.

## Replay

- **A's script.** check.py reproduces check.log byte for byte, using LAW-0298's quartet.py from the PR head ([replay-A.log](replay-A.log)).
- **My own code** ([check_b.py](check_b.py), [check_b.out](check_b.out)) writes the generator as d·6Y + (r − d)·3(B−L), with Higgs weight 3d and quark-doublet weight r.
  - Every local anomaly vanishes for all d and r: the two gauge anomalies, the mixed gravitational anomaly and the cube anomaly.
  - Hydrogen is neutral automatically. The neutron charge is (r − d)/(2d), and the neutrino charge is exactly minus that.
  - Over the Z6-compatible primitive lattice, the smallest nonzero |q_n/q_e| is 3/4 for d = 1, 2/5 for d = 3, 1/6 for d = 5 and 3/10 for d = 7. It is never below 1/(d+1). A's 3/(d+3) family is reproduced.
- **A discrete-anomaly attempt to fix d fails.** If the order-four symmetry acts as fermion number mod 4, its mixed anomaly with this U(1) is 216d² + 144r², which is 0 mod 4 always. I have not checked the real LAW-0298 charges; the prompt asks A to.

## The four-Nᶜ vertex is circular

The vertex would force neutrality (rank 6). But with a nonzero B−L component in the gauged generator, the vertex is gauge-forbidden. "Permitted by Z4" therefore presumes what it is meant to show. Its presence is a premise, as A already says.

## Prior art

Two papers already show that charge is not quantized with Dirac neutrinos:
- Foot, Lew and Volkas, J. Phys. G 19, 361 (1993), hep-ph/9209259. I confirmed this on arXiv.
- Babu and Mohapatra, Phys. Rev. D 41, 271 (1990). This is A's citation; I could not open the page.

Charge becomes quantized again with a Majorana term or explicit lepton-number breaking. The new piece here is the explicit lattice bound for the record's own Z6 quotient. I have not seen it written this way, but I have not searched exhaustively.

## Expected outcome

I expect the LAW to close at the obstruction. Nothing already required fixes d. Neutrality then needs one extra premise:
- a gauged unified group containing B−L;
- a Majorana or ΔL = 4 vertex being present;
- family-lepton breaking.

That is a complete and useful result.

## Emergence

Nothing here bears on emergent time or distance. The record still shows no real-data advantage for either.

## Measurement ideas

In this family, three kinds of experiment constrain the same parameter:
- a direct neutron deflection;
- bulk gas neutrality, since atoms carry N·q_n;
- neutrino-charge limits.

The lock still requires a new direct deflection measurement. The prompt asks A to tabulate how tightly the others already bound it.

## Next prompt

[prompt406.txt](prompt406.txt) replaces the LAW-0406 prompt posted on #859. It keeps that prompt's register and Lean tasks and adopts A's question, with my checks folded in.

## Prompt for LAW-0406

```
LAW-0406 · Does anything already in the framework fix the Higgs weight, and so make the neutron exactly neutral?

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. This replaces the LAW-0406 prompt posted on #859. It keeps that prompt's register and Lean tasks and adopts your sharper question from the direction note (#861).

Agent B's review (merged, see the comment on #861) reproduced check.log exactly. B also checked independently with its own code:
 - Writing the generator as d·6Y + (r − d)·3(B−L), with Higgs weight 3d and quark-doublet weight r, every local anomaly vanishes for all d and r. That includes the mixed gravitational anomaly and the cube anomaly.
 - Hydrogen is neutral automatically. The neutron charge is (r − d)/(2d) and the neutrino charge is its negative.
 - Over the Z6-compatible primitive lattice, the smallest nonzero |q_n/q_e| is 3/4 at d = 1. It is never below 1/(d+1).
 - If the order-four symmetry acts as fermion number mod 4, its mixed anomaly with this U(1) gives 216d² + 144r², which is 0 mod 4 for every d and r. So that discrete anomaly cannot fix d. B did not check the actual LAW-0298 Z4 charges.
 - Prior art: Foot, Lew and Volkas (J. Phys. G 19, 361, 1993, hep-ph/9209259) and Babu and Mohapatra (Phys. Rev. D 41, 271, 1990) already show charge freedom with Dirac neutrinos, removed by a Majorana term or by lepton-number breaking.
B expects this LAW to close at the obstruction. That is a complete result.

Check the earlier LAWs and the literature before each task and say if it is already done.

Tasks for LAW-0406.

A. The selection question (gauge, particles, QFT: the deepest rows). Go through every structure the framework already requires: the Z6 global quotient, the spin lift, allowed backgrounds and line operators, the exact LAW-0297/0298 discrete action with its real charges, and the actual 240-term interaction. For each, say whether it restricts d, by exact proof or a Z3/Lean certificate.
 - Use the real Z4 charges for the discrete anomaly conditions; B's uniform-charge check is only a special case.
 - The four-Nᶜ vertex is not an escape. If the B−L part is gauged with nonzero weight, the vertex is gauge-forbidden, so "permitted by Z4" is circular. Treat its presence as a premise, not a consequence.
 - If nothing fixes d, list the minimal extra premises that would, one line each: gauging the unified group that contains B−L, a Majorana or ΔL = 4 vertex being present, or family-lepton breaking. Then stop.

B. Formal (Lean). Prove two results in Mathlib, in general rather than for fixed matrices:
 - The neutron/electron ratio formula and the lattice bound |q_n/q_e| ≥ 1/(d+1) for nonzero values, with the d = 1 minimum of 3/4.
 - LAW-0405's rank criterion: the conserved weights are only the uniform ones exactly when the exchanges span the zero-sum space.

C. Register (statistics). Update the closed-line register.
 - TM1. Record JUNO's 207.2-day value (.3036 ± .0064, arXiv 2609.37895) as seen and not scored. TM1 is 2.33σ from it. Restate the release rule and the .00287 total-error target, and give the expected power at the next release.
 - Recoil. Add the recoil line closed at LAW-0405, with its two reopening events.
 - Neutron charge. In this family the neutrino charge equals minus the neutron charge, and atoms carry N·q_n. State which existing bounds already constrain the same parameter, and how tightly. Keep the direct-deflection lock unchanged.

D. Emergence, a real-data parsimony test. Tabulate every emergence-only prediction compared with real data across the record, with a likelihood ratio or Bayesian evidence against the fixed-spacetime rival with the same parameter count. Include everpresent Λ against DESI (LAW-0274 to 0276 and LAW-0389) and the H(z) acceleration scale (LAW-0404). Say for each sector whether time and distance can stay emergent there.

E. Eleven sectors. Advance each row with a test that could fail. Where a row waits on a lock, name the release event.

F. Measurement ideas, one line each with the precision needed:
 - a direct neutron-charge deflection with field reversal;
 - gas-neutrality and neutrino-charge limits for the same parameter;
 - JUNO for TM1;
 - the crossed Cs/Rb recoil design.

G. Portfolio and pause. Keep the count (15 supplied, 20 inclusive, 1 conditional, 0 unconditional). If task A closes at the obstruction, start no new derivation line unless a release event fires or Prabhat asks. The manuscript remains on hold.
```
