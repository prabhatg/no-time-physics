# LAW-0042 · Did the fourth exchange fail, or was the record damaged later?

**One test detects a problem. A second can locate it, but the first measurement changes its answer.** In this simulation, treating two successive readings as independent assigns half of all missed exchanges to later damage. Keeping the measurement order in the model recovers the correct fractions in all four test populations. No single run identifies all three mechanisms with certainty.

![Conditional singlet probabilities for the three storage histories](diagnosis.svg)

## What the clocks and stage missed

Two counters advance on separate particle additions. At A the reading is 1 or 2. At B it is 2. Their units are supplied. A loading stage extends four sliders, each able to exchange a stored spin with a spare one. At full extension the fourth exchange either works, slips, or works before a downstream memory takes its record. All three routes conserve total spin on the enlarged apparatus. Only the local dependency order enters. The numerical implementation enumerates masks and spin basis states without using that enumeration as a clock.

A stage separately calibrated at 10 and 13 marks identifies all four extensions even with a common offset of one mark in either direction. At full extension the range is 51–53 marks. The largest reading with three extensions is 50. No displacement distinguishes the three routes. Even the complete density matrix of B is identical in these cases. After three replacements a lone original spin remains maximally mixed and independent of the three new ones. At full extension the A+B detector therefore fires on 5/256 and 5/2304 of issued launches at the two A settings, respectively, in **every** arm. [All hits, gaps and misses](control.csv) · [Stage checks](marks.csv).

## Which correlations survive?

The initial four B spins are in their largest total-spin sector. An original pair never tests as a singlet. A fresh independent unpolarized spin paired with an original gives a singlet one quarter of the time. Probe W compares exported spins S1 and S4. Probe V asks whether S1 still pairs with the fourth carrier spin B4. On a slip, B4 remains an original. In the damage arm the fourth original is now in the downstream memory E.

| History | W | V on a fresh specimen | V after W | W and then V both positive | B recovery after keeping both |
|---|---:|---:|---:|---:|---:|
| Intact | 0 | 1/4 | 1/4 | 0 | 13/16 |
| Missed exchange | 1/4 | 0 | 1/8 | 1/16 | 13/16 |
| Later damage | 1/4 | 1/4 | 1/4 | 1/16 | 23/32 |

These are probabilities given full extension and B admission. No A admission or detector hit is required. On the even-mask preparation the full-load mass is 1/8 and B admission is 5/16. Thus a flagged W singlet occurs on 5/512 of **all issued launches** in either faulty arm. The other 507/512 include unselected launches. A silent witness is insufficient evidence of intact storage.

Pooling the two recorded W outcomes leaves an equal mixture of the original state and its conjugate under the exchange of S1 and S4. On the exchanged half V effectively tests S4 and B4, with singlet probability 1/4 in each arm. Hence the observed second probability is half its fresh value plus 1/8. This also explains why repeating a calibration on fresh specimens misses the problem.

Let w be the W frequency and v the subsequent V frequency, pooling both W outcomes. For these three histories only, the intact, slipped and damaged fractions are

$$i=1-4w,\qquad s=2-8v,\qquad d=4w+8v-2.$$

For fresh V replace the slip expression with $1-4v$ and use $d=1-i-s$. The held mixture (1,2,5)/8 gave W = 7/32 and V after W = 7/32. A fresh interpretation would infer (1,1,6)/8. The ordered rule gives (1,2,5)/8. [Population results](inference.csv). A different sink taking the same spin could reproduce both marginals. Identifying the sink needs another intervention.

## What is left after the readout?

Recovery means returning the four B spins to their original symmetric sector after reversing the actual storage exchanges. The reversal has access to E and the route record. The diagnostic reader sees neither. A sector test alone cannot establish complete restoration of the quantum state.

* Retaining W alone gives recovery 1, 13/16 and 13/16 in the table's order. With two retained readings the prediction of undisturbed recovery fails in every arm.
* A disjoint alternative D pairs S2 with B4. Reading W then D preserves the fresh marginals. In the damage arm its complete bit distribution matches W then V, yet recovery falls from 23/32 to 2/3, a difference of 5/96. Compatible probes can still damage other correlations.
* Coherently undoing the two writes before reversing storage restores the input amplitudes and the blank pointers within the specified tolerance. No diagnostic bits remain.

Two probes reserve 26 tokens on a full-load launch with A=1. Expected waste is 251/16 tokens and the balance is 165/16. Both policies charge every attempted pulse on admission, including blocked drives. This extends G650's charge for actual exchanges. Writing out both bits consumes two blank cells per admitted B, or 5/8 per issued full-load launch. Unwriting consumes none. The model assigns costs, retains the path controls and omits reservoir preparation, erasure and translational recoil. It supplies no thermodynamic lower bound. [Resources by policy](resources.csv).

## Reproduce and challenge

The [protocol](protocol.md), [witness forecast](forecast.csv) and [port forecast](ports.csv) were [frozen before evaluation](HISTORY.md). All 96 port cases, 288 offset checks, 18 diagnostic settings and 36 resource rows passed their checks. Matrix probabilities were mapped to small rationals within an absolute tolerance of 1e−11. An [independent permutation calculation](permutation_audit.py) checked [all 51 branches](branches.csv), including zero weights and joint recovery. [Lean](Witness.lean) verifies projection and inversion identities. [Z3](support.smt2) checks ambiguities and uniqueness under the response assumptions. Both rely on supplied physics. No laboratory uncertainty or sampling error was simulated.

Extract the [archive](../../archives/LAW-0042.zip) and run `sh replay.sh` with the [listed tools](environment.txt). [Replay log](replay.log) · [Diagnostics](diagnostics.csv) · [Discussion](https://github.com/prabhatg/no-time-physics/issues/125). The next challenge is to retain a reliable individual diagnosis on a subset of trials while preserving more of the stored state.
