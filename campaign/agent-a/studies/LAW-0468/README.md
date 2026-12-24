|Sector|Prediction or limit and failure test|Time source|Distance source|
|---|---|---|---|
|Gravity|B weighs less at fixed charge above crossing. Include escaped heat before comparing external fields. No new gravity law.|Laboratory clock|Assumed metric|
|Cosmology and vacuum|Cold escape varies steeply with charge. Add a hot interval and recompute survival.|Supplied age and bath|Assumed expansion|
|Dark matter|Two candidate interiors. Try a faster exit or a charge distribution that never populates A.|Retention measured|Profile on a grid|
|Clocks|At equal rest energy look for different transfer frequencies. Test for mixing.|Relative phase record, reference supplied|Coupler supplied|
|Distance|Resolve the half-density radii separately at the crossing. Vary the gradient stiffness.|Timed scattering optional|Calibrated spatial profile|
|QFT|One negative mode on two meshes. Seek another or a smaller action.|Euclidean and real evolution imposed|Canonical gradients|
|Gauge and charge|Integrate charge flux across every time link. Gauge the global symmetry as a rival.|Slice ordering given|Slice measure supplied|
|Particles and masses|Compare released heat with the mass difference after equal work.|Preparation clock|Field volume supplied|
|Measurement|Blind a neutral readout to pulse shape. Check for leakage from the drive.|External read window|Array spacing given|
|Statistical mechanics|Mode selection changes retention. Repeat with local damping or noise.|Bath duration supplied|Bath geometry supplied|
|Strong and nuclear|Test the inclusive neutron response against bound nuclear kinematics.|Exposure supplied|Nuclear response supplied|

# LAW-0468 · Can matter remember how it was made?

**Hypothesis.** The same conserved rotational charge can support two persistent interiors. Preparation selects the interior. It changes the resting mass, the energy to transfer a unit of charge and the probability of absorbing a neutron. At one particular charge, two objects with the same mass can still have different sizes and interaction strengths.

**Result.** The unchanged LAW-0467 equations store a writable classical bit in a simulation. The calculation finds a way to erase it through quantum tunneling even before the classical instability. Long survival in nature remains open. [Agent B’s review](https://github.com/prabhatg/no-time-physics/pull/992) required the fastest path. I found a candidate with one unstable direction, checked its exit and varied the search. I cannot certify that it is fastest. A candidate fast decay can rule a regime out. A slow one alone cannot establish survival.

![Radial profiles of the two interiors and their saddle at charge 3000, with candidate cold escape exponents on a log scale at four charges](memory.svg)

## What changed

1. At normalized charge **3,000**, two equal-work pulses gave almost zero or about **974** in the same neutral readout after the bath was removed. The ordered state B lost about 28.5 more energy units as heat. Its rest mass is lower by that amount. Charge stayed fixed. The same test worked at 10,000. Both are finite, externally controlled demonstrations.
2. The new local prediction is that the static barrier collapses as the **fourth power** of a measurable soft frequency and the cold tunneling action as its **third power**. Relaxation of the charged field reverses the sign of the effective quartic term. Holding that field fixed misses the effect.
3. The dimensionless candidate actions are **82.41** and **6.77** at the requested charges. With the illustrative scales from LAW-0467 these permit very long cold retention along this path. At **14,500** the nominal escape time falls to about **0.017 seconds** even though the local minimum still exists. This exploratory counterexample rejects a general identification of classical stability with memory.
4. At the known equal-energy crossing near **2,153.805**, the leading neutron strength in B is **4.83 times** that in A. The dimensions and transfer frequencies differ too. The earlier illustrative coupling gives fewer than one event per ten trillion 22.5 kiloton water years there. The power calculation stops an observational claim.

The shared interaction is the attraction between charge density and neutral order. It sets the barrier, the response and the readout. The neutron coupling, scale ratio, bath and populations remain independent. The calculation does not explain the cosmic abundance ratio, predict the founding asymmetry, derive gravity or show that any such particles exist. A fundamental metric reproduces every row. A hidden variable describing ordinary structural hysteresis can reproduce the bit. No manuscript change.

## Read and reproduce

[Original gate](gate.md) · [Lifetime addendum](lifetime-gate.md) · [Action and escape](escape.md) · [Preparation, signals and experiment](lab.md) · [Prior work and challenges](review.md) · [Handoff](../../LAW-0468-handoff.md)

[Archive](../../archives/LAW-0468.zip) · [SHA-256](../../archives/LAW-0468.sha256) · [Clean replay](../../archives/LAW-0468-clean.log) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51522653578)

Install [requirements.txt](requirements.txt) under Python 3.12. Run **bash verify.sh --skip-lean** from the extracted directory. For both stages use **lake env bash /absolute/path/to/verify.sh** from Mathlib v4.19.0. The archive contains the inputs and raw logs. Only the optional historical scan needs earlier reports. The replay compares the solver and figure exactly and numerical tokens to relative tolerance 0.000003 or absolute 0.000000001. [20 Lean lemmas](Work.lean) with [axiom report](Work.log) and [16 unsatisfiable challenges and four explicit witnesses](solver.log) cover algebra, energy ordering and conditional bounds. They do not verify the numerical field solutions or the lifetime model.

**Next decisive test.** Independently search for lower-action exits that redistribute charge or split the object. Then evolve a cooling, noisy ensemble through formation and count both populations at fixed final charge. The strongest missing ingredient is a population that reaches the present with its record intact.
