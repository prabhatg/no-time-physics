# Gate 1 · What physically supplies a second photon?

**Verdict.** A number-selective donor can have an upward rate proportional to photon number and obey thermal detailed balance. Its equilibrium dynamics include the reverse transition. No positive-temperature bath supplies the sustained one-way process. Only the externally powered version goes on to the instrument calculation. This keeps the thermal failure separate from the question of what an engineered apparatus can do.

## A concrete exchange and its limits

Take one selected cavity mode with annihilation operator a and N=a†a. Give a two-state donor a gap ℏω=hν, ν in cycles/s and ω in radians/s. Stipulate

    J = a† √(N/(N+1)),     J|n⟩=√n |n+1⟩,
    H₀ = ℏω(N+|e⟩⟨e|),     H_int = ℏg(J σ₋ + J† σ₊).

The inverse here is harmless on vacuum. Orthogonal pairs |n,e⟩ and |n+1,g⟩ have equal total energy. The interaction commutes with H₀ and rotates a pair through √n θ with θ=∫g dt. The added quantum comes from the donor. Vacuum and |1,g⟩ are uncoupled. This is the [0514 block](../LAW-0514/quantum.md) with an explicit reverse bath. A proposed apparatus is a dispersively coupled transmon and resonator. Use separate calibrated sideband couplings on the chosen Fock pairs, null the 0→1 block and set angles proportional to √n. [Photon-number selective swaps](https://arxiv.org/abs/2503.10623) and [nonlinear selective Jaynes–Cummings schemes](https://doi.org/10.1088/0953-4075/46/20/205501) support the ingredients. They do not establish this exact Hamiltonian, the proposed error floor, or a cosmic medium. The support takes recoil. Detuned sideband drives supply the energy mismatch and phase reference. One must log drive work and reset heat in addition to the resonant idealization.

In the weak repeated-collision limit use excited and ground fractions e and g₀, e+g₀=1. For collision frequency f and small pulse area θ take fθ²→γ. On bounded occupations the upward rate is γ e n, reverse from n+1 is γ g₀ n. The reverse is mandated by the same matrix element. The factor n instead of n+1 comes from the nonlinear coupling, not from dropping spontaneous emission from an ordinary dipole law. Fresh fully excited donors produce pure birth as an ideal limit. An isolated finite bath depletes. The phase between vacuum and one photon is also affected. Tracing the excited donor multiplies that coherence by cos θ for one pulse and by exp(−u/2) in the many-pulse limit at exposure u. A phase-preserving linear amplifier has different vacuum noise, as already tested in [0514](../LAW-0514/quantum.md).

For a positive-temperature bath, r=e/g₀=exp(−hν/kT). The Gibbs law πₙ ∝ rⁿ satisfies πₙ e n=πₙ₊₁ g₀ n on each edge. Vacuum is a separate communicating class, so this Gibbs distribution is stationary but not uniquely attracting. For one incident seed the state never becomes vacuum. Its mean m solves

    dm/dt = γ[e m − g₀(m−1)],
    m(t) = 1 + r/(1−r) [1−exp(−γ(g₀−e)t)].

It tends to the occupied-sector mean 1/(1−r). At 608 nm, reaching 1.06 requires at least 8240.51 K asymptotically, strictly more for finite exposure. At 2.7255 K log₁₀ r ≈ −3770.75. A beam in equilibrium with the bath has no net gain. An independent matrix exponential with 16, 32 and 64 as highest number states recovers 1.2329352627 at r=.25 and γt=2. [Evaluator](donor_review.py) · [Output](donor_review.log).

## A real competing donor

The ordinary resonant Jaynes–Cummings pulse from an excited donor gives pₙ=sin²(√(n+1)θ). Its one-atom trapping mechanism is established in [Weidinger et al.](https://doi.org/10.1103/PhysRevLett.82.3795). It already evades a simplistic test for a dark vacuum and a response to one photon. Send a π pulse with probability .06/sin²(π√2) and otherwise do nothing. Then p₀=0 and p₁=.06 exactly. For **any** distribution of pulse areas common to all input numbers,

    p₃ = 4 E[sin²θ (1−sin²θ)] ≤ 4 p₀.

This includes pulse-area jitter. A dark vacuum forces a second dark transition at three photons. The generalization p_{m²−1} ≤ m² p₀ follows from |sin(mθ)|≤m|sin θ| for integer m. This scope excludes detuning, multiple donors, number-dependent preparation and selective pulse shaping. The nonlinear block on the principal pulse branch instead predicts p₃=.1727409 when p₁=.06. See the [laboratory comparison](lab.md). The identity is an application of known micromaser physics. It is not evidence of a new force.

## A preferred mode is required

A photon in u=(a+b)/√2 placed in the amplifier before the splitter yields a nonzero chance of populating both arms. Separate vacuum-dark amplifiers on a and b after splitting leave a single seeded arm in each number branch. No state with both arms occupied is produced. The total law agrees and ideal number means match. A preferred set of modes or a mode-mixing rule must be specified. A passive basis change with the Hamiltonian transformed as well cannot change an observable. This comparison physically changes the coupling.

For a symmetric completion on D degenerate modes let Jⱼ=aⱼ†√[N/(N+D)] with N the total. The rates sum to N and, conditional on birth, the mode probabilities are (nⱼ+1)/(N+D). Starting with one photon in the observed mode, the first daughter enters it with chance a=2/(D+1). The probability two specified daughters both enter is b=6/[(D+1)(D+2)] by exchangeability of the reinforced draws. With total geometric gain q and K collected in the selected mode,

    E K = 1+(q−1)a,     E[K(K−1)] = 2(q−1)a + 2(q−1)²b.

At q=1.06 and D=100, the selected mode gains only .1188%. Hiding the excess in many modes also removes most of the targeted brightening. This generalizes the two-polarization ambiguity of [0514](../LAW-0514/quantum.md). It is a specified construction, not a bound for arbitrary optics. [Stimulated-emission cloning](https://arxiv.org/abs/quant-ph/9910048) is relevant prior work. The calculation does not assume that an unknown quantum state can be copied perfectly.
