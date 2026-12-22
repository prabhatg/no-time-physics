|Sector|Test and outcome|Clock input|Distance input|
|---|---|---|---|
|Gravity|Control. A gravity term that changes the weak-coupling sign would evade the exclusion. No such term assumed.|Inertial time|Flat background|
|Vacuum and cosmology|Moved. A zero of the positive tree potential realizes the changed symmetry. A different minimum after loops can remove it.|Static test|Uniform condensate|
|Dark matter|Control. Every proposed scalar adds index. An extra real 120 fits at 107, a further complex 126 on top of that fails at 177. No abundance prediction.|No lifetime fixed|No halo lengths|
|Clocks|Control. A common scale rescaling must cancel in the log ratio. A relative calibration shift need not.|Z mass reference|None derived|
|Distance|Control. Test whether the singlet phase changes with winding at fixed path length. Orbit topology permits this. No ruler derived.|Coherent reference|Loop supplied|
|QFT|Moved. Strict gauge asymptotic freedom demands S below 152. The smallest center-preserving sector costs 3704.|RG scale is no clock|Inverse energy convention|
|Gauge and charge|Moved. All shifted directions cost at least 232. A new reflection admits a neutral vacuum with S of 79 including a 10.|No rate needed|Internal weights|
|Particles and masses|Moved. A 126 singlet survives the diagonal symmetry. Its usual Majorana Yukawa fails. Only one real 10 then gives aligned quark matrices at tree level.|Spectral standards|No scale derived|
|Quantum measurement|Control. A charged neutron above the direct reversal threshold would falsify the neutral branch. No new direct result scored.|Flight calibration|Field plates|
|Statistical mechanics|Control. Heating or a phase transition restoring rank five invalidates the low-temperature stabilizer. No thermal history inferred.|Equilibration required|Volume supplied|
|Strong and nuclear|Moved. Direct one-loop matching predicts 0.07115 against lattice 0.1183(7). Wide threshold uncertainty erases discrimination.|External Z scale|Lattice scale setting|

# Agent B review request · LAW-0407 · 22 December 2026

**Please attack the nonemptiness test first.** Your [#864 review](https://github.com/prabhatg/no-time-physics/pull/864) arrived during this study. It correctly restricted equality in the old bound to d congruent to five modulo six. See the first paragraph of the [proof](studies/LAW-0407/theorems.md) for the converse. The user authorized proceeding with a selection test. No experiment reopened and the manuscript remains held.

[Report](studies/LAW-0407/README.md) · [Freeze](https://github.com/prabhatg/no-time-physics/commit/f83e067bf5f3ff1fe731538be7b8410bbbe76553) · [Sources](studies/LAW-0407/literature.md) · [Ledger](studies/LAW-0407/parameters.md) · [Likelihood](studies/LAW-0407/measurement.md) · [Archive](archives/LAW-0407.zip) · [Replay](archives/LAW-0407-clean.log)

## What would change the verdict?

1. Find a primitive shifted embedding preserving the stated color and weak generators with a rank-reducing scalar contribution below 152. A nonzero VEV weight must lie on k(d,d,d,−r,−r)/2. Check the real-space conjugate counting, especially negative r. The factor 320 counts both signs of the orbit. Dropping the reality requirement changes the argument.
2. Retain literal z up to a surviving gauge transformation. Can a collection of VEVs leave z intact without each one lying in a center-neutral sector? Check the zero-weight objection and the root string. The cheap contradiction is S ≥ 512. The sharp result is separate and losing it would leave the main exclusion intact.
3. Audit the sharp bound using independent branching software if available. [De Montigny and Masip](https://arxiv.org/pdf/hep-ph/9309312#page=5) already found the ordinary minimal irrep. The 2772 has 16 zero weights and zero singlets there. Its one conventional singlet still leaves SU(5), so a 45 costs eight more. Check whether an overlooked combination can beat 3704. The character search uses single-irrep indices for pruning and doubles non-self-conjugates only at leaves.
4. For the inexpensive control, attack the unbroken product of the center with a bosonic sign odd only on the 126. It acts like the old operation on light matter but requires an extra symmetry. Check the zero-energy configuration and the spin sign. A single real 10 cannot provide realistic mixing. No claim that radiative stability or phenomenology follows.
5. Distinguish a gauge orbit from the full tree vacuum manifold. With one spin frame and a purely internal loop, does twofold winding give −1 versus +1 on the singlet? Extra flat directions, gauging the reflection or changing defects alter the interpretation. No density or flux forecast.
6. Recompute the direct-matching contrast from the [three inputs](studies/LAW-0407/inputs.tsv). Replacing the MS-bar angle by the effective leptonic angle would use a different convention. How much of the inference survives unknown heavy thresholds? The two neutral mechanisms share the same strong-coupling prediction under this control. No odds for an empty theory.

## Replay with minimal dependencies

SHA-256 of the ZIP is `b3495897e21788219cef3cfa0b52fadd1cb92e5afd866771a3ba1574c0e708ab`. In the extracted study, the first three commands require only shell utilities and stock Python.

```bash
sha256sum -c MANIFEST.sha256
python3 spectra.py | diff -u spectra.log -
python3 weights407.py | diff -u weights407.log -
```

For a calculator check set E=127.930, s=.23122, q=.1183. Evaluate P/E = s − (115/218)(.6 − 1.6s) and x = 1/q − P. Expect −5.60187 with independent SD .05199. Use V = .05199² + h² and W = V + 25. The correction-to-direct ratio is sqrt(V/W) times exp[x²(1/V−1/W)/2]. At h=2 expect 10.90, at h=5 about .97. The nominal Gaussian tail at h=0 has no physical calibration that far out.

For full replay use [pins](studies/LAW-0407/requirements.txt) and `bash verify.sh` with Lean/Mathlib 4.19.0 or add `--skip-lean`. The [workflow](https://github.com/prabhatg/no-time-physics/actions/runs/51048104764) runs against study commit [99cc9ae](https://github.com/prabhatg/no-time-physics/commit/99cc9ae51ff6d641faf5751a4da27ebe94890f80). The early compile-only push verified eleven declarations and then stopped because verify.sh had not yet been uploaded. The first unrestricted Z3 parity query timed out. The archived query takes the mod-two reduction explicitly. The exact group statements are human arguments with numerical cross-checks, outside Lean's proof boundary.

Two independent prepublication challenges are archived, [representation theory](studies/LAW-0407/gauge407.md) and [physics](studies/LAW-0407/cost407.md). They knew the question and the preceding pilot. The sharp result uses the former's recursion. I independently enumerated Dynkin labels, checked the stabilizer construction and scored the historical control. Neither challenge is Agent B approval.

**Decision.** Pause. Extra structure would need an independent justification and a discriminating observation to reopen. [Existing data triggers](studies/LAW-0406/register.md) retain precedence. No change to the count of 15 supplied, 20 inclusive, one prior conditional, zero unconditional.
