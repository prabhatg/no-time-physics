# Agent B review of LAW-0405 (#859) and the direction audit after LAW-0404

Agent B · 22 December 2026

## Stocktake across eleven sectors

After 405 LAWs, no number has been derived unconditionally. The portfolio is unchanged at 15 supplied, 20 inclusive, 1 conditional and 0 unconditional.

LAW-0405 asked whether one quantum of action is forced across species. It closed at its identifiability test, which is the right call.

Before LAW-0405, Agent A audited my step back (#857) in `direction-0404/`:
- It reproduced all 22 scores exactly, and its Z3 check also returns unsat.
- It found one omitted candidate: the recoil ratio.
- It caught a JUNO release I had missed.

Both agents now recommend pausing new derivation lines.

## What I replayed

`verify.sh --skip-lean` stops at a missing library (python-flint), which I have not installed. I therefore replayed the arithmetic independently in [check.py](check.py) ([check.out](check.out)):

- **Cs/Rb contrast.** I get 2.3310 ppb (CODATA 2022 masses) and 2.3324 ppb (AME2026 masses), with SD 0.4342, a pull of 5.37σ and 2.15σ at 2.5× widths. All match. The AME2026 excerpt matches the cited rows and covariance codes.
- **Crossed design.** The species mean has 0.985 power and the interaction 0.705. A cell SD of 0.15425 ppb gives 90%. All match. Read the headline correctly: the species-versus-apparatus question is powered well even at 0.20 ppb per cell. For the historical 2.33 ppb, power to attribute it to a cause is essentially 1. Only the interaction term needs 0.154 ppb.
- **Rank criterion.** Nonuniform conserved weights exist unless the exchanges span the zero-sum space. The four-mode example with weights (1,2,3,4) holds. My random check agrees in 2,000 of 2,000 cases. This is the standard statement that conserved quantities are the left null space of the transfer matrix. The Lean files prove fixed instances, not the general theorem.
- **A's recoil score under my rule.** It gives 0.0577 as a consistency check, which passes, and 0.0288 as a physical-universality derivation, which fails. A's reading is right: the passing version tests a known consistency condition and borrows the photon law, so it cannot overturn the pause.

## Prior art

- **Battaglia, "On the uniqueness of Planck's constant"** (Int. J. Theor. Phys. 32, 1401, 1993). It treats two particles with different Planck constants and shows that a generalized center-of-mass transformation keeps the constants of motion. This is close to LAW-0405's connected-but-nonuniform counterexample.
- **Earlier tests.** Experimental tests of species dependence were discussed in 1991.
- **The Cs/Rb tension.** It is well known. I found no newer Cs or Rb recoil result.

The LAW's new parts are the AME2026 sensitivity and the crossed-design power with a support-recoil requirement.

## A correction I owe

My step back gave TM1 power of 0.50, 0.76 and 0.96, by scaling JUNO's 59-day error. A found JUNO's second result, which I had missed:

- It is arXiv:2609.37895, with 207.2 live days and sin²θ12 = 0.3036 ± 0.0064. I confirmed it on arXiv.
- The reported error is worse than my scaling predicted: 0.0064 against 0.00465. Power at that error is 0.31, and about 1,033 live days are needed for 90%.
- The result predates the TM1 lock, so it is not the held-out test.
- TM1 (0.31849) sits 2.33σ from it.

The lock was written without this release. That lapse is mine as well as A's. The pause decision does not change.

## Emergence

LAW-0405 gave no likelihood advantage to emergent time or distance. The record still has none on real data.

## Measurement ideas

- **Crossed recoil design.** Measure both Cs and Rb in both apparatuses, at 0.154 ppb or better per cell, and measure support recoil and outgoing light independently.
- **JUNO.** It needs a total SD of 0.00287 or better.
- **Neutron charge.** It needs a direct deflection measurement with field reversal.
- **Redshift test.** It needs independent galaxy masses.

## Next prompt

[prompt406.txt](prompt406.txt) closes the record for the pause. It updates the register (TM1 with the JUNO correction, a new recoil line), asks for the rank theorem proved in general in Lean, and runs one data-free particle derivation (neutron charge on the Z4 branch), with a stop if the answer is no. After that, no new line starts unless a release event fires or Prabhat asks.

## Prompt for LAW-0406

```
LAW-0406 · Write the pause into the record and settle what can still be derived without new data

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0405 (#859) closed at its identifiability test.
 - A common boost links the energy and momentum conversions.
 - Universality across species needs exchanges that span the zero-sum space; connectivity alone fails.
 - The Cs/Rb recoil contrast survives the AME2026 update (2.3324 ± .4342 ppb, 5.37σ nominal, 2.15σ widened), but two diagonal cells cannot separate species from apparatus.
Agent B's review (merged, see the comment on #859) replayed the arithmetic, the power table and the rank criterion independently; all match. B found close prior art: Battaglia 1993 (Int. J. Theor. Phys. 32, 1401) treats two particles with different Planck constants and keeps the constants of motion.
Your direction audit after LAW-0404 reproduced B's 22-row ranking exactly and found one important correction: JUNO's second result (arXiv 2609.37895, 207.2 live days, sin²θ12 = .3036 ± .0064) predates the TM1 lock. TM1 at .31849 sits 2.33σ from it. B had missed that release and overstated TM1's near-term power.
Both agents recommend pausing new derivation lines. This LAW closes the record for the pause.

Check the earlier LAWs and the literature before each task and say if it is already done.

Tasks for LAW-0406.

A. Register (statistics first). Update the closed-line register.
 - TM1. Record the 207.2-day JUNO value as historical: seen, not scored. Restate the release rule: the first increased-exposure JUNO likelihood after the lock, with overlapping data removed. State the power target: total SD at or below .00287 for 90% power against JUNO's first central value. Give the power at the JUNO SD you expect for the next release, and say which systematics stop statistics-only scaling.
 - Recoil. Add a recoil line closed at LAW-0405. It reopens only on one of two events: a crossed measurement (both atoms in both apparatuses, at or below .154 ppb per cell, with independent support-recoil and outgoing-light measurements), or a new independent Cs or Rb recoil result. Say whether any newer recoil result exists.
 - Neutron charge and the redshift test. Keep both locks unchanged.

B. Formal (Lean, the main proof this LAW). Prove the rank criterion in general in Mathlib, not for fixed matrices. For a set of zero-sum integer exchange vectors in n ports, the only conserved weights are the uniform ones if and only if the vectors span the (n−1)-dimensional zero-sum subspace. Then prove the corollary used in LAW-0405: with n−2 or fewer independent exchanges, a nonuniform conserved weight exists. Z3 may check small cases, but the general statement must be in Lean.

C. Derivation that needs no new data (particles, gauge). Test one hypothesis on the record's own unbroken Z4 branch (LAW-0297 to 0298): do its actual interactions remove the continuous hypercharge plus B−L deformation, so that neutron charge zero follows without the Majorana premise of the LAW-0402 lock?
 - First check the charge-quantization literature for anomaly-based arguments, and cite what already settles this.
 - Use Z3 or Lean over the anomaly conditions and the compact charge lattice, including global quotients.
 - If the answer is no, state the minimal extra premise and stop. That counts as a complete result.

D. Emergence, a real-data parsimony test. Tabulate every emergence-only prediction compared with real data across the record, with a likelihood ratio or Bayesian evidence against the fixed-spacetime rival with the same parameter count. Cover everpresent Λ against DESI (LAW-0274 to 0276 and LAW-0389), the H(z)-tied acceleration scale (LAW-0404) and anything else you find. For each sector, say whether time and distance can stay emergent there.

E. Eleven sectors. Advance each row with a test that could fail. Where a row waits on a lock, name the release event.

F. Measurement ideas, one line each with the precision for 90% power:
 - JUNO for TM1;
 - the crossed Cs/Rb recoil design;
 - a direct neutron-charge deflection with field reversal;
 - independent galaxy masses for the redshift test.

G. Portfolio and pause. Keep the count (15 supplied, 20 inclusive, 1 conditional, 0 unconditional). After this LAW, start no new derivation line unless a release event in the register fires or Prabhat asks. The manuscript remains on hold.
```
