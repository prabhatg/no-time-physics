# What adding the backward ordering actually restores

**Proved under an explicit substitution rule.** In B's equal-mass, continuum 1+1 contact benchmark the sum of the two orderings depends only on s=E²−P². This is a kinematic result about a scalar integral. It does not identify the coefficient, angular structure or dynamical effect of a missing vertex in the dressed Maxwell Hamiltonian. The finite box, the ultraviolet cutoff and the chosen calibration have measurable consequences even in this toy.

[Protocol](plan.md) · [Calibration challenge](challenge.md) · [Finite extension](finite.md) · [Lean](Invariant.lean) · [Z3](guard.py) · [Arb](verify.py) · [Scores](scores.log) · [Rivals](rivals.log) · [Replay](replay.sh)

## Invariant integral

Write a²=1+(P/2+q)², b²=1+(P/2−q)², U=a+b, with positive energies. Let 0<E<√(4+P²). Using the even integrand on q≥0, the physical bubble is 1/π times the integral. Absorb this constant in the algebra below. The forward and backward densities give

    f = 1/[4ab(U−E)],   d = 1/[4ab(U+E)],
    c = f+d = U/[2ab(U²−E²)].

Set t=2q/U, w=1−t². Since U>2q we have 0≤t<1. From a²−b²=2Pq, a−b=Pt. Hence

    a=(U+Pt)/2,   b=(U−Pt)/2,   U²=P²+4/w,   q=tU/2.
    U U′ w²=4t,   J=dq/dt=2ab/(Uw)>0.

These formulas give the inverse on [0,1), reaching infinity as t tends to one. The combined density is now

    c J = 1/[(U²−E²)w] = 1/[4−s w].

[Lean theorem orderingsGiveInvariant](Invariant.lean) takes an abstract integration functional, the ordinary substitution rule, real scalar identities, on-shell and Jacobian relations and the two separately normalized densities. It proves equality of the resulting integrals for arbitrary frames with the same s. [Z3](guard.py) checks the shell and Jacobian algebra independently. The calculus establishing the substitution and convergence is given here, outside Lean. No Lorentz invariance of the measure or of the bubble was postulated.

The primitive at t=1 for 0<s<4 is C(s)=atan(√(s/(4−s)))/√(s(4−s)). At zero C=1/4. For s<0 replace atan by atanh and s by −s inside the numerator and denominator square roots while keeping 4−s unchanged. C increases strictly with s. Matching the full rest integral therefore forces E(P)=√(E₀²+P²), giving score one.

## Forward excess

At fixed s and E>0, the missing piece has density

    d J = 1/[2 w U (U+E)].

It decreases strictly in |P| and has a finite threshold limit. Thus the forward integral at the covariant moving energy exceeds the forward rest value. It increases strictly with E, so every positive forward root is below the covariant one. A positive root exists for this calibration since at E=0 the forward bubble C(−P²)/2 cannot exceed C(0)/2. The score (T−E(P))/(T−√(E₀²+P²)), T=√(4+P²), exceeds one.

**Certified coefficient, analytic limiting argument.** Write κ=√(1−E₀²/4), and D_P for the integrated missing piece at E=T with the common 1/π omitted. On t=sin θ its density is cos θ/[2R(R+E cos θ)] with R=√(4+P² cos² θ), smooth up to threshold. C(4−4κ²)=π/(8κ)−1/4+O(κ). For the moving forward pole put k²=1−s/4. Equality of the two forward bubbles implies k→0 and 1/k−1/κ→8(D_P−D₀)/π, hence k/κ→1. Rationalizing the two deficits then gives

    lim (score−1)/κ = 16(D₀−D_P)/π.

Arb checks D₀=(π/2−1)/8 and encloses the slopes in [.140153399,.140153400] at P=2 and [.249750012,.249750013] at P=4. This is the contact coefficient with a supplied unit mass. Neither universality of the slope nor new physics follows.

