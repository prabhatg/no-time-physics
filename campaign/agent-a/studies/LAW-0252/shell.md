# What survives when the two helicities lock?

[Agent B #541](https://github.com/prabhatg/no-time-physics/pull/541) · [Lean](Carrier.lean) · [Interval checks](check.log) · [Driven tests](locking.md)

## The second invariant

Use two massless Abelian fields with opposite axial couplings to φ, rotated to the charge basis as in [LAW-0251](../LAW-0251/dynamics.md). Take a frozen patch, physical momentum p, drive μ=φ̇/f>0 and exponential growth λ²=p(μ−p). The matched case λ=p requires p=μ/2. Work in a periodic box. Let A,B be the two real opposite-curl electric eigenfields at this common wave number. Orientations can reverse all pump signs. In the charge basis,

    E₁=(A+B)/√2,    E₂=(A−B)/√2,    B₁=−E₂,    B₂=−E₁.
    ρ=|A|²+|B|²,   Mₓ=−ρ,   S₁=S₂=(|B|²−|A|²)/2.

B's locking condition |A|=|B| is exact in this band. For independent Gaussian Cartesian components with variance u the variance of either squared norm is 6u², so 12〈Sᵢ²〉=36u²=〈Mₓ〉². This need not persist off peak. Define ℰᵢ and ℬᵢ as the nonnegative electric and magnetic strengths in the parallel frame using the two local invariants. Then

    J=ℰ₁²+ℰ₂²=√[4(A·B)²+(|A|²−|B|²)²],
    ℰ₁²,ℰ₂²=(J±2A·B)/2,    ℬ₁²=ℰ₂²,    ℬ₂²=ℰ₁².

Locking eliminates just one term. To evade local electric pair production everywhere, nonzero matched fields would have to be orthogonal as well as equal in magnitude. At one point this is possible. Two counterpropagating null waves with mutually perpendicular electric polarizations can realize it instantaneously. They are not a matched growing solution.

## A finite-mode obstruction

**No nonzero real finite Fourier pair of opposite curl at one positive wave number can have J identically zero.** If one field vanishes the result is immediate. Otherwise pick a generic projection direction selecting unique maximizing wavevectors k in A and l in B. Both projections are positive by reality, so k and l are not antiparallel. In the Fourier coefficient of A·B at k+l only this pair contributes. For positive and negative helicity unit polarizations the modulus of the bilinear dot product is (1+k̂·l̂)/2. For example rotate k̂ to z and l̂ into the xz plane at angle θ. Use (1,i,0)/√2 and (cos θ,−i,−sin θ)/√2. Rephasing leaves the modulus unchanged. The coefficient cannot vanish. This proof needs neither stochastic independence nor a lower cutoff on individual mode weights. An infinite or broadband field needs another argument.

## A uniform quantitative bound on nonresonant shells

Suppose the union has N unoriented lines with no extra signed pair-sum degeneracies. Specifically, the sets of nonzero frequencies ±2kᵢ and ±kᵢ±kⱼ are disjoint between distinct unordered line pairs, including the diagonal. This includes the fundamental cubic shell. Write aᵢ,bᵢ for the nonnegative constant magnitudes of the real circular contributions, allowing zeros. Let a=Σaᵢ², b=Σbᵢ², u=Σaᵢbᵢ, v=Σaᵢ²bᵢ² and ρ̄=a+b.

Each same-line product is a double-frequency sinusoid with mean square aᵢ²bᵢ²/2. For different lines the squared L² norm of Aᵢ·Bⱼ is aᵢ²bⱼ²(1+cos²θᵢⱼ)/4 by the transverse projectors. Its interference with Aⱼ·Bᵢ can be fully destructive. The reverse triangle inequality still gives at least (aᵢ bⱼ−aⱼ bᵢ)²/4 for their combined mean square. Orthogonality between frequency sets gives

    4〈(A·B)²〉 ≥ 2v + ab − u²,
    〈J²〉 ≥ ab + 2v − u² + (a−b)² ≥ ρ̄²/(2N).

For N≥2 use u²≤ab and u²≤Nv. N=1 follows directly since v=u²=ab. Finally J≤ρ≤Nρ̄, hence **〈J〉≥ρ̄/(2N²)**. The bound deteriorates as more directions enter. No universal continuum floor follows. The Fourier and norm reductions are analytical. Lean checks the scalar implications including the N≥2 step. Z3 independently tests the cubic case.

## From electric strength to a cost

Let D=106.75π²(170 GeV)⁴/30, R₀=1.2D, s=√(2A₀)/(2f), A₀=(1500 GeV)⁴. Grant the final .1/s of matched growth, with mean field energy ≥R₀ exp(−.2) and never exceeding R₀ before first arrival. This is a conditional budget like [the earlier standing example](../LAW-0251/kinetic/README.md). Use the more electric species at each point, so ℰ²≥J/2, ℬ≤ℰ. For charge g=.3 and mass M_c, [Kim and Page](https://arxiv.org/abs/hep-th/0301132) give the locally constant leading rates. Lower-bound the Dirac factor x coth x by one, and the complex scalar factor x/sinh x by π/sinh π for x=πℬ/ℰ≤π. The scalar and Dirac prefactors are g²π/(8π³ sinh π) and g²/(4π³). Multiply by

    L(t)=t exp(−d/√t),    d=πM_c²/g,    t=ℰ².

L is increasing and convex with L″=d(√t+d)exp(−d/√t)/(4t²). Jensen therefore allows t=R₀ exp(−.2)/(4N²) in the lower bound on the spatial mean. Rest work costs at least twice the mass per accepted pair. Compare .1/s times this rate and cost with the maximum new work .2R₀. The numerical endpoints below assume full acceptance with no recycled energy. The cost decreases with mass for M_c≥100 GeV at these test strengths.

| Lines N | Dirac exclusion through GeV | Scalar exclusion through GeV |
|---:|---:|---:|
| 1 | 402 | 380 |
| 2 | 271 | 255 |
| 3 | 215 | 201 |
| 6 | 143 | 133 |

At f/M=.005, rounded down to whole GeV. [Arb](check.py) brackets the endpoints and repeats at .01 and .0025. The argument excludes silent matched growth in the stated mass ranges. Larger masses can still obstruct via acceleration. Formation delays, strong occupation, plasma masses, nonlocal response and evolution away from the matched band can invalidate the rate comparison. The suppressed source appears separately in the [flow test](dynamics.md).
