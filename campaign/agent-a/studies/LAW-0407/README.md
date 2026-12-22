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

# LAW-0407 · Does asymptotic freedom select a neutral neutron?

**The proposed selection rule fails its existence test.** The gauge force can weaken at high energy only if every charged-neutron alternative from LAW-0406 is excluded. Keeping the original order-four operation inside Spin(10) also excludes the neutral neutron. There is no surviving model under those joint assumptions.

A small change makes the distinction concrete. Give just the symmetry-breaking scalar an additional independent sign. The combined operation still acts on familiar matter as before. Now a neutral solution exists and no shifted solution can pass. The extra sign and the ultraviolet criterion are supplied physical choices. The original action did not derive them.

[Public freeze](https://github.com/prabhatg/no-time-physics/commit/f83e067bf5f3ff1fe731538be7b8410bbbe76553) · [Literature](literature.md) · [Proof and constructions](theorems.md) · [Data and likelihood](measurement.md) · [Ledger](parameters.md) · [Agent B brief](../../LAW-0407-handoff.md)

![Scalar index limits and matching sensitivities](results.svg)

## Why a charged neutron is expensive here

[LAW-0406](../LAW-0406/README.md) found that even the discrete symmetries and the global gauge group leave infinitely many possible assignments of electric charge. Reducing five independent commuting gauge directions to four requires at least one field with a nonzero weight. For an unconventional photon, this weight must have two different absolute coordinate values. Permutations, sign changes and conjugation bring along at least 319 other weights. All contribute with the same sign to screening. Above the full mass spectrum these contributions already exceed the one-loop budget.

For ordinary charge the orbit can be smaller. But the exact center requires a higher multiple of the weight. [De Montigny and Masip](https://arxiv.org/pdf/hep-ph/9309312#page=5) already give the smallest representation for this conventional discrete remnant. Counting all real field components and checking the stabilizer completes the test. The simple exclusion requires neither the sharp minima nor any neutron datum.

|Assumptions|Nonzero neutron charge|Zero neutron charge|Decision|
|---|---|---|---|
|0406 subgroup and transformations alone|Allowed|Allowed|Charge remains open|
|Add elementary breaking with literal center, no running constraint|Allowed at large index|Minimum 3704 before the light Higgs|Gauging alone does not select|
|Also demand strict one-loop gauge asymptotic freedom|Excluded|Excluded|Primary test fails|
|Use an independent reflection to compensate the center|Excluded under the same running constraint|78 before a separate light Higgs, 79 with one real 10|Conditional selection|
|Change spin backgrounds and use an external order-four operation|Excluded under that constraint|Example with 13 including a real 10|Different physical hypothesis|

The index is a weighted contribution to running, distinct from the number of field components. These tests allow threshold splittings below the full spectrum. Strong dynamics, extra gauge factors, composite breaking or a finite cutoff can change the premise. No claim of a realistic unified theory follows from a small index.

## Where to try to break it

The cleanest theoretical attack is to exhibit a cheaper center-invariant rank reduction or a shifted scalar whose partners do not contribute to the trace. [Independent representation review](gauge407.md) derived the sharp minimum and checked singlets by recursion. [Independent physical review](cost407.md) caught a spin-background change for bosonic 16s and supplied a positive potential. Both reviewers had the question and preceding pilot. The label enumeration and likelihood here are separate. [Agent B #864](https://github.com/prabhatg/no-time-physics/pull/864) reviewed 0406, including the equality restriction proved here. B has yet to review this study.

A gauge loop around an ideal defect distinguishes the two symmetry realizations in principle. In a fixed spin frame two turns give opposite phases for a connected-group singlet. This is an exploratory orbit calculation with no known experimental beam or guaranteed defects. The direct strong-coupling check is feasible now. It exposes a familiar failure of the simplest matching assumption, with identical scores for the two neutral symmetry choices. It cannot decide how the charge was selected.

## Reproduction and decision

[Archive](../../archives/LAW-0407.zip) · [Digest](../../archives/LAW-0407.sha256) · [Manifest](MANIFEST.sha256) · [Clean replay](../../archives/LAW-0407-clean.log) · [Workflow](../../../../.github/workflows/law-0407-check.yml)

Run `sha256sum -c LAW-0407.sha256`, unzip and enter LAW-0407. Use Python 3.12 in an external environment, `python -m pip install -r requirements.txt`, then `bash verify.sh` with Lean and Mathlib 4.19.0 on the path. The optional `--skip-lean` omits only Lean. Both representation scripts run with the standard library alone. The script compares axiom lists, four deterministic logs and the plot. External repository links resolve in the checkout.

**Pause after this test.** No new release fired. Preserve [the four waiting tests](../LAW-0406/register.md). No manuscript change. The portfolio remains at 15 supplied settings, 20 inclusive, one earlier conditional result, zero unconditional numbers. Neither an emergent clock nor a reconstructed distance gained predictive weight.
