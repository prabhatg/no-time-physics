# A quantum can register without a phase reference

[Agent B #522](https://github.com/prabhatg/no-time-physics/pull/522) · [Later discussion](https://github.com/prabhatg/no-time-physics/pull/521#issuecomment-7793625839) · [Forecast](review.md) · [Numerics](detect.log) · [Active probe](squeeze.log) · [Abstract counterexample](reuse.md)

## Which measurement?

Take m=20 meV and a nominal local energy density .4 GeV/cm³. Treat one coherence cell as a single plane-wave coherent state for this calculation. This is a favorable phase model. A virial distribution generally involves multiple modes. With v=.001, the de Broglie side 2π/(mv)=.06199 m, time t=2π/(mv²)=.20678 μs, mean occupation N=4.765×10¹² and field modulation ε=√[ρ/(3M²m²)]=2.0784×10⁻²⁹ agree with B. Each window has one unknown phase. The nominal cube and time include 2π by convention.

The [stress vertex](spectrum.md) on resonance displaces a cold harmonic mode. For f=ε cos(mt+φ) in a rectangular window, the rotating-wave displacement magnitude is ε t |Θ_j|/2. It comes from integrating the drive in the interaction picture. Tuning to the actual carrier rather than rest mass changes prefactors at relative order v². Detuning d multiplies the amplitude by sinc(dt/2). Ignoring losses,

    S_j = mean transferred quanta = ε² t² Ω_j b_j/8.

This is a coherent exposure, distinct from the stationary random-band experiment. For near-degenerate modes at the carrier and fixed B the sum is at most S=ε²t²mB/8 to that accuracy. Coherent recombination aligns the displacement vector into one output, with no extra gain beyond its squared norm. A passive vacuum dilation preserves that norm across all outgoing modes including losses. The lever is oscillator strength, not the number of partitions of a fixed device. This limit presumes independent cold mechanical modes, linear mixing and a fixed exposure. It is no universal bound on amplifiers or all matter.

For a number reader the joint conditional likelihood is Π exp(−S_j) S_j^k_j/k_j!. Its Fisher information for the **common phase is zero**. The information for log energy density is Σ S_j for fixed conversion and zero background. Global phase averaging leaves this number law unchanged. Marginalizing over unknown amplitude fluctuations can correlate the outputs. The number law alone cannot identify the signal origin.

Add a phase-locked comparison mode with mean L. Balanced interference at quadrature gives local means (L+S)/2 and derivatives ±√(LS), so the joint Poisson information is 4LS/(L+S). An arbitrarily strong calibrated oscillator gives 4S, also the pure coherent-state quantum limit 4 Var(number). Splitting the same signal without an independent phase comparison still gives zero for the common phase. An unknown arm offset is degenerate with φ. See the [independent passive-port review](inverse/README.md). Two opposite phases with a perfect frame have best success (1+√(1−exp(−4S)))/2. One unit of local Fisher information is not a bit or a global phase determination.

## Same coupling, information and disturbance

For one reciprocal resonant mode pair take a beam-splitter rotation with sine √η, η=S/N at weak transfer. It follows from the quantized exchange Hamiltonian with a mode volume fixed by N, since g=|Θ_j|/√(12 M²mV_box), sin²(gt)≈g²t². The incoming coherent state and vacuum give product coherent outputs of amplitudes √(1−η) α and √η α. Thus the field loses S quanta on average, and the return fidelity is exp[−N(1−√(1−η))²] against free rotation. It remains that state even conditioned on probe number. Energy is conserved in the joint distribution. A number eigenstate instead becomes correlated with the probe and carries no coherent phase. The imposed mode isolation and switching are resources.

At the kg benchmark S≈1.66×10⁻¹⁷, η≈3.49×10⁻³⁰ and field infidelity ≈1.45×10⁻⁴⁷. Optimal relative phase information is at most 6.65×10⁻¹⁷ per window. The ideal binary advantage is 4.08×10⁻⁹. One unit by mass alone would require 1.50×10¹⁶ kg at this assumed stiffness per mass in one coherent patch. Even filling that cube at 3000 kg/m³ gives only .715 kg. The kg example is a normalization, overoptimistic for a single mode at that density. Unknown phases on later windows are different parameters. Adding observations improves a common power estimate without recovering the lost phase.

## Attempt to break the passive limit

[Exploratory design](squeeze.md) · [90-digit covariance calculation](squeeze.py)

Prepare the sensing mode in squeezed vacuum with quadrature variance u/2 and conjugate variance 1/(2u). For local phase perturbations along the measured quadrature, the reciprocal mixer injects vacuum variance η/2 and an additional output loss l mixes in vacuum. Homodyne information is

    F=4 S/[η+(1−η)u+l/(1−l)].

In ideal lossless operation u≈6.65×10⁻¹⁷ gives F=1. This requires **161.77 dB** of squeezing, 3.76×10¹⁵ probe excitations, 1.20×10⁻⁵ J stored at this gap and an external pump, timing and phase standard. With l=10⁻¹² the limiting F is 6.65×10⁻⁵ even at unlimited squeezing. Internal losses, thermal excitations, frequency uncertainty, saturation and phase errors are omitted. A rotated quadrature mixes in the variance 1/(2u), making the alignment tolerance of order u. This test assumes a preselected local phase neighborhood. A full unknown phase would require additional quadratures or adaptation.

The same mixer emits η sinh²r≈1.31×10⁻¹⁴ quanta back into the field for u=exp(−2r). The script propagates both covariance matrices and means, checks energy and computes the field overlap with the original coherent state. Infidelity is ≈1.31×10⁻¹⁴. This is a mathematical escape from the passive limit with a new resource. No proposed apparatus supplies it. The interface to matter remains a material model.

## Fifth force

At strength α=2β²=1/3, the range is 9.866 μm. [Reconstructed mask](range/mask.py) and [95 runs](range/runs.csv) come from [LAW-0239](../LAW-0239/lab/README.md), using [Lee et al.](https://arxiv.org/abs/2002.11761) and the thesis amplitudes. [New scan](range/test.py) and [scores](range/test.log) profile three independent gains. Δχ² relative to Newton is −.00180 at 1/3 and −.344 at 66. The upward crossing of Δχ²=3.84 relative to Newton is α≈2635, drifting to 2385–2912 for ±1 μm shifts. This diagnostic is neither a confidence limit relative to the best fit nor a combination of all force experiments.

Increasing a common coupling alone to reach one expected flat-band count per kg year would require at least α≈65.7 even at ideal strength allocation. This changes the theory and the historical screen alone does not rule it out. Reaching unit passive phase information would formally require α≈5×10¹⁵. At 10¹⁶ the score penalty already exceeds 450000. Such a change also invalidates holding composition and dynamics fixed. Resonance and squeezing leave the static coupling unchanged. No laboratory feasibility follows from passing a force screen. The [thermal comparison](dark/README.md) separately varies the force range at fixed coupling.
