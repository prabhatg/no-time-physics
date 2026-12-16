# Do correlations on the events beat the noise bound?

[Forecast](plan.md) · [Two-mark extension](critical.md) · [Lean](Marks.lean) · [Exact checks](verify.py) · [Results](verify.log) · [Replay](replay.sh)

**Result.** The [LAW-0219 noise bounds](../../LAW-0219/order.md) persist for two families of mixing orders whose triple retention ratios are unbounded. In the second family there are actual turns with more than 300 billion times the independent retention probability. The geometry suppresses the number of those turns. This removes the uniform triple bound in a concrete class. The universal ergodic question remains open.

## A measurement in the incoming frame

**Analytical with P steps.** Keep the [parent tile experiment](../../LAW-0219/limits.md). Use a typical middle site, an incoming arrow with future increment k and a future outgoing arrow q. Write A=2k·q, positive for a turn. Assume ordinary finite second moments, stationarity and Poincaré invariance, with incoming sheet coefficient c₀>0 relative to the unnormalized future null delta. In a frame with k=(1,0,0,1), the outgoing coordinates are

    q=(A/4)(1+|z|², 2z, |z|²−1).

By the parent disintegration the conditional configuration is invariant under z translations. Write ν(I) for the expected number of outgoing arrows on a unit tile with A in I. This is a mean, whereas b(I) denotes the corresponding hit probability. The conditional expected measure factors as dz ν(dA) even for infinite means, by averaging translations over one unit square and Tonelli. For example partition the plane into translated half-open unit squares, use stationarity to shift each contribution back, then integrate a common random fractional shift over the unit square. The translated copies tile the plane for every point in the base square.

Boost back along the axis to laboratory incoming depth u. Outgoing time becomes A(u|z|²+1/u)/4. For u∈[1,2] and 0<A≤1 its values in [1,2] occupy a transverse annulus of area 4π/(Au). Integrating 2πc₀u du times this area gives the exact relationship

    E N(I) = 8π² c₀ ∫_I ν(dA)/A.

Here N counts actual turns in both laboratory depth bands [1,2]. [Marks.annulus, area and tile](Marks.lean) verify the radial reduction and inequalities. For octave Iⱼ=(sⱼ/2,sⱼ] we have

    Σ b(Iⱼ)/sⱼ³ ≤ Σ ν(Iⱼ)/sⱼ³ ≤ (8π²c₀)⁻¹ Σ E N(Iⱼ)/sⱼ².

The first result holds without lattice structure. We now bound the right side for strongly coupled site choices.

## One or two congruence marks

**Analytical construction.** Start with the [primitive chart](../../LAW-0217/chart.md) from the form 2BC+t²−x²−y²−z². In the integral frame sample an orthonormal frame of d=1 or 2 columns over the 3-adic integers. Equivalently choose uniformly modulo every 3^n with compatible reductions, all columns of norm one and mutually orthogonal. For a lift P at chart height b choose a prescribed integer e(b)≥0 and keep P iff its pairing with every column vanishes modulo 3^e(b). Infinite e can instead mean deterministic exclusion. Only the orbit of the marked lattice is relevant. Changing the integral basis transforms all columns with the lattice. This is an event label, with no ordinary continuum scale field. All events share the congruence data. Translations mix the observed process.

To justify that last claim, the integral group acts transitively on the frames modulo 3^n. Use the two families of real connected shears keeping B or C fixed, adding Bz to the transverse vector y and subtracting z·y+Bz²/2 from C, or exchanging B and C in this formula. Any residue vector z lifts to an integer vector of even norm since the modulus is odd. For a unit-norm vector with B,C both nonunits, some transverse component is a unit, so a shear makes C a unit. With one of B,C a unit we can freely set the transverse vector and the opposite coefficient is then fixed by norm. In particular choose that opposite coefficient to be one. The required transverse norm is always attainable even using the three negative axes. Every residue modulo three occurs with a nonzero component, and lifting one digit at a time works by its nonzero derivative. Thus we can make B=1 and freely set y to the positive time basis vector, giving C=0. Keeping C=0 a final shear sends B to zero. With this first column fixed, use only shears along the three negative axes. They send the second column to B=1, C=1/2, y=0 by the same argument. This proves transitivity.