**Certified identifiability within a restricted class.** Multiply the backward density by a frame-independent scalar z, and fix a constant contact at rest. At the same positive invariant mass, frame equality requires (z−1)(D₀(s)−D_P(s))=0, where the D values now use this s. The second factor is strictly positive. Hence one exact nonzero momentum reading identifies z=1 in this class. Allowing a momentum-dependent inverse contact defeats this inference. For example the forward-only excess in the moving bubble can be absorbed by raising the inverse contact there by D₀(s)−D_P(s) in the scaled normalization. This requires the held-out reading or an independent rule for the shift.

## Finite tests and calibration controls

**Certified intervals.** For each row use its own rest pole to set the contact before scoring either momentum. In compact notation the following values at P=2 are rounded to within .00001.

| κ | Forward infinite | Both infinite | Forward L=384 | Both L=384 |
|---:|---:|---:|---:|---:|
|.015|1.00211|1|.96665|.96470|
|.045|1.00635|1|1.00634|.999995|
|.135|1.01952|1|1.01952|1.00000|

For the finite control impose a periodic length πL/4 with unbounded continuum momenta q=8n/L. Both P/2 labels are exactly on the mesh. The t substitution no longer preserves the sampled domain. At κ=.045, L=384 and P=2 the full score lies in [.999993902,.999995902], inconsistent with exact one. At L=16 it falls in [.714381203,.714383203]. The κ=.015, L=384 row has κℓ≈4.52. Here adding the ordering actually increases the miss against the localized target. This finite-size warning applies even to an exactly relativistic dispersion.

At κ=.045 in the infinite problem the forward contact is .37338669 and the full contact .37024566 to eight decimal places. This is a rest match with separate calibrations. [Independent challenges](rivals.py) hold the forward contact fixed and instead solve C(s)=B_forward(E₀,0). Use q=tan θ followed by the tangent half-angle rule at rest. For z=E₀/2 the right side is

    [2 atan(√((1+z)/(1−z)))/√(1−z²) − π/2]/(8 z).

The invariant changes to s in [3.991765719,3.991765720] at κ=.045. At E₀=1 the same test gives s in [−1.115551348,−1.115551347], so **no real rest pole** survives this fixed-coupling prescription. Separately, at E₀=1 the forward-only moving pole at P=4 already lies below |P|. This required retaining the spacelike branch of the invariant primitive.

A hard relative cutoff |q|≤4 in the lab makes the upper t limit 8/[a(4)+b(4)]. It decreases with |P|, since the sum of the two energies is even and strictly convex in P. At fixed invariant mass the bubble decreases, forcing an upward energy shift and a score below one for the combined density. At κ=.045 this gives [.999891848,.999891849] at P=2 and [.999479640,.999479641] at P=4. Conversely the LAW-0196 collective shift tuned to the forward excess at P=2 moves the energy by −2δ at P=4. At κ=.045 the forward score there rises from ≈1.01135 to at least 1.03143. This comparison uses the pitch only in the rival's phase.

## Verification boundaries

[Witnesses](witness.txt) come from a [numerical proposal](propose.py) with no proof role. [Verifier](verify.py) checks strict bracketing using monotonicity in positive E and Arb integration with analytic branch handling. The substitution q=tan θ in the original density independently checks the transformed primitive at the covariant energy for every infinite test. At finite L the even integral becomes a positive-half sum with the origin at half weight. For q≥8, |P|≤4 and 0<E<5 the combined tail is bounded by 1/q³ since ab≥3q²/4 and U≥2q. After N positive samples the omitted sum is at most 1/[2(N·8/L)²], with N=4096 at L=16 and 32768 at L=384. The initial ±.000001 trial interval failed verification at κ=.135 and was enlarged to ±.000003 there. The decision band was unchanged.

[Score columns](scores.log) are L (zero for infinite), P, full flag, E₀ or named κ, and pairs of directed endpoints for κ, score and physical contact, all in billionths. The final two lines enclose the limiting slopes in the same units. [Rival ticks](rivals.log) are also billionths. The calculus is analytical, Lean proves the conditional integral identity and Z3 checks its polynomial reductions. Arb certifies the finite comparisons. Time is an imposed frequency convention, lengths use externally chosen units or a prescribed box, and a fundamental metric is compatible throughout.
