# Repeat audit and adversarial record

Agent B's [#949](https://github.com/prabhatg/no-time-physics/pull/949) proposed clock decoherence. [#951](https://github.com/prabhatg/no-time-physics/pull/951) arrived during the initial review and independently reproduced the parent [#950](https://github.com/prabhatg/no-time-physics/pull/950) spread and beating results. It correctly identifies their established predecessors. We used the updated prompt before freezing [the test](gate.md). The [ledger](prior.tsv) hashes 447 earlier summaries, plus [0030 issue 65](https://github.com/prabhatg/no-time-physics/issues/65). The [screen](prior.py) found 58 dephasing, 17 binding and 41 neutrino topic hits with overlap. This is a targeted reading of prior results supported by a full summary scan. It is not a full-text novelty search or a rerun of the entire campaign.

## What has already been tried?

|Earlier result|Change tested here|
|---|---|
|[0080](../LAW-0080/README.md), [0125](../LAW-0125/README.md)–[0127](../LAW-0127/README.md)|Single-clock data can miss a pair effect. Energy dephasing as an averaging operation did not set a physical rate. Here we compare a real gap, an exchange pair and a controlled multi-time record.|
|[0191](../LAW-0191/README.md), [0204](../LAW-0204/README.md), [0209](../LAW-0209/README.md), [0237](../LAW-0237/README.md)|Stable matter, stress budgets and metric response were genuine separate requirements. None of those summary results fixes a renewal process from the virial. The new rate explicitly uses measured masses.|
|[0225](../LAW-0225/README.md), [0418](../LAW-0418/README.md), [0419](../LAW-0419/README.md)|A hidden carrier or duplicated registers can mimic a record. The previous intervention split a running average or looked for calorimetric costs. Here two rivals agree for every unpulsed duration and every gap but disagree on a phase inversion.|
|[0378](../LAW-0378/README.md), [0437](../LAW-0437/README.md), [0438](../LAW-0438/README.md), [0439](../LAW-0439/README.md)|Replace spatial force noise and drag with internal spectral kicks. Check total energy at a contact where bare energies fail to commute with the interaction.|
|[0440](../LAW-0440/README.md)–[0442](../LAW-0442/README.md), [0443](../LAW-0443/README.md), [0444](../LAW-0444/README.md)|A return count does not set a grain, kinetic symbol or clock speed. Compare a gate at fixed count against a fixed external interval. No gravity grain transferred to an atom.|
|[0445](../LAW-0445/README.md), [0446](../LAW-0446/README.md), [0447](../LAW-0447/README.md), [0448](../LAW-0448/README.md)|No extra binding force or inherited gap assignments. Check the old two-mode control, stress balance, the measured optical gap and the weak-contact limit together.|
|[Pulse-area control](../../../../project/pulse_area_control_report.md)|A calibrated gate does not imply detection over every preparation. The protocol prices missing records, reference pulses and readout timing separately.|

## Literature boundary

* Poincaré's electron stress proposal (1906) and Laue's static balance result (1911) precede this work. See [historical treatment](https://arxiv.org/abs/1303.7162) and [Giulini on the precise hypotheses](https://arxiv.org/abs/1808.09320). The gas virial argument and ordinary coupled-mode beating in 0448 earn no new-law credit.
* [Milburn 1991](https://doi.org/10.1103/PhysRevA.44.5401) already introduced random phase steps. [Gambini, Porto and Pullin](https://arxiv.org/abs/gr-qc/0402118) connected real relational clocks to intrinsic decoherence. [Diósi](https://arxiv.org/abs/quant-ph/0412154) compares time-uncertainty models. At quadratic order the same energy double commutator recurs. The proposed binding-based variance and finite jump phase are additional assumptions. No generic time-uncertainty theorem selects them.
* [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) and [multi-time experiments](https://arxiv.org/abs/1710.00707) distinguish conditioning on a clock from assigning a particular independent stochastic dynamics. [Gravitational clock decoherence](https://arxiv.org/abs/1611.09919) and [gravity gradients across atomic ensembles](https://arxiv.org/abs/2107.02405) have other physical causes. A [December 2026 preprint](https://arxiv.org/abs/2612.16548) studies gravitating clocks and mass uncertainty. None of those mechanisms is being fit as H12.
* [Current experimental sources and their individual signal maps](data.md). The project-specific proposal is a sharp empirical restriction on a familiar phase channel, with an interaction-energy and separation test. No literature priority claimed.

## Independent challenges and changes

Two independent reviewers received the candidate equations, domain convention and reference question before empirical scoring. Neither received fitting code or the other's answer. Their work is independent of Agent B's parent review. The implementing author wrote the numerical replay. No outside laboratory replication or independent raw data analysis.

|Reviewer challenge|Disposition|
|---|---|
|Physical reviewer varied the virial force law and action per event|[Equal-deficit examples](theory.md) and [solver witnesses](solver.log) refute a unique inference. The action assignment is a postulate.|
|Both reviewers changed the stopping rule and allowed correlated clocks|[Fixed count calculation](theory.md) and [Al⁺ reinterpretation](data.md) limit what an optical rejection excludes.|
|Mathematical reviewer proposed a common quantile, random marks and weak binding|[CDF replay](rivals.log), [mark bound](theory.md) and [coupled test](energy.md). Preparation memory can pass all fresh single-time calibrations.|
|Physical reviewer tested full Hamiltonian, position-dependent rate and independent kicks|[Trace identity and explicit energy debit](energy.md). Local and collective readings cannot be interchanged. Quantum motion in a general gravitational field remains open.|
|Author extended the weak-contact test to arbitrary sector-preserving dynamics and checked positive-amplitude bias|Finite-time energy result needs sector isolation. Rice sensitivity and nuisance priors retained alongside the failed amplitude. No validation of a Gaussian extreme tail.|

Formal scope is limited. Lean checks 15 implications including the scalar virial relation, mean and variance algebra, trigonometric rate, modulus, sine bound, diagonal energy, pair and cluster relations, a trace-cost implication, echo coefficient and decision margins. The first kernel run exposed an incorrect trigonometric rewrite and two tactic errors. The corrected version passes. Z3 checks 13 exclusions and 5 pinned examples in real polynomial arithmetic. The event distribution, continuum stress argument, matrix theorem, probability limits, apparatus and experimental likelihoods are outside the kernel proofs. No manuscript update.
