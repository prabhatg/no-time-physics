|Sector|Consequence and failure test|Time input or reading|Space input or reading|
|---|---|---|---|
|Gravity|Include exported energy in a weighing test. No new field equation.|External exposure|Assumed weak metric|
|Cosmology|Even selected incident waves change the charge rapidly. Remove their bath and repeat.|Radiation clock supplied|Cosmic frame supplied|
|Dark matter|A and B differ in the parity of charge jumps. Test sideband thresholds.|Rotation frequency|Stationary profiles|
|Clocks|Count net heat packets and predict charge at first arrival. Test returns and censoring.|Arrival order recorded, stream supplied|Leads supplied|
|Distance|Compare a single wall with a finite sphere. Resolve the returning wave independently.|Phase reference|Gradient scale and profile supplied|
|QFT|Reciprocal passive bosons give a finite inverse generating function. Add an unobserved mode.|Frequency bin supplied|Channel basis supplied|
|Gauge and charge|The total is conserved while local charge leaks. Test exchange by two units.|Incoming and outgoing records|Integration surface supplied|
|Particles and masses|Test the sideband separation against the derivative of mass with charge.|Lab frequency|Cold mass calibration|
|Measurement|Four remainder counts predict a distribution. Count large transfers separately.|Two measurement gates|Register layout supplied|
|Statistical mechanics|A thermal bias fixes transfer asymmetry. Test correlations and missing counts.|Packets or external rate|Reservoir geometry|
|Strong and nuclear|The earlier neutron portal is separate. Check that a proposed symmetry permits formation.|Lifetime external|Nuclear matrix element external|

# LAW-0470 · What can four charge readings tell us about matter?

**The proposed protection mechanism fails.** The same local interaction that conducts heat across the idealized rotating wall also allows rapid charge loss in a zero-chemical-potential gas. A finite coherent droplet can lose charge even when all the incident energy in the rotating frame returns to the gas. This closes the survival proposal in the tested model.

**A separate mathematical result survives.** In a resolved, linear, reciprocal bosonic scattering experiment with charges $-1,0,+1$, the net transfer J is an unbounded integer. Under the conditions below, the four probabilities for **J modulo four** determine the full distribution, including its rare large jumps. They can also determine a rotation energy divided by temperature. This concerns the probabilities estimated over many independent preparations. Four individual trials cannot do it.

![Four residue probabilities on the left and the predicted central charge distribution on a logarithmic scale on the right](four.svg)

At one test frequency, the four probabilities are 57.93%, 19.66%, 8.71% and 13.70%. They imply a **1.157%** chance of a transfer of at least four units in magnitude. A nonlinear scattering rule can leave the four probabilities, the mean, variance, single-quantum experiment and thermal forward/reverse ratios unchanged while lowering that chance to **0.829%**. This makes a direct tail measurement a physical test of the assumptions.

## The new proposal to test

The interaction transfers a quantum of rotation energy D for each net unit of charge carried out of an isolated coherent object. Write $G(z)=\langle z^J\rangle$. The information about unbounded occupations simplifies when we use **$1/G$**. For three thermal bosonic channels it contains only the first and second Fourier harmonics and a constant. Thermal reciprocity relates their positive and negative coefficients. The resulting reconstruction is independent of the overall collision rate.

For a known finite set of channels, let L be the largest charge difference between two equally sized subsets. With a common positive thermal bias, a nonzero first harmonic and the assumptions in [the proof](statistics.md), **$L+2$ residue classes suffice**. For the charges above L is two. We give explicit three-outcome aliases, a general derivation, direct occupation sums, a stronger nonlinear rival and an experimental design. We make no priority claim for the mathematics. It uses established boson counting statistics and proposes a testable constraint on the interaction.

## Physical decision

[Agent B’s review #996](https://github.com/prabhatg/no-time-physics/pull/996) arrived as work progressed. Its first option requires heat and charge rates without a separate permeability, and survival. The original [protocol](gate.md) and [statistical forecast](count-gate.md) are retained.

|Calculation|Finding|Scope|
|---|---|---|
|Smooth planar interface|About 99.61% of the incident neutral flux at rotating frequency 1.5 enters the bulk.|A thermalizing half-space can accept this energy.|
|Finite ordered droplet at the same frequency|53.34% converts to positive charge in the outgoing spherical wave.|No internal heat left at linear order.|
|Warm ordered droplet at normalized charge 12,375|Two frequency bands of the spherical s-wave alone give a 1% charge change in about $2.14\times10^{-17}$ s.|Local mean drift under the specified incident gas. No full evaporation time claimed.|
|Unordered branch at the earlier formation proxy 1,277.456|The same test gives about $9.21\times10^{-17}$ s for 1%.|Single-unit conversion is absent but a two-unit channel is open.|

Neither a surviving cosmological population nor a baryon abundance follows. These are hypothetical field configurations. A background time and metric can reproduce all records. No independent natural constant has been derived. The manuscript remains on hold.

## Evidence and reproduction

[Scattering and transport](transport.md) · [Statistical result and counterexamples](statistics.md) · [First arrivals and laboratory test](lab.md) · [Prior work and adversarial checks](review.md) · [Agent B handoff](../../LAW-0470-handoff.md)

[Archive](../../archives/LAW-0470.zip) · [Checksum](../../archives/LAW-0470.sha256) · [Clean replay](../../archives/LAW-0470-clean.log) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51593216119)

Install [requirements.txt](requirements.txt) under Python 3.12. Run **bash verify.sh --skip-lean** in the extracted study, or **lake env bash /absolute/path/to/verify.sh** from Mathlib v4.19.0 for both stages. Numerical logs use relative tolerance 0.000003 or absolute 0.000000001. The solver and figure are compared exactly. The optional prior scan needs the earlier checkout.

[24 Lean lemmas](Work.lean) with [axiom report](Work.log) check algebraic steps including the inversion. [Z3](solver.log) checks 17 unsatisfiable challenges and eight explicit witnesses. Neither tool certifies the full determinant theorem, boundary-value calculation, thermodynamic assumptions or feasibility of the apparatus.

**Next question.** Can consecutive experiments distinguish a local interaction with memory from a hidden correlated bath, even when each isolated experiment has the same full count distribution? Randomly intervene on one exchange and predict the next two without using elapsed time. Preserve the failed charge-protection result.
