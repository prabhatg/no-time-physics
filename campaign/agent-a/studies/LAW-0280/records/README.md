# Can one read time from the selected state?

**Independent observer audit.** The two unwrapped Ramsey records resolve duration in transfer units. A separate flux reading resolves the site count. The pure ground state on the full finite algebra cannot provide a modular clock. In a faithful Gibbs state, two mode-resolved population ratios determine the modular conversion to transfer units *conditional on the dispersion law*. This last distinction matters because a change in energy scale can leave the whole state unchanged.

[Design](design.md) · [Extra test](extra.md) · [Lean](Reading.lean) · [Axioms](Reading.log) · [Arb and Z3](observer.py) · [Output](observer.log)

## Duration without knowing the mass

Write a=1+m>1. The [Wilson transfer rule](../plan.md) gives E₀=ln a and Eπ=ln(a+2) for the origin and a single π axis on an even cube. A neutral pair excitation promotes a filled negative mode to a positive mode at the same crystal momentum. Its energy is 2E. Prepare coherent superpositions of ground and pair using external pulses that supply the energy. Analyze the two quadratures on separate copies and track full turns against the preparation phase. With one common start and stop the two directed counts are

    H = T ln(a)/π = 6.81876464846
    B = T ln(a+2)/π = 36.0170436226.

The ratio B/H = 1 + ln(1+2/a)/ln a decreases strictly from infinity to one for a>1. The decreasing positive numerator of the second term and increasing positive denominator prove uniqueness. Reading.ratio verifies this comparison for any normalized increasing logarithm satisfying the quotient rule. Once a is known the duration follows from B. A factor of π in this expression already accounts for the two-excitation energy gap.

**Arb.** At ±.001 turn per observed record, two rival predictions can differ by at most .002 turn. Inverting the entire .002 box around the synthetic target by monotonic endpoint bisection gives |m−.25|<.000105 and |T−96|<.008. This is elapsed real time in units of the supplied lattice spacing after analytic continuation. No integral number of clock updates is assumed. The precision envelope applies to successful, coherent records. No hardware achieving these bounds is modeled. Lost turns, unresolved mode tags and absence of a stop event are outside this conditional forecast. In particular a single wrapped endpoint measurement cannot count turns.

**Counterexample.** With wrapped readings, T=94438 is consistent with some shared clock data. The additional flux probe below still allows T≈465315.752190 with the original m and J. A tighter exploratory alias at T≈1297020.65658 is within .001 turn of *all three ideal wrapped phases*. Search used floats and Arb verified the candidate residuals. There is no minimality claim.

## Length from an independent response

Even boxes of different sizes share both clock readings. On a third preparation apply the calibrated flux Φ=π/2 and use the tagged zero Fourier mode in a uniform link gauge. Its shifted momentum is k=Φ/J. The frequency follows from d=a+1 and c=cos k,

    C = cosh E(k) = (d²+2−2dc)/(2(d−c)).
    F = T E(k)/π = 7.42936609972.
    1−c = [2a(C−1)−(a−1)²]/[2(d−C)].

Reading.momentum checks the algebraic inverse. The denominator stays positive since d−C=(d²−2)/(2(d−c))>0. Arb applied to J=Φ/arccos c on the same tolerance box gives |J−16|<.078. Z3 excludes another integer. This gives a count for the chosen periodic cycle with known connectivity and mode index.

Flux known only as a holonomy and an untracked mode winding permit J=80, Φ'=5π/2. The shifted momentum is unchanged. Add π/2 to both fluxes while tracking the same branch. The readings split by 1.304794 turns at the frozen settings. Reading.winding and Z3 check the arithmetic. Tracking the branch and imposing the incremental flux are instrumental resources.

## What a Gibbs state supplies

Use the finite full matrix algebra and the [thermal time proposal of Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019). For a faithful Gibbs density ρ=exp(−βHphys)/Z define σ_s(A)=ρ^(is) A ρ^(−is). Each matrix unit |i⟩⟨j| picks up phase s(ln pᵢ−ln pⱼ)=−βs(Eᵢ−Eⱼ). In the Heisenberg convention α_t(A)=exp(itHphys) A exp(−itHphys), the two flows agree at t=−βs. The sign reverses with the opposite modular convention. Reading.modular checks the exponent identity under the given log probabilities.

At β=2 the joint population ratios of a pair configuration to its ground configuration, holding every spectator mode fixed, are .409600 and .00896327159413. The ratios also follow by tracing out independent spectators. At modular parameter s=−48 the two phases agree with the 96-unit Ramsey experiment. The diagonal Gibbs state has no Ramsey coherence by itself. A population measurement, a perturbation and an observable sensitive to relative phase serve different roles.

* **Calibrated model.** Taking minus logarithms of the two population ratios gives 2βE₀ and 2βEπ. Their ratio fixes a by the same monotonicity theorem. An exploratory Arb inversion allowing ±.1% relative ratio errors about the target gives |m−.25|<.000403 and |β−2|<.000635 in transfer units. This supplies a conversion factor given the mode labels, Wilson coefficient, sampling law and unit convention. It does not supply a value of s for an event.
* **State alone.** Replacing Hphys by 2Hphys and β by β/2 preserves ρ exactly and changes phase advances at a fixed external duration. Reading.thermalScale and Z3 check the scale ambiguity. On the full matrix algebra the pure ground projector has zero eigenvalues, so the logarithm required for faithful modular flow fails. Its rank-one support carries only a trivial flow. All positive multiples of the Hamiltonian keep its ground state. A local restriction may yield a faithful reduced state, but the subalgebra and agreement of its modular flow with operational evolution need a separate test.

The measurements require supplied control, coherence, graph periods, boundary conditions and an action. A common rescaling of physical durations and lengths by r, all energies by 1/r and physical inverse temperatures by r leaves these records unchanged. A fundamental metric remains admissible for both measurements. Six Lean theorems cover conditional implications. Three Z3 exclusions and two arithmetic witnesses cover the reduced constraints. The physical interpretation and logarithm axioms are analytical. No fundamental time origin, spacetime ontology or self-starting clock follows.