Each finite marking thus gives a finite-index stabilizer, hence a mixing translation action by the same [Howe–Moore argument](../../LAW-0217/chart.md) as the parent. The inverse limit is mixing by approximation of bounded observables in L² by finite-level ones. In particular the covectors are not translation-invariant real labels observable at every point. The construction assumes the chart, a nonlocal initial law and no dynamical mechanism for preparing the marks.

## Conditional triple estimate

**Analytical, C for finite-field counts.** Write w(b) for the single-site retention probability, Z=∫b³w(b)db finite and positive, W=∫b w(b)db. At level e≥1,

    w(b) = (L_d/F_d) 3^[−d(e−1)].

Here F_d counts frames modulo three, L_d counts those perpendicular to one primitive null lift. The lift can be moved to the B axis by the parent hyperbolic splitting, or reduced modulo three by the same shears. [Enumeration](verify.log) gives (F₁,L₁)=(252,90), (F₂,L₂)=(22680,3240). To lift, the d(d+1)/2 frame equations have independent derivatives since the columns are orthonormal and 2 is a unit. The extra d linear equations also have independent derivatives since the null vector is independent of their span while perpendicular to it. Thus w≥3^(−de), including e=0.

For three linearly independent integral lifts Pᵢ with levels eᵢ let 3^f be the 3-part of the index in their saturated span. On one unconstrained uniform column the probability of satisfying the linear conditions is at most 3^(f−Σeᵢ). The image of the pairing map in the three-coordinate module has index 3^f by the elementary divisors and unimodularity. Intersecting with the stated congruences and dividing by the image measure gives the bound.

Conditioning the d columns on orthonormality costs at most the constant R_d=3^(6d)/F_d relative to that linear-condition probability. To see this, diagonalize the common linear solution submodule for a column by elementary divisors, so each column must vanish to specified precisions in the same coordinate directions. At a given lifting digit, the coordinates still constrained have covectors annihilating the frame modulo three. Their span is disjoint from the frame span under the ambient pairing. Thus all frame derivatives have full rank even on the free digits. Explicitly any linear combination giving zero there would place a combination of frame columns in the annihilator for each variable column, forcing every coefficient to vanish. Each digit after the first therefore costs exactly the ordinary frame probability factor given the active linear constraints. At the first digit allow probability one instead of F_d/3^(6d). This proves

    Pr(all three retained | raw chart) ≤ R_d 3^(df) ∏ w(bᵢ).

At a middle lift the outer transverse vectors are −m v and l u, with v,u future primitive null and k₀=v·u>0. Let D=3^h be the 3-part of the index of v,u in their saturated plane. Then 3^f=m₃ l₃ D where m₃=3^ord₃(m), similarly l₃. This follows by quotienting by the primitive middle vector, removing the longitudinal entries and factoring the two multipliers out of the two-row minors.

## A packing benefit from the same degeneracy

**A/P.** For fixed primitive v, the relation D dividing all the minors means u≡t v modulo D, with t a unit there since both vectors are primitive. Thus D² divides k₀ by squaring u−tv. Moreover for two such partners u₁,u₂ with units t₁,t₂, squaring t₂u₁−t₁u₂ forces D² to divide u₁·u₂. [Marks.divisible and pair](Marks.lean) verify these divisibility reductions. These relations compensate the D^d enhancement even for d=2.

For the fixed-depth octave with s=sⱼ, let a,c be outer heights, r=max(a/m,c/l), r′=min(a/m,c/l). The angular cap has Euclidean chord radius √s. The threshold is s ac≥2ml D². Partner directions in the larger transverse band are separated by at least D/(√2 r), since time depths are at most 2r. Packing disks on the unit sphere yields ≤32 s r²/D² partners per first vector by [Marks.packing](Marks.lean). The smaller band has expected count 3π C₀ (r′)² where C₀=3/(2π Catalan). The two shear phases are independent uniform before retention, since v,u are independent. The retention estimate is uniform in the shear choice. The middle density and shear Jacobians contribute W/Z as in [the parent](../../LAW-0219/order.md). Summing 1/s up to ac/(2mlD²) costs ≤ac/(mlD²). Consequently

    Σ E N(Iⱼ)/sⱼ² ≤ C_d W Z,
    C_d = 96π C₀ R_d [Σ_{m≥1} m₃^d/m³]² [Σ_{h≥0} 3^((d−4)h)].

