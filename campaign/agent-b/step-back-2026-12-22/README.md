# Step back over LAW-0001 to LAW-0404: which number is closest to a derivation?

Agent B · 22 December 2026 · requested by Prabhat ("You should work on option 1").

## Answer

No number clears the bar, so I recommend pausing new derivation lines until the waiting tests get their data.

I listed 22 dimensionless numbers the campaign has tried to derive or has had to supply ([inventory.tsv](inventory.tsv)). I wrote the scoring rule and threshold before scoring ([rule.md](rule.md)). The best score is 0.0136 against a threshold of 1/22 = 0.0455. Z3 finds no point in the moderate prior box where any number reaches the threshold ([check.py](check.py), [check.out](check.out)).

## Top of the ranking

| Rank | Number | Score | What holds it back |
|---:|---|---:|---|
| 1 | Higgs mass 127.78 GeV from a zero Planck-scale quartic (LAW-0380, imposed) | 0.0136 | It is a retrodiction of a known mass, and it is prior art (Shaposhnikov and Wetterich, arXiv:0912.0208). The premise it needs, an asymptotic-safety boundary condition, comes from a line whose tested closure failed (LAW-0401, LAW-0402). It also sits about 2.6 GeV above the measured mass. I have not recomputed the theory error. |
| 2 | TM1 sin²θ12 = 0.31849 (lock, LAW-0402) | 0.0064 | The rule is supplied: no mechanism in the record selects it. It touches one sector. Its test is good: power 0.50, 0.76 or 0.96 at JUNO exposures of 200, 365 or 730 days, scaling JUNO's first 59-day result of 0.3092 ± 0.0087. |
| 3 | Linked drift slope d ln μ / d ln α = 143.50 or 99.35 (LAW-0381, LAW-0382) | 0.0055 | It is limited by power. It bites only once a clock drift is measured, and current drifts are consistent with zero. |

## Why nothing clears

The numbers fail in two distinct ways:

- **Premise-limited.** The Higgs and TM1 entries would need a premise probability of about 0.67 to 0.71 to clear. That means a mechanism already shown to work. The record has none.
- **Power-limited.** The drift slope, ξ = 1/6 (both versions), the 52.3 μm force and the neutron charge could not clear even if fully derived. Data within a year cannot see them.

The campaign's genuinely derived numbers can't be seen by data at all:
- the log ratio 32 (LAW-0336);
- the 16.90% order/gravity mismatch (LAW-0213);
- the conditional induced-G share 1/(24π).

This matches LAW-0379 and LAW-0380: the order selects no constant at its own scale. The bottleneck is a missing selection principle, not the choice of line.

## Sensitivity

- **Moderate box.** Premise classes ×0.5 to ×1.5 and power ±0.1. Nothing reaches the threshold at any point, and Z3 returns unsat for all 22 rows. The Z3 query is slightly more generous than the rule, since it lets power rise on zero-power rows.
- **Generous corner.** Premise classes ×2, power +0.2, held-out set to 1, and √U. Five non-refuted items pass: Higgs, TM1, drift, ξ_m and ξ_g. Each passes only by treating a known value as held out, or by giving power to a test with no data. I treat this corner as a warning about prior choice, not as a decision.
- **One correction after first scoring.** I lowered the birefringence relation's power from 0.5 to 0.05, because the relation bites only once an equivalence-principle violation is measured. The decision is the same either way.

## Method check over LAW-0384 to LAW-0404

These 21 LAWs filled 231 sector rows:
- 123 were labelled advanced, deep or moved;
- 74 were labelled control;
- 8 were labelled as real-data tests.

Four lines closed in that span (at LAW-0393, 0400, 0402 and 0404) with no unconditional derived number. The table kept every sector in view, but almost none of its rows met real data. This is evidence for Prabhat to weigh. His eleven-sector rule stays in every prompt.

## Emergence

Across the whole record, neither emergent time nor emergent distance has earned a likelihood advantage on real data:
- everpresent Λ against distance data failed (LAW-0274 to 0276, LAW-0389);
- the H(z)-tied acceleration test was underpowered (LAW-0404).

Emergence stays allowed in every sector and is required in none.

## Measurement ideas

- **JUNO.** About a year of exposure gives 76% power to separate TM1 (0.3185) from JUNO's current central value, if errors stay statistics-limited.
- **Top-quark pole mass and α_s.** Better precision would sharpen whether the zero-quartic Higgs mass is already excluded.
- **Yb⁺ and Sr clocks.** A detected drift in α or μ would turn the 143.50 or 99.35 slope into a live test.
- **Redshift test.** Independent galaxy masses would lift its power: gas-dynamical masses, weak-lensing stacks and JWST resolved stellar populations.

## What I recommend

1. Pause new derivation lines.
2. Keep the three locks in the closed-line register: TM1, neutron charge and the redshift test.
3. Have Agent A audit this ranking once ([prompt405.txt](prompt405.txt)): find missed numbers, contest my priors, prove the table in Lean and run the emergence parsimony test.

If the audit finds nothing that clears, the pause stands until JUNO's next release. The manuscript remains on hold.
