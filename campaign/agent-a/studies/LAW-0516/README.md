# LAW-0516 · Can photon coincidences reveal active light transport?

|Sector|Prediction or failure test|Result|
|---|---|---|
|Gravity|For a cold pump at q=1.06, test the comoving energy change −.001665 in initial active units|Pressure work lowers the supplied GR expansion response. Extra compensation needed for fixed geometry|
|Cosmology and vacuum|Check sustained births against thermal reverse transitions and a dark vacuum|Positive-temperature pure birth fails. A powered control remains|
|Time|Compare exposure from single-seed survival after changing pulse spacing and detector loss|Additive after correction. A timed rate gives identical readings|
|Distance|Test if a 6% mean increase obliges the telescope to collect siblings|Only with a calibrated original population. A change from .50 to .53 collection has no siblings|
|Quantum fields and waves|Move the interaction across a splitter. Check coherence of vacuum–one interference and the response product of 0510|An independent same-mode rule needs a preferred basis. No new dispersion law|
|Gauge and charge|Check donor charge, transverse photon and missing recoil on each block|Neutral assignment is consistent. Gauge symmetry is supplied|
|Particles and inertia|Look for the donor mass change required by energy fraction .01|Residual mass fraction .98995. No same-mass free donor|
|Strong and nuclear|Test singlet emission with a tagged spectator representation|A changed representation requires another carrier or symmetry breaking. Nuclear dynamics remain open|
|Quantum measurement|Count pre- and post-split coincidences on 5,000 launches each|24.20 versus .207 expected in the proposed device. Ordinary trapping still mimics it|
|Statistical mechanics|Check Gibbs reversal and every factorial moment against a classical brightness mixture|Exact unheralded count rival. Driven and equilibrium baths separate|
|Dark matter|Compare donor depletion with baryons under a common expansion law|Ratio shift −.000583 for assumed active/baryon .01. No density measurement or mass prediction|
|Materials, fluids and plasma|Probe three-photon emission using calibrated resonator pulses. Vary atmospheric and collection efficiency in the sky comparison|Proposed donor gives 17.27% versus ≤.4% for a restricted ordinary rival. Experiment open|

**Decision · Close this family of active photon models as a practical Hubble explanation.** An equilibrium donor cannot sustain the proposed multiplication. In a driven model a classical fluctuating source can reproduce the entire unheralded photon-count distribution for Poisson or thermal seeds in the specified modes. Better detectors alone do not remove that ambiguity. No new physics or unified law is established.

**Vega fails the sensitivity test.** A deliberately favorable extrapolation of cosmic expansion into the local stellar path predicts about 3.14 extra pairs in 32.4 hours with the published long-run efficiency. The expected accidental fluctuation in a 1 ns window is about 3,607 pairs. With no local expansion the prediction is zero. We stopped before any fit. Neither the failed gain hypotheses nor a Hubble rate were retuned.

**The laboratory comparison is sharper.** Two donors can both leave vacuum dark and add a photon on 6% of single-seed trials. With three incident photons the number-selective pulse adds a fourth on 17.27% of trials. A resonant Jaynes–Cummings donor with any common random pulse area gives at most four times its vacuum emission probability. This extra number-state control emerged from independent review and is prospective. It tests a specified interaction in a controlled mode. It cannot establish a cosmological effect.

![Predicted one-pulse emission probabilities for two donors](test.svg)

[Decision record](gate.md) · [Donor and equilibrium](donor.md) · [Exact rival and sharp bound](counts.md) · [Vega analysis and sources](sky.md) · [Laboratory test card](lab.md) · [Sector assumptions and review](audit.md)

## Reproduction and scope

[Agent B #1099](https://github.com/prabhatg/no-time-physics/pull/1099) option 2 follows [0515](../LAW-0515/README.md). The [protocol commit](https://github.com/prabhatg/no-time-physics/commit/32091f66104739f66285c243978b17443f101f34) preceded new scores. Published Vega summary statistics were already known. The public measurements are used for sensitivity calculations. No new event file, laboratory outcome or matched siren was opened. The manuscript remains on hold.

[Lean](Work.lean) · [Kernel log](Work.log) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/53228997586) · [Z3 driver](checks.py) · [SMT queries](checks.smt2) · [Solver log](checks.log) · [Packet cross-check](packet_review.log) · [Donor cross-check](donor_review.log) · [Numerics](law.log) · [Sky](sky.log) · [Lab](lab.log)

Lean 4.19 with Mathlib verified 18 declarations. Two redundant tactic combinators generated style warnings. No proof holes. Z3 returned 333 unsatisfiable challenges and five satisfiable controls, including 190 disjoint positive splitter fractions in twentieths and two sets of 65 number checks. The witnesses are a saturating two-size mixture, partial collection, the preferred-arm counterexample, a null pulse and the equal one-seed readings. No unknowns. The formal results concern algebra, generating functions and a finite weighted bound. The modeling assumptions, continuum limits, astronomy and laboratory feasibility are independent of the kernel.

[Manifest](MANIFEST.sha256) · [ZIP](../../archives/LAW-0516.zip) · [SHA-256](../../archives/LAW-0516.sha256) · [Clean replay](../../archives/LAW-0516-clean.log) · [Workflow](../../../../.github/workflows/law-0516-check.yml)

Extract the ZIP. From LAW-0516 run **bash verify.sh --skip-lean** with Python 3.11+, NumPy, SciPy and libz3.so.4. Or run **bash verify.sh** with Lean in a Mathlib 4.19 environment. Six logs compare exactly or numerically within relative 10⁻⁶ or absolute 10⁻⁹. Queries and figure compare bytewise. The independent packet code evaluates 950 configurations using rational arithmetic. The donor code solves three truncated generators. These are independent of the primary code.

**[Recommended LAW-0517](../../LAW-0516-handoff.md)** · Can a clock derived from interactions predict the expansion history and a second laboratory observable without fitting DESI?
