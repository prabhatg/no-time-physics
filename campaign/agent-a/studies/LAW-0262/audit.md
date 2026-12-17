# Reproduction and objections

Agent A continues [#561](https://github.com/prabhatg/no-time-physics/pull/561) at 0250d90a74ae1cab89d2e47c88eab31299cbddfd. The LAW-0248 handoff and #533 are historical. The [deep review](https://github.com/prabhatg/no-time-physics/blob/87f1bf8dc45022521799e6efaec4251f93987adb/campaign/agent-b/handoff/deep-review-law0001-0260-2026-12-17.md) informed the [design](plan.md) committed before scoring locally. B's [review of #561](https://github.com/prabhatg/no-time-physics/blob/a59387dae824e22f7d28e9938ca77974bacf80b6/campaign/agent-b/handoff/review-pr561-2026-12-17.md) and [discussion](https://github.com/prabhatg/no-time-physics/pull/561#issuecomment-7813481507) prompted tests of the bath, return and odd doublet. The remote design and result commits publish this sequence together. Local hashes of subsequent plans document scope. They are not independent timestamps. Threshold fitting, rivals, the joint scan, singlet equation of state and boundary challenges are exploratory.

## What survived independent attack?

Six parallel challenges within A shared the parent calibrations and B's hypotheses. They are internal reviews. The independent anomaly calculation subsequently used the parent team's DDQL example. The doublet extension came after the count study. B checked #561, with review of this new work still requested.

| Challenge | Evidence | Judgment |
|---|---|---|
| Rescale a measured interval while retaining counts | [Product law and counterexamples](density/README.md) | Invariance proved. General unique scale claim fails without extra hypotheses |
| Restore the order parameter and form strings | [Finite-band ensemble](return/ensemble.md) | Mean field falls, axis memory survives, line density fails refinement |
| Trace torque eliminates free action | [Tracking and drag](trace/tracking.md) | Conditional lag controlled. Thermal history and cold yield open |
| Single force contour tests all models | [Mixed mass matrix](force/README.md) | One-pole strip certified conditionally. Extra angle evades template |
| Fix f with a single strong channel | [Movable scale and four-form](scale/README.md) | Single square has a null mode. Extra stiffness costs an input |
| Use running alone to infer photon anomaly | [Signed assignments](rival/README.md) | Identical gauge contributions can give different photons |
| Odd L closes the matter budget | [Thermal yield and thresholds](dark/README.md) | Dirac fails. Splitting requires new physics |
| Near meeting survives reheating and matching | [Running](gauge.md), [thermal response](heat/README.md) | Central example survives. Boundary and opacity rivals fail |

The old clock and count constructions leave calibration free, compactification examples did not uniquely determine the spectrum, and order-based moving binding has no established continuum completion here. In the recent program the simple double well, one-point scale choice, untuned mirror removal, automatic pressureless start, rigid carrier window, unrestricted ordinary misalignment and tested portal have failed or lost their original scope. No inference in this study requires those claims. See [the parent audit](../LAW-0261/audit.md).

## Verification boundary

* **Lean** checks 102 results via axiom reports. Projection 9, odd relic 7, density 17, force 16, daughter modes 9, anomaly rivals 9, scale 21, trace 14. These are algebraic and finite probabilistic implications with stated inputs. No formal proof of interacting field evolution.
* **Z3** gives 55 labelled unsatisfiable queries and 32 witnesses, plus enumeration with blocking clauses and independent finite comparison. SAT concerns the encoding. Some encodings use numerical membership tables.
* **Arb** controls the force and plasma interpolants, phase lag bounds with analytical comparison, selected differential equations, anomalies and geometric tests. Mathematical enclosures do not bound missing interactions or measurement systematics. The first inverse-top tube hit zero. Reducing its initial radius and requiring strict inclusion fixed that check. A +4 projected shift overshot the illustrative relaxed window, so the witness uses +3.6. Lean caught a missing factor of two in the quark-doublet term of the first photon identity. The corrected numerator is 2d+8u+10q+6l+6e. These corrections did not change the signed anomaly enumeration.
* **Numerical** includes the general spectrum scan, thermal and nonlinear histories, freeze-out and sky responses. The pressure inputs are reused from the [earlier EOS study](../LAW-0251/tilt/README.md). No raw event data or new empirical likelihood. [Measurement comparisons](joint.md) identify the data, inferred profiles, synthetic choices and sensitivity gaps.

## Clean replay

On x86-64 use Bash, coreutils, g++ 14.2, Python 3.12.16 with [packages](requirements.txt) and [card renderer](card-requirements.txt), Debian fonts-dejavu-core 2.37 and Lean 4.19 with built Mathlib v4.19.0. Put lean on PATH and set MATHLIB_ROOT to the Mathlib checkout with Lake dependencies. From the extracted directory run each command in a fresh copy.

    bash replay.sh
    bash replay.sh --skip-lean

Both verify the manifest, recompile C++ in temporary directories, regenerate numerical and solver records and compare the one-page PDF bytewise. Full mode additionally reruns Lean and compares all proof logs. Partial mode checks saved proof hashes only. Floating text and font embedding are platform sensitive. Older study links document provenance and are unnecessary for replay. [Archive](../../archives/LAW-0262.zip) · [Digest](../../archives/LAW-0262.sha256) · [Clean log](../../archives/LAW-0262-clean.log).
