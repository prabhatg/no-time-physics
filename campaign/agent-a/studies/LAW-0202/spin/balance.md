# Chirality, vacuum and color

[Vacuum forecast](vacuum.md) · [Exact control](flux.py) · [Results](flux.log) · [Anomalies](guards.log) · [Earlier wall](../../LAW-0201/chiral/README.md)

## What survives mass protection

At zero gauge field define d by D₀†D₀=dI in spin space. Then

    d=2+2(W−1)/R,     R²=1+2Σᵢ<ⱼuᵢuⱼ.
    Dμ†Dμ = [μ²+(1−μ²/4)d] I.

**Certified algebra.** The [SMT checks](guards.py) use R≥1, R²≥(W−1)² and R²≤1+W². Only W=0 can give d=0. At the fifteen additional corners d=4. One Dirac species remains. The first SMT attempt to bound d above omitted R²≥(W−1)² and admitted a spurious counterexample. The exact definition restores the missing premise. The pole near k=0 has both chiralities coupling with the same vector charge. At m=0 this probe protects a vectorlike fermion and removes free doublers. It does not decouple a charged mirror of an isolated Weyl representation. Nothing here reverses the [previous wall-coupling failure](../../LAW-0201/chiral/README.md).

**Certified charge arithmetic.** A single left-handed unit charge has nonzero cubic and mixed gravitational U(1) anomalies. The vectorlike pair has charges (+1,−1) in all-left-handed notation. In a local SU(3)×SU(2)×U(1) family of representations Q,uᶜ,dᶜ,L,eᶜ,νᶜ with integer charges (a,b,c,d,e,f), require the triplet cubic sum 2−1−1=0, color mixing 2a+b+c=0, weak mixing 3a+d=0, and the linear and cubic charge sums weighted by dimensions (6,3,3,2,1,1) to vanish. The SU(2) doublets count 3+1 must be even. Both charge assignments in [guards.log](guards.log), their mirrors and 1–4 copies pass. This limited anomaly panel does not give a nonperturbative chiral measure, select a global gauge group, include additional global anomalies of other groups or derive three families.

**Certified group factor, conditional physical extension.** Replace each Abelian link by a fundamental SU(3) transporter, with equal generator covariance. [Exact matrices](guards.py) give tr(TₐTᵦ)=δₐᵦ/2 and Σ TₐTₐ=4I/3. Thus the one-loop quark self-energy from the same free gauge propagator has q replaced by 4gₛ²/3. This is the leading color contraction only. The coupling, interacting field measure, confinement and nuclear spectrum are undetermined.

## Matched free count

**Certified inequalities under the determinant reduction.** On an even periodic lattice with 0<μ≤2, use one overlap Dirac field and two canonical complex scalar fields of the same mass. Set Y=μ²+(1−μ²/4)d. For the nearest-neighbor scalar K=μ²+2W. The residual real vacuum effective action per momentum in the specified measure is 2 log(K/Y), since the spin determinant has modulus Y². An additive measure normalization or a bare vacuum term can change the absolute value.

Pair momenta differing by π on all four axes. Label the member with W≤4 first, so W′=8−W. For W≤1, R≤1+W²/2 gives d≤3W. For W≥1, R≥1 gives d≤2W. Since Y′≤4 the two ratios multiply to YY′/(KK′)≤1/2 in either case. Thus the mean residual per site is **at least log 2**, in canonical normalization. Wilson instead gives Y_W=μ²+2W+2μW+2Σᵢ<ⱼuᵢuⱼ. Its residual has the opposite sign after summing. Thus matching the low-energy species and masses alone fails the vacuum test for these cutoff choices.

## A positive control and its failure

Replace the scalar inverse by Kₛ=tr_spin(Dμ†Dμ)/4. This new gauging changes the scalar vertices, so the earlier scalar counterterm must not be carried over. The free determinant now cancels exactly at every momentum. On an arbitrary finite background set M=Dμ†Dμ. The spin projection Kₛ⊗I equals an average of unitary conjugations of M by a complete set of spin Pauli matrices. Concavity of log det gives 2 log det Kₛ−½ log det M≥0, strict unless M is a spin scalar.

For a quantized magnetic π flux on a 2⁴ torus take the link phases (i, i(−1)^x,1,1). The first two gauged translations are iU₁,iU₂ with Hermitian involutions U₁,U₂ that anticommute. The other two have eigenvalues ±1. At fixed signs the Wilson polar kernel is A=b+T, b=1,3,3,5 respectively, T=iγ₁U₁+iγ₂U₂. [Exact matrices](flux.py) give T†T eigenvalues 0 and 4 equally often, normalized spin trace 2I. Thus M has eigenvalues 4 and l=μ²+(1−μ²/4)(2+2b/√(b²+4)). Kₛ=(4+l)I/2. The residual per site is the mean over b of log[(4+l)²/(16l)], strictly positive for μ<2 by [Lean](Spin.lean) and the strict inequality l<4. At μ=1 it is between .0039403362 and .0039403363. [Arb results](flux.log) list μ and residual, both in 10⁻¹⁰ ticks. This exact counterexample tests the changed vacuum coupling. It does not show that the physical cosmological constant takes either value.
