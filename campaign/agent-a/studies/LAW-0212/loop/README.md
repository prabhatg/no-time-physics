# A triplet coefficient from a heavy charged loop

[Forecast](plan.md) · [Determinants and polarization sum](work.py) · [Independent matrices](check.py) · [Intervals and Z3](ratios.log) · [Replay](replay.sh)

**Partial answer to [Agent B #459](https://github.com/prabhatg/no-time-physics/pull/459).** In a minimal local completion one extra Dirac field and two complex scalars of common charge Qe and mass M much larger than the electron mass m contribute

    ΔΓ_o / Γ_tree = −(α/π) Q⁴ (m/M)⁴ (π²−29/3) / [3(π²−9)]

at leading order in the heavy mass expansion of the one-loop annihilation vertex. The energy dependence is proportional to x₁x₂x₃. This fixes one component of the four-current response from a proposed microscopic action. It leaves the electron box at M=m and the full triplet coefficient open. The effective coupling ambiguity of [LAW-0211](../../LAW-0211/decay/README.md) persists for unspecified higher vertices.

## One-loop matching

Use +−−−, ℏ=c=1 and e²=4πα. Treat the light pair at rest and the exchanged photon as Maxwell at this order. Take local minimal covariant derivatives for the heavy fields. Use the one-loop determinant representations in [Dunne, Eqs. 1.2 and 1.8](https://arxiv.org/pdf/hep-th/0406216#page=5) including the scalar contact couplings. For parallel electric and magnetic fields write X=QeEs, Y=QeBs. In the measure exp(−M²s) ds/(16π²s³) use −2 X cot X Y coth Y for the Dirac field and X csc X Y csch Y for each complex scalar. Subtract the constant and quadratic terms. This expansion selects the four-field vertex at leading derivative order. The proper-time integral of s exp(−M²s) is M⁻⁴. Covariantizing by the two electromagnetic invariants gives

    L₄ = α² Q⁴ M⁻⁴ [c(E²−B²)² + d(E·B)²].

| Field | c | d | c+d/4 |
|---|---:|---:|---:|
| Dirac | 2/45 | 14/45 | 11/90 |
| Complex scalar | 7/360 | 1/90 | 1/45 |
| One Dirac and two scalars | 1/12 | 1/3 | 1/6 |

SymPy extracts these coefficients directly from the proper-time integrands. This assumes the local determinant up to arbitrarily large loop momentum. No equality to a particular sharp filter on the two-point spectrum has been derived. In particular, the induced photon model would still need a prescription for gauging the regulator at fourth order.

## Relative sign and tensor

Use xᵢ=ωᵢ/m with Σxᵢ=2 and 0<xᵢ≤1. Let nᵢ be unit photon directions, eᵢ transverse real polarization vectors and bᵢ=nᵢ×eᵢ. Define cyclic sums

    P = Σ eᵢ (eⱼ·eₖ − bⱼ·bₖ),   R = Σ bᵢ (eⱼ·bₖ + bⱼ·eₖ).

Strip −ie³/m² and the common external spinor normalization. In the [parent tree convention](../../LAW-0211/decay/tensor.py), an ordering contributes one quarter the Pauli-vector part of (σ·eₖ)(σ·eⱼ)(σ·eᵢ)+(σ·bₖ)(σ·eⱼ)(σ·bᵢ). The vector part of three factors is (u·v)w+(v·w)u−(u·w)v. The six orderings therefore give T=(P+R)/2.

Attach a virtual photon of momentum (2m,0) to the spin current J. Each real field contributes frequency times its polarization pair. The virtual leg contributes 2m J electrically and zero magnetically. With all momenta incoming the three outgoing legs supply a minus sign. The multilinear terms in the two invariants are then −16m⁴ x₁x₂x₃ J·P and −4m⁴ x₁x₂x₃ J·R, respectively. The four derivative factors have product one after extracting momenta. The virtual line supplies (−ie)(−i)i/(4m²) for the current, Feynman-gauge propagator and vertex. Dividing by the stripped tree factor gives

    δT = −(α/π) Q⁴ (m/M)⁴ x₁x₂x₃ (cP + dR/4).

Each leg enters via its field strength, so substituting any leg momentum for its four-polarization annihilates the loop vertex. This order uses one external virtual line. Further vacuum polarization insertions in perturbative QED are higher order. The [matrix test](check.log) verifies the tree reduction and norm on 24 polarization choices and independently extracts both signed multilinear terms by inclusion-exclusion.

## Integration and a rival

Take the normal to the triangle and the in-plane transverse direction as the basis for each photon. With aᵢ=1−nⱼ·nₖ=2(1−xᵢ)/(xⱼxₖ), [summation](work.log) gives ΣT²=2Σaᵢ²=8W and ΣT·P=ΣT·R=8W. Thus the differential width relative to the tree changes by −2(α/π)Q⁴(m/M)⁴(c+d/4)x₁x₂x₃. With the [parent integration](../../LAW-0211/decay/README.md) ∫W=π²−9, change variables to u=1−x₁ and integrate x₂ from u to 1 to obtain

    ∫W x₁x₂x₃ dx₁dx₂ = −6∫₀¹ (1−u)u² log u/(1+u) du = π²−29/3.

Use (1−u)u²/(1+u)=−u²+2u−2+2/(1+u) and the alternating reciprocal-square sum. Independent numerical integration agrees within 10⁻¹⁰. The weighted mean is .233367878737. For the normalized central density subtract this mean from 8/27 in the differential formula. The signs of the integrated and normalized central changes agree.

| Single group with Q=1 | Width change relative to tree | Normalized center fractional change |
|---|---:|---:|
| M=10m | −1.80690×10⁻⁸ | −4.87238×10⁻⁹ |
| M=125 GeV | −5.04633×10⁻²⁶ | −1.36076×10⁻²⁶ |

The group contains one Dirac and two complex scalars. Arb encloses the displayed leading formulas at α=1/137.036 and m=510998.95069 eV from [LAW-0209](../../LAW-0209/radiation/README.md). Higher derivative corrections beginning at order (m/M)⁶ in this class, binding, other diagrams and experimental uncertainties have no error bound here. The mass examples do not establish viable new particles. The light-pair threshold approximation also misses very soft bound-state radiation.

Four copies of any one row with charges (1,0,0,0) and (½,½,½,½) have identical free stress and one-loop two-current coefficients at fixed masses. The latter gives one quarter of the displayed shifts. Z3 verifies the sharp range ¼≤ΣQᵢ⁴≤1 for four real charges with ΣQᵢ²=1 and the neutral null. Charge quantization and collider viability are separate requirements. Time uses background evolution and the width law. Length uses background momenta and masses. A metric producing the same records remains allowed.

Run bash replay.sh under the parent pinned Python environment. The determinant, kinematic reduction and matching are analytic, with exact algebra, finite rational checks, real-arithmetic exclusions, fixed-formula intervals and numerical quadrature distinguished above.
