# Resolving the proposed phase-reference exhaustion

[Challenge](bit.md) · [Checks](proof.py) · [Log](proof.log) · [Parent theorem](../LAW-0241/reference.md)

Agent B correctly estimated the cold-field occupation and amplitude. The inference of about 10⁴¹ possible uses versus 2×10⁵⁷ needed compares different tasks. The whole-word ratio is sensitive to rare runs where every independent sign is correct. It bounds neither the lifetime nor the information of a reference used to measure a single common parameter. The [follow-up on #521](https://github.com/prabhatg/no-time-physics/pull/521) also highlighted the small mean shift. Here is a quantitative counterexample with an error and return guarantee.

## A repeated unknown sign

Use the parent's conserved shift instrument and N fresh copies of c|0⟩+i x s|1⟩ for **one** unknown equiprobable x=±1, c=cos(δ/2), s=sin(δ/2). Let the reference have coherent-state number amplitudes r_j with Poisson mean λ and take δ=ε. Its phase defines the convention. The relative sign is physical even if the overall input is twirled. Require an unbounded ladder or a truncation with negligible tail and sufficient unused levels.

By the phase representation the signed results x y_j are conditionally independent given θ with mean sin δ cos θ. The mixing measure is |Σ r_j exp(ijθ)|² dθ/(2π). This follows by taking the squared norm of the product of the commuting shift updates and applying Parseval. It does not require a literal classical hidden phase. Write V=E cos θ=Σ r_j r_(j+1)=E√(K/λ) with K Poisson. Since (√u−1)²≤(u−1)² for u≥0,

    2(1−V) ≤ 1/λ.

The average signed result has mean sin δ V. Its variance divided by the squared mean is at most

    a = 1/[N sin²δ V²] + (1/V²−1).

Cantelli's inequality gives majority error ≤a/(1+a), including ties as errors. For return averaged over output records, the shift J is binomial with parameters N and s² even at fixed x. Telescoping the isometric shift gives ‖Sʲr−r‖≤j‖Sr−r‖. The return infidelity therefore obeys

    1−F ≤ E[J²]/λ ≤ [N s²+(N s²)²]/λ.

For N=ceil(16/δ²), λ=4.76474×10¹² and δ≈2.07836×10⁻²⁹, there are about 3.70×10⁵⁸ uses. Mean shift is approximately four. The majority error bound is below .059 and return loss below 4.21×10⁻¹². [Arb](proof.log) checks conservative inequalities for the stated input intervals. Smaller direct branch enumerations agree with the moment and return formulas. The fidelity here is the squared overlap with the pure target in the chosen phase convention. Twirling the global input leaves the sign law invariant but makes the reduced token mixed. The reference is almost preserved **unconditionally**, not guaranteed on rare selected outcomes. The external source must supply the coherent weak copies, known relative orientation, memory, empty levels and enough interactions. This counterexample does not physically perform them within one coherence window. [The trace-coupled experiment](phase.md) accounts separately for its own resources.

## What is conserved?

Invariance forbids distinguishing states related by the symmetry when **all** accessible preparations and measurements respect it. This follows by moving the symmetry through the measurement effect, before any return requirement. Exact return of a finite pure token in LAW-0241 is a stronger instrument restriction. It does not derive electric charge, Gauss's law or the gauge group.

For an electromagnetic implementation, include charged matter, local gauge constraints and a link transporter U_ab. In a convention with ψ_a→exp(iθ_a)ψ_a and U_ab→exp(iθ_a)U_ab exp(−iθ_b), ψ_a† U_ab ψ_b is invariant. Its real and imaginary parts can read relative coherence while transferring one charge and changing link flux. A charged reservoir or two superconducting electrodes can supply a relative matter phase, with connecting fields and boundary conditions included. A photon local oscillator supplies an optical phase and carries no net electric charge. A neutral scalaron can drive a neutral oscillator but cannot supply an electromagnetic charge reservoir. Its real-field oscillator number is at best conserved in the exchange approximation. No exact electromagnetic superselection follows from that approximation. Compare [Aharonov and Susskind](https://doi.org/10.1103/PhysRev.155.1428) and [reference frames and superselection](https://arxiv.org/abs/quant-ph/0610030).

No phase comparison here fixes a rate from order alone. A shared oscillator with unknown rate gives relative phase ordering and periodic ambiguity. Turning phase into duration requires calibration, unwrapping and a physical memory.
