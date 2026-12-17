# What survives a complete record cycle?

[First design](plan.md) · [Pointer extension](addition.md) · [Steady-cycle extension](cycle.md) · [Cycle checks](steady.py) · [Reset checks](audit.py) · [Lean reductions](Cycle.lean) · [Entropy and calibration](tape.md)

**For classical adaptive decisions on independent ground pairs the one-use Fisher bound survives per delivered record. One coherent memory can violate that extension by a factor approaching the number of pairs it visits.** These are bounds on measured pairs at the reference input. Preparing new pairs and clearing memory are distinct physical tasks. A hidden quantum register cannot be declared clean solely because the observed stream is stationary.

## Classical feedback and steady operation

Adopt the [LAW-0240 gap bound](../../LAW-0240/detector.md). A fresh pair at each use has unique ground at θ=0, gap Δ>0 and accessible full-rank marginal ρ with tangent X. Put D=‖ρ^(−1/2)Xρ^(−1/2)‖² in operator norm. Only the accessible member can be touched. Each conditional instrument is independent of θ given its **complete classical history** h, including any private controller randomness. The new pair and local ancilla are independent of that history given θ. No unrecorded θ-dependent memory moves between trials. Instruments may adapt to previous outcomes. The score against a fixed h has conditional mean zero by probability normalization, assuming regular support. The local energy increase E_h obeys Δ I_h ≤ 4D E_h for the full trial outcome including flags.

Score increments are martingale differences. Consequently

    Δ I(tape) ≤ Δ Σ_h P(h) I_h ≤ 4D Σ_h P(h) E_h.

The first step is equality for the complete history and an inequality after discarding records by conditional Jensen. Include histories at which a trial actually runs, with actions chosen before its draw. This includes predictable continuation up to a bounded stopping time. Infinite lifetimes require square-integrable convergence, for example summable expected per-step information. No timeout is free if a side channel signals how much time elapsed.

In a stationary or periodic regenerative regime with mean energy increment e per attempt and positive delivery frequency r, define i as the long-run complete usable information rate per delivery, including any usable delivery-time signal. With compatible limits, **Δ i ≤ 4D e/r**. Equivalently, for independent identical trials the complete information is at least r times conditional valid-trial information. Information on the delivery flag itself and failed-trial outcomes can only add. This formula does not multiply unconditional precision by 1/r twice. If the initial controller distribution depends on θ, its initial information must be added and finite for this rate argument. A steady state cannot be assumed for a finite entropy sink. The result uses a repeatable supply of fresh inputs or counts their preparation elsewhere.

For the specific [two-spin Hamiltonian](../../LAW-0240/detector.md), the sharp curve

    e_min(I)=4.1−√[18.25−(2.4−1.2√(1−I/.36))²]

is increasing and convex. The inner positive argument before squaring is convex and the outer function x↦4.1−√(18.25−x²) is increasing convex there. Thus the mean cost per attempt is at least e_min(r i), with the no-information actions included. In a fair period-two schedule alternating optimized strengths .4 and .8, mean I=.144, mean E=.101431 and the lower bound is .0890554. Constant optimized strength at the same mean information attains the bound. This assumes full readout and no overheard control resource. The steady scaling is an analytical reduction with [Lean checks](Cycle.log) of score addition, weighted energy accounting, Cauchy and loss. It does not identify dissipated heat with pair energy.

## Coherent control and the corrected bound

For n independent fresh pairs allow an arbitrary joint channel on their accessible halves and a parameter-independent initial register, with no access to inaccessible halves even through free evolution during the modeled channel. Introduce independent parameters θ_i, Fisher matrix F and additive pair energies. To bound F_ii, freeze the other inputs at baseline. The other pairs and register are just an initial ancilla for pair i. Tracing them out after reading the final outcome gives a local instrument on i. Thus

    Δ tr F ≤ 4D Σ E_i,      Δ I_common ≤ 4D n Σ E_i.

The second inequality is Cauchy applied to each outcome's n scores along the common θ direction. It applies to a fixed n, including padding unused slots with untouched pairs in a bounded-length protocol. Substitution of a random mean lifetime for n is unjustified. Regenerative independent n-pair blocks satisfy the same factor n per delivered block. A memory spanning many blocks must be included in the block.

**Sharp counterexample.** Each pair has H=Δ(I−|Bell⟩⟨Bell|), Bell=(|00⟩+|11⟩)/√2. Prepare Schmidt amplitudes cos(π/4−θ/2), sin(π/4−θ/2) in that order. The accessible state is (I+sin θ Z)/2, D=1. Initialize a degenerate memory qubit at |0⟩. Apply exp(−it Z_i Y_mem) sequentially and read the memory once in X. For signs z_i=±1 the conditional X mean is sin(2t Σ z_i). The full mean is the imaginary part of

    ∏_i [cos(2t)+i sin(θ_i) sin(2t)].

Each pair has coherence attenuation cos(2t) at zero because the pointer rotations commute, so its energy increase is Δ sin²t. At common θ=0,

    I_common=n² sin²(2t) cos^(2n−2)(2t),     E=nΔ sin²t.
    Δ I_common/(4 D E)=n cos²t cos^(2n−2)(2t) → n.

For n=8, t=arctan(1/8), Δ=1, [exact enumeration](steady.log) gives I=2.50365 compared with .484734 from eight independent reads at equal pair energy .123077. A single fair binary output can have local Fisher information exceeding one. It contains at most one bit of Shannon information. As t→0 the ratio improves but information vanishes. The example assumes controllable impulsive gates, supplied order and an external X readout. The gates do not conserve the bare pair Hamiltonian. Their work reservoir must supply the pair increment. It is a counterexample about channels, not an autonomous engine.

## Physical accounting

Every cycle has to restore the apparatus or export residual state. If spent pairs leave, include their energy as outgoing matter or excitation stress. If the same pairs return to baseline, their energy may be recovered as work or dissipated during reset. A sum of a bare pair-energy floor and a Landauer heat floor can double-count a common energy flow. Include delivered data, heat, outgoing field, fuel, control, controller correlations, any recovered work and binding or interaction energy in the first law. Counting irreversibly erased independent bits is a separate [thermodynamic assumption](tape.md). The echo's finite-duration contact can use the inaccessible half indirectly, violating this section's strict premise. Its charged preparation and readout are in [LAW-0240](../../LAW-0240/echo/README.md).

Time here uses externally specified gate angles, prepared order or lifetimes. There is no geometric ruler. Neither autonomous duration nor length follows from these results. A metric model with identical statistics remains possible.

Run **bash replay.sh** with the study dependencies or **bash replay.sh --skip-lean**. Ten Lean statements certify reduced real implications. Z3 checks seven exclusions and two controls. Symbolic, combinatorial and numerical evaluations are separate. No claim is made for the energy optimum of a closed gravitational detector.
