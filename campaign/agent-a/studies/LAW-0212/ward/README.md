# Does fourth-order matching select a unique physical amplitude?

[Forecast](plan.md) · [Dirac extension](spin-plan.md) · [Lean](Ward.lean) · [Virtual test](virtual.log) · [Two-photon cut](cut.log) · [Replay](replay.sh)

**Independent internal physical audit.** The [previous instantaneous spin kernels](../../LAW-0211/spin/README.md) give elastic tree data. In the relativistic model below, two photon orderings and both frequency poles restore current conservation on each line. Tree data, the Ward identities and a mixed-order subtraction still allow different absorptive amplitudes. The extra freedom here is a physical polarizability. It does not invalidate unitary equivalence when all induced vertices are kept in a specified theory.

## The connected mixed coefficient

Use two distinguishable fields of mass m=1 with separately tagged charges e_A and e_B coupled by ∂+ie_i P to the same projected vector line. Test either Dirac or complex scalar kinetic terms. The line is held fixed, with a unit massless residue. Work in flat (+−−−) spacetime with ℏ=c=1, on-shell masses and residues. Select the e_A²e_B² coefficient of AB elastic scattering. In particular ordinary one-line vertex, self-energy and polarization corrections times a single exchange carry different charge monomials. Isolated mass shifts and tadpoles are subtracted. This distinction would be lost in a calculation treating all contributions as one power of a single charge.

Strip −i e_i² from the two-photon leg with external p and f=p+k+l, photons k and l both absorbed. Write S(r)=(slash r−1)⁻¹, d(r)=r²−1 with Feynman boundary conditions. The amplitudes from the minimal kinetic terms are

    T_D^{μν} = ū(f)[γ^ν S(p+k) γ^μ + γ^μ S(p+l) γ^ν]u(p)
    T_S^{μν} = (2p+k)^μ (2p+2k+l)^ν/d(p+k)
              + (2p+2l+k)^μ (2p+l)^ν/d(p+l) − 2g^{μν}.

Contract T_A(k,l) and T_B(−k,−l) through two photon lines and integrate d⁴k/(2π)⁴ with factor 1/2, l=f−p−k. Interchanging k and l removes the double count. The terms include the box and crossed box, both scalar triangles and the double seagull when appropriate. A common dimensionally regulated integral retains both orderings and full frequency dependence. The cancellation is pointwise before integration. The massless exchange's infrared limit still needs an inclusive prescription for an elastic observable. No value for the entire regulated real part is inferred here.

Contract k_μ into the first Dirac term. The free Dirac equation replaces slash k on the right by S(p+k)⁻¹. In the second term the left equation gives −S(p+l)⁻¹. The surviving vertices cancel. For scalars, the two contractions yield (2p+2k+l)^ν−(2p+l)^ν, canceled by the seagull. Exchange k and l for the second identity. Longitudinal propagator terms disappear independently of the scalar spectral coefficient. [PhotonPair.dirac, scalar and twoPoles](Ward.lean) prove the algebra after the on-shell substitutions and the scalar partial fraction. The corresponding Dirac residues multiply each scalar pole by slash r+1 evaluated at r⁰=±√(1+|r⃗|²).

### Virtual attack

At the [specified spacelike point](plan.md), t=−9/4 and k²=l²=−73/72. The [exact script](virtual.py) sums squared absolute components of both Ward residuals over the displayed Cartesian and spin bases. These norms diagnose zero and have no invariant magnitude. It also compares the two-line numerator for Landau and Feynman choices g−qq/q² and g, stripping both common propagator functions. The reverse leg uses the conjugate matrix element with interchanged external states and reversed photon ordering. Spinors here have unit upper component.

| Retained | Scalar residual² | Dirac residual² | Scalar numerator change | Dirac spin 00 change |
|---|---:|---:|---:|---:|
| Full | 0 | 0 | 0 | 0 |
| Positive poles only | 8/9 | 656/225 | 4928/5329 | −2048/1825 |
| One ordering | 419/36 | 544/81 | 40226/5329 | 78848/47961 |
| Omit scalar seagull | 89/9 | 0 | −42376/5329 | 0 |

Z3 finds the scalar coefficient 2 unique in the full pole sum and excludes any constant multiplying g that repairs the positive-only or one-order tensors at this point. This does not exclude nonlocal induced interactions in a projected Hamiltonian. In particular, losing a pole in the unrepaired Compton tensor is a different operation from using the positive pair as an intermediate space with exact matching.

## A rival invisible to the subtraction

