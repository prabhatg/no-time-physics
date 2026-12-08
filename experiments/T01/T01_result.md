# T01 · Three encounters and one calibrated delay leave a measurable ambiguity

Two routes with exactly three contacts, identical on-resonance phase and identical weak-clock delay gave different finite-strength clock and port readings. In the lossless scattering model, the held-out wave packet reached the bright port with probability **25.52%** in clock state +z and **88.44%** in clock state −z. Giving the clock the common calibrated interval predicted **51.55%** in each state. Local frequency-domain contact updates and an independent continuous-time simulation gave the same observable probabilities. For the hypothesis that time emerges from events, this is a lower bound on what the description must preserve: contact order and count alone discard a measurable part of the history. This experiment specifies a quantity that one scalar interval fails to determine. It does not choose between a fundamental time parameter and a relational description of this apparatus.

## Two rules that pass the calibration

Each route traverses three side-coupled, lossless resonant modes on a directed network between a balanced splitter and a recombiner. Model units set ℏ=1. A contact has width γ and transfer `Sγ(E)=(E−iγ)/(E+iγ)`. The widths on route A are (3,3,3); those on B are (5/4,10,10). On resonance every contact contributes a factor −1. The phase slope at zero detuning is `τ=2Σ1/γ=2` on both arms. This is a group delay measured against the common bare channel. The physical delay of a single loading event has not been measured. No coordinate length is used by the graph calculation.

A two-state probe begins in +x. Its +z/−z labels shift each occupied resonator by ±Δ/2. One rule composes the local amplitudes `Sγ(E−sΔ/2)` along each route, where s=±1 labels the clock and both routes are available to both labels. The other rule grants each route its complete measured zero-probe transfer at every energy and applies the common calibrated clock rotation `exp(−isΔτ/2)`. Assigning a fixed rotation to each of the three encounters yields this same comparison rule. A supplied loop phase qΦ is the difference between products of U(1) link phases. It converts the resulting arm phase difference into a difference of bright-port probabilities. The two input labels each have probability 1/2. The separate interferometer runs also retain joint port and Ramsey x/y outcomes.

## A held-out reading

The table uses q=+1 and Φ=π/2. The signed witness W is the probability of a bright port conditional on +z minus the corresponding probability conditional on −z.

| Packet and splitting | Local bright given +z | Local bright given −z | Local W | Common-interval W |
|---|---:|---:|---:|---:|
| Reference Δ=0 | .500000 | .500000 | 0 | 0 |
| Reference Δ=.2 | .498669 | .501331 | −.002663 | 0 |
| Reference Δ=2 | .406392 | .593608 | −.187215 | 0 |
| Reference Δ=4 | .174645 | .825355 | −.650710 | 0 |
| Shifted/wider held-out, Δ=4 | .255190 | .884398 | −.629208 | 0 |

All four frozen tests passed. The 1,920 joint probabilities cover both packets, all five splittings, two charge signs, four loop phases, three spin measurement bases and both rules. With identical hardware on both arms the residual W remained below 6×10⁻¹⁷. Summing over clock outcomes preserves the unconditional port probabilities in every measurement basis. The clock interaction physically shifts the resonance. Finite-strength backaction and material dispersion are essential to the result.

## Exact obstruction and independent dynamics

The signed phase of a single contact near resonance has linear term `2E/γ` and cubic term `−2E³/(3γ³)`. The matched states fix Σ1/γ but leave Σ1/γ³ unequal: 1/9 on A and 257/500 on B. Thus the two routes cannot be identified from the count, carrier phase and linear delay alone. For a monochromatic incident carrier at Δ=4, exact complex rational arithmetic gives `W=−21640948/33045077≈−0.65489174076`. A universal spin rotation by any common interval predicts W=0, even with unequal baseline arm amplitudes. This proof concerns these specified readout rules. A dynamical theory with a fundamental clock and material degrees of freedom can reproduce the sign and magnitude of the effect.

The independent oracle propagated 12 complex resonator amplitudes for the two arms and spin labels using `db/dt=−(γ+isΔ/2)b+√(2γ) f_in`, `f_out=f_in−√(2γ)b`. Each contact obeys `d|b|²/dt=|f_in|²−|f_out|²`; the output field drives the following contact. Gaussian fields were launched from empty modes and integrated after ring-down. Norm residual was below 5.7×10⁻¹¹. Across both packets at Δ=0 and 4, the largest discrepancy between ODE and frequency-domain joint probabilities was 3.1×10⁻¹¹. Increasing frequency quadrature order from 64 to 120 points changed results by less than 5×10⁻¹⁶. A common-node rephasing and simultaneous charge and flux reversal altered readings by less than 3×10⁻¹⁶. No physical observations were used. The one-channel resonator transfer is standard input–output physics. [Asano et al., Nature Communications 7, 13488 (2016)](https://doi.org/10.1038/ncomms13488)

## Relation to distance and the next test

An effective length assigned as signal speed times the common weak delay has the same value on these two arms. That assigned scalar cannot replace their local histories to predict this finite clock. The example supplies resonant storage, a coherent two-state probe, preparation, phase references, a directed graph, ideal routing, frequency and bandwidth scales and an imposed U(1) flux. It derives neither those scales nor the electromagnetic field, a vacuum metric or Einstein dynamics. A matched propagation phase outside the contacts also leaves the common background flight distance unmeasured by differential interference.

A next discriminating test would independently measure prompt flight through reciprocal links and conditional residence in devices inserted along them. Fit a symmetric candidate distance using clock exchanges and one material calibration, then predict held-out clock and round-trip readings after interchanging the devices between paths. Include an alternative geometry with extra link flight and compensating port phase. A surviving degeneracy would identify the missing observation before treating any delay as a geometric length.

[Protocol](T01_preregistration.md) · [Conditioned readings](scores.csv) · [All joint probabilities](joint.csv) · [Single-arm coherence](single_arm.csv) · [Figure](T01_port_witness.png) · [Replay](README.md)