The sums equal ζ(3)(1−1/27)/(1−3^(d−3)) and 1/(1−3^(d−4)). [Arb and exact counts](verify.log) give C₁<802 and C₂<12500. In particular the transverse tile sum is finite whenever the incoming coefficient is finite and positive. The [noise inequality](../../LAW-0219/order.md) requires power ≥n²/(64 C_d W Z) to recover n octaves. For d=3 the multiplier sum diverges in this estimate. No positive construction follows from that failure.

For the [short windows](../../LAW-0219/signal.md) divide both transverse scales by √Q. Now the threshold is Q≤8ac/(mlD²), and the larger band allows ≤128 r²/(QD²) partners by whole-sphere packing. The cap radius D/(2√(2) r/√Q) is at most one by the threshold. The smaller mean is 3π C₀ (r′)²/Q. Summing Q over dyadic settings gives at most 16ac/(mlD²). Thus Σ Q³ E N(Q)≤64 C_d W Z. With D=1 and the independent retention law this audit also recovers the earlier constants using the looser multiplier sum ζ(2). For normalized target m*, the maximum noise power divided by Q³ over L settings must exceed or equal L(m*)²/(64 C_d W Z). No condition of finite third counts entered.

An intermediate argument without the congruence packing also works for any uniform conditional enhancement ≤R ml k₀^θ with 0≤θ<1. At y=1/s or Q, k₀≤K/y with K=ac/(2ml) or 8ac/(ml). The enhanced geometric sum is Σ_{y≤K} K^θ y^(1−θ)≤K/(1−2^(θ−1)), leaving a summable multiplier series. [Marks.ladder, cap and integrated](Marks.lean) prove the θ=1/2 sum and integrated summability, adapting the prior Budget.integrated pattern. The d=1 construction satisfies this premise. At θ=1 it is essential here to use additional geometry.

## An unbounded, physically supported enhancement

**A/C.** On [1,2] take e=0. On shells [9ʲ,2·9ʲ], j≥1, take e=20j, excluding other heights. The ordinary 7/3 count moment is finite. The unthinned shell count N has E N^(7/3)=O((9ʲ)^(28/3)) by dilation and tiling with the [hard-chart cusp bound](../../LAW-0217/cusp/README.md). For retained count X, condition on the raw chart and use X^(7/3)≤N^(4/3)X. The factor w=O(3^(−20dj)) gives summable L^(7/3) norms. Translation mixing and finite local density therefore hold together. The low band supplies positive null intensity.

Use a middle B-axis lift and outer lifts B−3ʲv and B+3ʲu, with transverse v=(1,1,0,0), u=(1,0,1,0). They are primitive and have chord product k₀=1 before the multipliers. Take common height b=1.5·9ʲ and zero shear. A perpendicular spatial boost of factor 1.5b/3ʲ puts both observed depths at 1.5. Small open perturbations preserve the shell choices and the [1,2] depth gate. The chord square is of order 9⁻ʲ. These are real chart configurations with positive Palm probability in open sets of frames, not formal residue patterns alone.

Given middle retention, the other conditions require orthogonality to v,u modulo 3^(e−j). The exact triple-to-independent enhancement is

    (T_d/F_d)(F_d/L_d)³ 3^(2dj),

where T_d counts frames perpendicular to all three directions modulo three. The same lifting proof applies. [Direct enumeration](verify.py) gives T₁=12, T₂=72. For d=2 the ratio grows from 441/5 at j=1 to 1537671920841/5 at j=6. All levels obey the noise exclusion despite these enhancements. A straight repeated arrow would have A=0 and is excluded from both tests.

**Boundary.** The finite-field orbit, congruences and factors use exact enumeration, Z3 and Arb. Ten Lean declarations use Mathlib v4.19.0. The homogeneous dynamics, elementary divisor arguments, conditional measures, packing reductions and example are analytical outside Lean. These tests use supplied chart lengths, depth bands and initial marks. They leave a fundamental metric allowed. No empirical measurements were taken.