Allow the local term

    ΔL = (λ e_A²/4) [(1−□) J_A] F_{μν} F^{μν},
    J_A = φ_A* φ_A or ψ̄_A ψ_A.

Mass units are implicit. Restore 1−□/m² and divide the operator by m² or m³ respectively. Two photon derivatives give precisely the extra tensor

    λ(t+1)[(k·l)g^{μν}−l^μ k^ν] × (1 or ūu).

It is transverse on both indices and absent at one-photon tree level. With fixed regulator, the full change of the mixed integrand vanishes at t=−1 for every energy. Local UV subtractions of its change can retain that factor, with other finite contacts fixed equally. Thus this is an existence example with common subtraction, including any shared soft convention. For another subtraction t₀ the polynomial can be translated. No claim of ultraviolet completeness or natural size is made for λ. The Dirac and scalar choices are separate EFT examples.

## A physical fourth-order discriminator

Cross to A anti-A → B anti-B at aligned pair axes. Resolve only the two massless photons in the unitarity sum. Other spectral modes can contribute elsewhere or concurrently. For t=4E², P=√(E²−1), β=P/E, choose incoming photon directions ±n and x=n_z. The crossed momenta on each line are p=(−E,0,0,P), f=(E,0,0,P). Take linear polarizations in and perpendicular to the beam-photon plane. Project the Dirac spin matrix with trace(σ_z T)/√2, with u(f) and v(−p) normalized to norm²=2E as in [cut.py](cut.py). This is one prepared spin combination. It is distinct from the elastic singlet projection. Axial rotations leave the projected contraction invariant.

Write D=1−β²x², a=1/E² and c=−λ t(t+1)/2. In this basis the minimal diagonal polarization amplitudes and additive changes on A are

    scalar   (2−4β²(1−x²)/D, 2)                + c (1,1)
    Dirac    −2√2 P a (2−x², x²)/D             − 2√2 P c (1,1).

Off-diagonal components vanish. Define C as the angular mean of the polarization sum T_A T_B*, with charges removed. With relativistic state normalization, the two-body phase space integrates to 1/(8π) and the photons are identical. Thus the γγ contribution to 2 Im M_AB is e_A² e_B² C/(16π) for these reciprocal real projected amplitudes. The same sum with both legs A gives the polarized annihilation strength before flux and phase space. This resolved cut is finite at the stated masses. Purely local elastic subtraction polynomials cannot remove its discontinuity.

Let I=atanh(β)/β, the angular mean of 1/D. The mean of 1/D² is (I+1/a)/2. The scalar mixed change is 4caI and the Dirac change is 16cP²aI. [Exact spin algebra, primitive checks and Arb intervals](cut.py) give the following numbers for λ=0.01. The last column is the rival's A-only square.

| Species | t | Minimal C | Rival C | Rival A square |
|---|---:|---:|---:|---:|
| Scalar | 6.25 | 5.075796 | 4.405754 | 3.838373 |
| Scalar | 9 | 4.413955 | 3.380974 | 2.752992 |
| Dirac | 6.25 | 7.224609 | 5.717014 | 4.671394 |
| Dirac | 9 | 9.580534 | 4.415627 | 3.300720 |

The corresponding leading exclusive annihilation cross section has incoming flux 2tβ, so m²σ/e_A⁴ = C_AA/(32π t β) for dimensionless t. The prepared Dirac cross section drops to **64.6595%** of minimal at 6.25 and **34.4524%** at 9. Scalar ratios are **75.6211%** and **62.3702%**. These are candidate tests of the added operator. They assume resolved asymptotic photons and coherent spin preparation. Without the latter, an unpolarized measurement needs a different projection.

[PhotonPair.transverse, trace, mixed and lift](Ward.lean) cover the scalar contraction and polarization-sum algebra. SymPy checks the exact tensor projection using rational angle and rapidity variables. Arb bounds the resulting expressions at 170 bits, including positivity and the strict two-channel Gram inequality for the rival. λ=0 reproduces the null. The cut relation and diagram expansion are analytical. These tests supply neither a moving pole nor an experimental measurement. They require metric duration and length, prescribed spin axes and externally normalized asymptotic states. A fundamental metric rival remains allowed.

Run `bash replay.sh` with the parent Python dependencies and Lean 4.19.0 Mathlib environment. The plans were hashed before scoring. The two-line gauge comparison is an exploratory extension of the virtual Ward test. Early evaluator debugging corrected a symbolic Boolean multiplier and combined denominators before polynomial cancellation.
