|Sector|What changed and how to test it|Time|Distance|
|---|---|---|---|
|Gravity|No stress law. Compare equal energy records with opposite flags for a clock shift. No magnitude predicted.|External clocks|Supplied metric|
|Cosmology|No growth law. Check whether repeated junction statistics survive a change in preparation history.|Reset order supplied|No cosmic scale|
|Dark matter|The failed charge protection stays closed. Retain the independent leakage test.|Bath exposure supplied|Profile supplied|
|Clocks|Test the first-event bound with fresh choices and committed flags. No duration derived.|Order challenged by records|Lab separation given|
|Distance|Double the separation at fixed settings. A changing score challenges a scale-free implementation.|Gates supplied|Baseline supplied|
|QFT|The diagonal process normalizes once. Test two copies with crossed local responses.|Slot labels given|Three ports specified|
|Gauge and charge|Try a charge register for the flags. Verify total charge including all control ports.|Readout order given|Ports given|
|Particles and masses|A flag has no assigned mass. Test energy degeneracy of the proposed two encodings.|Frequency reference supplied|Trap or mode supplied|
|Measurement|Three complete records separate laws. Check every one- and two-site histogram for leakage.|Local commitments given|Detector isolation supplied|
|Statistical mechanics|Two uses force a minimum change in probabilities under control. Toggle local references.|Counts and resets|No length inferred|
|Strong and nuclear|No nuclear force derived. Repeat with nuclear spin records and test any claimed carrier independence.|External pulse sequence|Sample supplied|

# LAW-0471 · Can a third record expose a missing first event?

**A single use can. The proposed microscopic law fails on reuse.** The core is the known Araújo–Feix / Baumeler–Wolf (AF/BW or Lugano) process. We add a local reference at each port to hide its causal signal from every pair of recorded sites, then ask whether two such junctions can exist together. We obtain an exact tradeoff between a causal violation and a measurable disturbance in another experiment. This is a mathematical result. There is no observed violation.

[Prediction frozen before computation](https://github.com/prabhatg/no-time-physics/commit/53239dea8ed5440946fed9a0190d50ac2588a933) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/998) · [Correction](https://github.com/prabhatg/no-time-physics/pull/999) · [Derivation](model.md) · [Two-use proof](extension.md) · [Experiment](lab.md) · [Earlier work](prior.md)

## One exchange

Three sites choose independent bits $x,y,z$ after receiving independent fair reference bits $r_A,r_B,r_C$ from the junction. Write $X=x\oplus r_B\oplus r_C$ and define $Y,Z$ cyclically. On an oriented triangle a mixed configuration has one rising boundary. The opposite site gets the excitation. Uniform configurations give none.

$$
(a,b,c)=((1-Y)Z,(1-Z)X,(1-X)Y).
$$

The actual records are $(r_A,x,a)$ and its cyclic partners. Compare with an ordinary shared source drawing one of 000, 100, 010 or 001 uniformly, independently of settings and references. Each single-site law and each pair of complete site records agrees exactly. Pooling all three sites reveals the difference. The rule wins the whole equation with probability **1**, the shared source with **1/4**. With one localized operation per site, independent fresh settings and no influence to the past, any classical or quantum causal strategy wins at most **3/4**. The latter includes adaptive choice of who goes second. Separate preparation from readout and a conventional controller can win every time. Localization is essential.

## What breaks when there are two uses?

Mix ideal and shared laws with weights $v$ and $1-v$. The original rule has $v=1$. The mixture is a stress test. Its score is $(1+3v)/4$. The following are exact limits for this family.

|Question|Largest visibility|
|---|---:|
|Can a mixture of predetermined total orders simulate the whole distribution?|3/7|
|Can a causal model that lets earlier events select the later order simulate it?|5/9|
|Can two uses retain their marginals given every logical setting and reference?|1/2|
|Can two uses retain their marginals if each other input can follow its own local reference?|5/9|
|Can two uses retain them if the other raw inputs are fixed independently of the references?|5/8|
|Can two independent copies of equal strength normalize under all joint local operations?|0|

All two-use rows require normalization under **every** local operation on both slots. They differ in which single-use calibrations must stay unchanged. Correlated extensions are allowed except in the last row. Even the weakest calibration cannot support the frozen score. A more sensitive, exploratory inequality detects the thin interval above 5/9. In that interval a change in the other experiment must be detectable.

![Maximum visibility versus change of a flag probability under local reference control](visibility.svg)

For the specified binary ports, let $\delta$ bound the change of any one of the four flag-pattern probabilities at a fixed first logical setting when the second inputs are switched from fixed to local reference controls, testing both slot directions. The exact frontier is

$$
v_{\max}(\delta)=\min\left(\frac58,\frac59+\frac{20}{27}\delta\right).
$$

At $v=5/8$ at least one probability must move by **9.375 percentage points**. The equality of the stable limit and the adaptive causal limit is specific to this noise line. [Exact integer certificates](extension.md) give both the upper bounds and mechanisms attaining them. No claim of priority.

## Decision

The strong proposal dies at the composition test. One abstract junction supplies a counterexample to localized causal order. It cannot serve as an independently repeatable elementary law with unrestricted joint control. No later gate earns empirical credit. The lab work is a prospective falsification design and a control experiment. The conditional limit is compatible with a fixed background once time-extended operations are admitted. No sector in the table has measured evidence against a fundamental metric.

**Time.** The records constrain the existence of a first local choice and output under the stated assumptions. They supply neither a consistent growing order nor a clock rate. Serializing trials by hand restores an external order.

**Distance.** There is no propagation delay, dimension, area, inverse-square law or ruler in these probabilities. Rescaling every lab separation leaves the model unchanged. The oriented triangle is supplied as incidence. No metric follows.

**Accounting.** Zero continuous physical parameters fitted and zero unconditional physical constants derived. Two independent preparation probabilities are supplied under the identical-site convention, both 1/2, one for references and one for choices. Three ports, binary alphabets, orientation, boundary rule, mask, reset and allowable controls are structural inputs. Uniform four-pattern noise adds a chosen reference distribution and one scanned mixture weight. The six limits above and the tradeoff are conditional deductions. Power targets, timing margins and the LAW-0470 count distribution are external design inputs. The manuscript stays on hold.

## Reproduce

[Lean source](Work.lean) · [21 axiom reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51608386999) · [Z3 checks](solver.log) · [Exact counts](junction.log) · [Causal mixtures](causal.log) · [Two uses](private.log) · [Drift](drift.log) · [Power](lab.log)

From an extracted archive, install the [pinned requirements](requirements.txt) with Python 3.12 and run `bash verify.sh --skip-lean`. Run without that option with Lean and Mathlib 4.19.0 on the search path. The separate historical scan requires the parent checkout. Lean proves the stated scalar implications and first-lab bound given the operational independence conditions. Z3 checks Boolean feedback, strategy and parameter constraints (12 unsat, 9 sat). The large polytopes use integer or rational checks in Python. Neither formal tool verifies the physical assumptions or the translation from a laboratory to those polytopes.
