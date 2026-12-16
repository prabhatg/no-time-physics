# A mobile bound state without an attractive auxiliary

[Forecast](plan.md) · [Phase test](phase.md) · [Lean](Hyper.lean) · [SMT](guards.py) · [Leading energies](work.log) · [Support](phase.log)

**Certified conditional result.** In a leading weak-coupling two-body projection of the [same action](README.md) with two equal-mass flavors, the charged kinetic energy and the moving exchange kernel have exactly the same anisotropy. Their combination predicts a rest deficit α² and moving deficit α²/γ. A velocity-independent attraction calibrated to the same rest deficit gives a moving deficit at least 2.4 times as large at P=2. Here α=e²/(4π). This tests a mechanism for a shallow mobile pole. It cannot calibrate the much deeper deficits .01 and .50 at the supplied strengths.

## Reduction

Take q₁ and q̃₂ of opposite electric charge, masses 1, zero expectation for φ, unbroken flavor symmetry. Their distinct flavor tags forbid annihilation to flavor singlets. A current in the adjoint flavor channel can probe the pair. The common dynamical U(1) mediates attraction and its singlet current need not contain this adjoint pole. This example does not produce a charged-current spectral partner of the type tested in [the source calculation](source.md).

Work at fixed total P in direction 3. Write γ²=1+P²/4, v=P/(2γ). Assume small relative momentum p of order α. The expansion of the two on-shell energies about P/2 gives

    T=2γ + (p⊥²+p₃²/γ²)/γ + O(p⁴).

For transfer k retain k₀=vk₃ to leading order. The field denominator in either exchange is k⊥²+k₃²/γ². In time-ordered form the two denominators sum to the covariant result via

    [1/(|k|−k₀)+1/(|k|+k₀)]/(2|k|)=1/(|k|²−k₀²).

The comoving normalized charge currents give 1−v² multiplying the attractive electric exchange. For canonical real scalar σ, the squared mass is |1+e(σ+iπₛ)|². The σ vertex is 2e and external-state normalization divides each vertex by 2γ. Scalar exchange is attractive with the same magnitude. The orthogonal scalar has no linear scalar-density vertex. The result is

    V(k)=−2 e²/[γ²(k⊥²+k₃²/γ²)].

For equal-sign charges the vector repulsion instead cancels scalar attraction at this order. The projection keeps the leading long-range kernel. Photino exchange has a soft momentum in the numerator and local quartics have no massless denominator. Their effects on the actual spectrum, higher-order retardation, transverse radiation, dynamical dressing and errors near finite coupling are not bounded here. Relativistic recoil at fixed P is present in T and in k₀. This weak-coupling projection differs from the finite-copy nonperturbative problem.

On changing variables k₃=γk₃′, the measure adds γ and the relative coordinate becomes r′=(r⊥,γr₃). In these coordinates

    H−2γ = [−∇′²−2α/|r′|]/γ.

Completing the square ∫|∇ψ+α r̂ψ|² uses div r̂=2/r and subtracts α² from the minimum energy. Equality holds for (α³/π)¹ᐟ² exp(−αr). The coefficient of a local pair reading therefore includes a small overlap |ψ(0)|²=α³/π before matching to a physical detector. For the rival potential −2α/|r| in the original coordinates with the same kinetic energy, the isotropic exponential of inverse radius k has energy b k²−2αk, b=(2+γ⁻²)/(3γ). Minimizing gives a deficit at least α²/b, or 3γ⁴/(2γ²+1) times the moving prediction. This is a trial bound, independent of exact diagonalization. [Lean](Hyper.lean) checks the cleared algebra. [Z3](guards.py) checks the signs and the lower ratio for P≥1.

## Quantitative controls

For each coupling compare the projected moving deficit to the kinematic reference √(4+P²)−√((2−α²)²+P²). The near-unity score at weak coupling concerns the leading projection only. The reference retains higher powers of the same approximate rest energy.

| e² | α² | Local density | P=1 score | P=2 score | P=3 score |
|---|---:|---:|---:|---:|---:|
|1/8|.00009895|3.13×10⁻⁷|1.000005|1.000012|1.000017|
|1/4|.00039579|2.51×10⁻⁶|1.000020|1.000049|1.000069|

[Arb](work.py) uses lower ticks of 10⁻¹². The rest rows give inverse e², α, deficit, mass and local density. Moving rows give inverse e², P, leading gap, reference, score and rival lower score. In a cube of side 32π the localization proxy αℓ is just 1 or 2, so neither passes. At 512π it is 16 or 32.

**Separate finite-support check.** Confine the relative wavefunction with Dirichlet walls at side 512π. Keep the same infinite-volume exchange. The transformed box contains a ball of scaled radius R=αℓ/2. Multiply the normalized infinite ground state by one up to scaled radius R−1, then ramp linearly to zero at R. The discarded probability is at most T=exp(−2j)(1+2j+2j²), j=R−1. The completed-square excess costs at most α² T/(1−T) in rest units. The same fractional bound works after the boost. [Intervals](phase.log) use these two-sided bounds on both rest and moving energies. All six score enclosures lie inside [.9999,1.00012]. The support row gives the upper-loss formula rounded down in 10⁻¹² ticks, followed by lower and upper score ticks. Wall images of the exchanged fields, torus Gauss laws and changes to single-charge self-energies are excluded. The test is a variational support control.

## A rival that preserves the diagonal readings

With complex central masses m₁,m₂ of modulus 1, their two real scalar gradients have dot product e² cos θ, θ the relative phase. Replace 2α by α(1+cos θ) in the potential. The projected rest deficit ranges from zero to α². The total central charge for q₁ and q̃₂ is m₁−m₂ in conventions where a BPS particle has mass |Z|. The usual rigid supersymmetry inequality requires a mass at least √(2−2 cos θ). At opposite phases the lower bound is exactly the separated edge 2. Under these charge and threshold assumptions even a nonperturbative state of those charges cannot bind below the edge. At equal phases the bound is zero, so the actual mass is unprotected. See [Seiberg and Witten §5](https://arxiv.org/abs/hep-th/9408099) on the flavor term in the central charge. For historical context on supersymmetric bound states see [N=1 and N=2 supersymmetric positronium](https://inspirehep.net/literature/213960).

A four-flavor permutation control strengthens the calibration. Take masses (+1,+1,−1,−1) and diagonal background generator diag(1,−1,−1,1)/2. Interchange flavors 2 and 3 while keeping the pair readout labeled 1 and 2. This preserves every reading blind to this permutation, including the gauged current, diagonal source and metric stress, by relabeling integration variables. The prepared pair now has opposite mass phases. [Exact enumeration](phase.py) finds both the allowed leading attraction and the BPS exclusion under that calibration. The off-diagonal current is no longer a conserved generator after the swap. A source resolving that channel or a measurement of the relative scalar couplings breaks the ambiguity. Preparing a tagged pair is itself an additional resource. All tests use supplied Hamiltonian time and spatial distances. A fundamental metric remains compatible.
