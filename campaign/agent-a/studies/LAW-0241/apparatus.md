# A finite experiment with an explicit reset bill

[Transfer and preparation](echo/README.md) · [Classical and coherent information](reset/README.md) · [Readiness and tick entropy](clock/README.md) · [Ledger calculation](cycle.py) · [Output](cycle.log)

## What can run autonomously?

Use a cursor and internal registers. At the ports H₀ includes the excitation energy Q/2 for the echo, the battery, reset spins and degenerate registers. Binding is switched off there. On the line use

    H_lab = H₀ − J Σⱼ rⱼ (|j+1⟩⟨j| ⊗ Uⱼ + h.c.).

Each U commutes with H₀, including the energy weight when necessary. Changing basis at each site by the product of all previous gates removes the gates from the hopping problem. A completed forward traversal applies the desired product and retreat applies the inverse. This is autonomous propagation for an incident packet. It requires manufactured links, a packet and blank registers. It neither proves that a fixed always-on binding implements the gates nor prepares the incoming packet from equilibrium.

Use the three-level reference of the echo, with total Q=2. Its initial energy resource and the reset gates are detailed in the linked calculation. In this fixed sector a signal is made and read relative to the same device. The relative phase θ remains a supplied signal. The calibrated sign probability is (1+Re γ sin θ)/2 with Re γ≈.30524. A faithful classical pointer after transfer has a conditional residual state. Exact reversal of the other registers with that pointer kept requires sink dimension at least 2ᴺ for N independent nontrivial signs. At δ=π/3 the sink costs .754785 bits per use conditional on the observed bit. An alternative coherent decoder matches the sign law with only one blank, and fails a perpendicular input. Neither construction resets an independently supplied [absolute phase reference](reference.md).

## Transmission, rejection and erasure

For one bond r surrounded by ideal infinite leads, match left incidence plus reflection to transmission at the two endpoints. The ratio of outgoing to incoming flux at wave number k is

    T(k)=4r² sin²k / [(1−r²)²+4r² sin²k].

The evaluator also solves the two complex equations directly. At r=.92 the uniform band [π/3,2π/3] averages .992375, passing .99. The slow [π/12,π/6] band averages .949817, failing. Reflections exchange 2k of quasi-momentum in the chosen zone with the support, mean .0239545 in the first band. Physical recoil needs a lattice scale and mobile support. A reflected path returns its gates to identity. At asymptotic read under the no-return lead assumption there are zero revoked and zero pending outputs. Reading a site early or closing a finite path invalidates that assertion. The independent clock analysis tests that failure.

Let m be an old fair memory bit of zero gap, b an independent Gibbs spin of gap G=T_b ln999 and j the weight height in units G. Perform

    (m,b,j) ↦ (b,m,j+b−m).

This permutation conserves energy. Complete unmatched endpoint states by identity. A weight starting at 256 in 0…512 supports any 256 collisions. The spin now carries the old bit. Reset error .001 costs mean work 3.44647 T_b per use, versus the ideal reversible free-energy change (.693147−.007907)T_b. The weight can become correlated with the outputs. Reconditioning it, returning used spins to the bath and maintaining the source are additional work or entropy flows. An archival copy still consumes storage.

As a concrete finite test, take the one-blank coherent decoder, random independent signs ±π/3 and independent reset spins. Route a dirty blank away using an **extra** initially clear flag register. This flag and the rejected slots require downstream storage. A check without a flag cannot certify a clean blank. With one launch per provisioned clean slot, no retries and eventual readout, the unconditional probabilities per scheduled slot are

| Correct | Wrong | Reflected | No blank |
|---:|---:|---:|---:|
| .62672544 | .36465721 | .00761734 | .00100000 |

For 256 separately provisioned slots, probability all clean .77404, all clean and transmitted .10909, all correct 1.13×10⁻⁵². This is a resource account for separated launches or separate leads. No overlap, relaunch policy, finite-time isolation or free reset of the flag is inferred. A faithful transfer must also provision the sink. A finite unitary system cannot continually store independent fair outputs in the same finite memory. The finite test closes the internal gates conditionally and spends external resources. An isolated steady detector remains open.

## Common stress and information

Use the [parent action](../LAW-0239/action.md) with matter metric γ=A²g, A=exp[−σ/(√6 M)]. In a small slowly varying patch couple the localized lab through the worldline energy e=A(m_D+H_lab) in Einstein proper time. Include a rest offset making total energies positive. For comoving nonrelativistic apparatuses with conserved number density n a point approximation gives stress n⟨e⟩ uᵃuᵇ and

    ρ̇_D+3Hρ_D = n⟨∂σ e⟩ σ̇ − J_out.

The scalar receives the opposite exchange, −n⟨∂σ e⟩ in its equation of motion. The emitted energy must appear in outgoing leads or radiation. Use the [finite donor calculation](gravity/README.md) for the corresponding homogeneous energy-transfer test. Surface supports, finite size, moving packets, gradients and bath pressure need their own stresses beyond this point limit. A common bare energy on fixed Q produces only a global phase. A differential path or interaction is needed to make θ respond to volume. A fitted drive is insufficient. No detector gain is inferred from the scalar action.

For independent fresh pairs and classical conditional decisions, score orthogonality preserves ΔI≤4DE in sums and in steady rates under the regularity conditions of the reset proof. E is pair energy gain. It excludes clock and reset heat. An unrestricted coherent register across n pairs needs the factor n and can approach it. For the thermal readiness example at 32 links, a .99 occupancy target costs 20.01767547 in units k_B T_b of potential drop. For the repeated biased ring with 20000 steps and 1% relative tick scatter the minimum entropy is 20000 ln3 k_B. Fisher information for affinity from signed steps is 1.875×10⁻⁵ per tick there, zero from bare completion tokens alone. These clock models are alternatives to the open lead. Their costs are model specific.
