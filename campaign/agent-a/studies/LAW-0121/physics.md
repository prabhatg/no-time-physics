# Energy, recoil, gravity and the cost of a record

## A conservation law at every collision

The program energy is (L−j)w above a spectator baseline. At a move j→k the cell changes energy by (k−j)w. On every stopped trajectory the sum is w times final progress. Successful paths transfer Lw, revoked paths zero. A partially completed attempt retains the remaining program energy. All local comparison gates preserve ladder plus signal energy by explicit occupation counting. The store reset bill depends on where a path ended. A supply of Lw for the program and Dε for the prepared reference plus signal is an independent input, as are carrier transport, sorting, initial alignment and a supply of blank memory.

For a tagged input b, define z_b=⟨v_b|Z|v_b⟩ on the two directions. For the real mirror pair z₀=−z₁=cos(2α), and z₀²+χ²=1. More generally the difference in expectation of a ±1 observable divided by two is bounded by the pure-state trace distance √(1−|χ|²). This follows by diagonalizing the difference of the two rank-one projectors in their span. It is a distinguishability bound with signed directions fixed independently.

## Asymptotic mechanical completion

The finite cell is an internal scattering space. To attach a mechanical interpretation, model each occupied channel as an asymptotic pair with a collimated null packet and a massive free partner in 3+1 Minkowski space, signature (−,+,+,+), c_light=1. Give σ the same momentum convention for incoming and outgoing legs. With w=6 and m=4, q=(w²−m²)/(2w)=5/3, e=w−q=13/3. Their four-momenta in the energy and x components are (q,σq) and (e,−σq). The program worldline at rest changes from mass M_base+(L−j)w to M_base+(L−k)w. The code uses M_base=20. The stationary program loses exactly the energy of an emitted pair or gains that of an absorbed pair. An occupied hold can scatter between the directions at fixed total four-momentum. The heavy impulse is opposite to the null impulse, so the program as a whole gets no net spatial kick.

The thermal direction table at fixed b and progress transition has entries τ_i |S_{k o,j i}|² for incoming i, outgoing o. On emission the signed mean null momentum is q z_b. On absorption the incoming mean is the same, giving a change −q z_b. On a hold, the occupied submatrix is symmetric and incoming thermal populations are equal. The mean change is zero even when individual momenta reverse. Thus on any successful progress history the conditional tagged mean null impulse is L q z_b, independent of the number of recrossings. For L=4 and χ=.6 it is ±16/3. A common exchange of the physical directions reverses it without altering the prediction probabilities.

Combining the first-passage contraction with the distinguishability inequality gives a test using two independent tagged momentum calibrations. If Δ is half the difference of the tagged mean null momentum transfers on completed trajectories, then

    |E[A B | success]| ≤ V (1 − (Δ/(L q))²)^(L/2).

The assumptions include the same real reciprocal emission and absorption vectors, thermal inputs and path-independent progress statistics. For a balanced signal the mean tagged impulses cancel when the tag is ignored. The A sign by itself does not predict the internal b. The B comparator can drive a separate signed actuator as in LAW-0120, but that is a different calibration. We do not substitute the A/B contrast for a measurement of b.

## Stress of the changing controller

For each straight asymptotic leg use T^{μν}=p^μ p^ν δ³(x−x_leg(t))/E between its vertices. Add the stationary program contribution T⁰⁰=M_j δ³(x) including its changing mass and any constant spectator masses. Distributional divergence is the sum of outgoing minus incoming four-momentum at each vertex. The energy change of the stationary segment is essential. Together with the incoming and outgoing cell legs it cancels exactly. This closure includes conditional emission and absorption. It does not supply the detailed stress of the prepared lead, internal constraint forces, focused wave packets, waveguide, comparator routing, reservoirs or readout. Converting carried internal modes into these free asymptotic legs needs a physical transducer and overlap at the source. There is no demonstration of a microscopic relativistic field theory here.

Supply retarded linearized Einstein dynamics with no incoming radiation, gravitational coupling G_N, and plus axis along projected motion. At sight cosine μ the normalized far-zone change r_obs Δh₊/(2G_N) is the outgoing minus incoming sum of F(E,p)=(1−μ²)p²/(E−μp). This is the linear memory expression from retarded propagation and TT projection, following [Favata, Sec. II](https://arxiv.org/pdf/1003.3486). The resting program has zero direct TT term. Define Hσ=F(q,σq)+F(e,−σq). Averaging over the same tagged thermal transition tables gives

    E[normalized change | j→k,b] = (k−j) [(H₊+H₋)/2 + z_b (H₊−H₋)/2].

This telescopes for permanent changes when selecting on progress only. The [conditional table](stress.csv) tests the incoming subtraction, both polarities and both orthogonal probe arms. Postselection on both quantum signs would require a new calculation. No physical waveform as a function of external time is inferred from these sums.

In a separate [absorption control](detector.csv), a stationary mass-3 receiver at distance 2 captures an outgoing null packet and recoils. Replace F(q,σq) by F(3+q,σq) after retarded delay 2(1−σμ). The invariant internal gain is √19−3, with the remainder in kinetic energy. At μ=.6 the two directions have initial plateaus 3 and 1.2 and late plateaus .818182 and .847059. Hence the contrast reverses. At μ=0 it vanishes. Distances and propagation speed are supplied. A compact material response with δT⁰⁰=∂ᵢ∂ⱼQⁱʲ, δT⁰ⁱ=−∂ⱼ∂ₜQⁱʲ and δTⁱʲ=∂ₜ²Qⁱʲ is identically conserved. It can alter finite-frequency radiation at unchanged total four-momentum. See [the earlier derivation](../LAW-0119/completion.md). Nonlinear gravity remains open.

## Thermal entropy, phase resources and memory

At finite β let the initially independent lead E be a product Gibbs state τ and the rest of the apparatus M include the progress flags, copy and battery. Pad unused contacts with identities. For unitary dynamics and Q the unconditioned mean energy gained by E,

    ΔS_M + β Q = I(M:E)_out + D(ρ_E,out || τ).

Use joint entropy conservation, the product input and log τ=−βH−log Z. For a nonthermal product input subtract D(ρ_E,in || τ) from the right. This is the finite-reservoir accounting in [Reeb and Wolf](https://arxiv.org/abs/1306.4352). It is not an equality for a selected successful trajectory. [One-contact checks](entropy.csv) include the endpoints and the infinite-temperature limit. At R=1/3 the thermal cell entropy is .95027 nats. A coherent occupied block with the same energy populations has .67301 nats and is a different resource. Its imaginary off-diagonal can change predicted interference at equal mean transported energy. A purification kept outside the apparatus does not change reduced predictions when inaccessible.

A sign record on a valid launch is fair. Erasing its degenerate classical bit in isolation at temperature T, without side information, costs at least k_B T log 2 in reversible isothermal accounting. A path log also stores launch, holds, reversals, hits and pending status. Its optimal joint erasure budget depends on the full record distribution and retained side information. A physical monitor, memory restoration and regeneration of coherent preparations are not paid for merely by exporting Lw. Finite contact survival is a useful record criterion, distinct from permanent microscopic irreversibility.
