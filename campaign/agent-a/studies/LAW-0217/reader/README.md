# Reading an exact lightlike arrow without an ambient label

[Forecast](plan.md) · [Lean](Lift.lean) · [Coefficient check](cutoff.py) · [Results](cutoff.log) · [Replay](replay.sh)

**Analytical conclusion with Lean, Z3 and Arb checks.** In both windows [1,2] and (0,2], the complete inclusive past of a typical event identifies its lightlike predecessors with probability one. On each populated incoming ray choose the nearest. This rule uses only order, gives a uniformly bounded number of selected arrows in any laboratory window of bounded depth, and has strictly positive mean cone coefficient. The [1,2] rule gives about **2.912% more** mean strength than selecting saturated planes. The alternative (0,2] rule selects exactly the saturated pairs whose two heights sum to more than two. The classifier is infinitary. No finite detector procedure for the exact decision is established.

## Geometry supplied to the proof

Use the parent Haar projected lattice and its Palm disintegration. In the proof translate a retained root to zero, call its height b, and use the auxiliary Lorentz frame making the quotient of its orthogonal lattice by the root the standard integer lattice of signature (+−−−). This is possible because the lifted root is primitive and isotropic in the stated unimodular form. The observer receives none of this information. Time is reversed for the proof, so the root's past is the future cone from zero.

For every primitive integral future null vector w of that quotient, choose a lift with height u in [0,b). Lifts projecting onto the same ray are

    y = m w / B,     B=m u+j b,    m≥1, j integer, gcd(m,j)=1.

Indeed the root and the chosen lift span a saturated plane, so the last condition is exactly primitivity. Select B in the designated window. The root has density proportional to b³ there. The shear coordinate u is uniform modulo b for each fixed w by Haar disintegration over the parabolic shear torus. Pairwise or joint independence of all the shears is unnecessary. Almost surely u/b is irrational simultaneously for all primitive w and b<2.

Each ray has points arbitrarily far out. For α=u/b irrational take consecutive continued-fraction convergents p/q and P/Q with e=qα−p>0 tending to zero and E=Qα−P<0. Put h=ceil((1/b−E)/e), m=hq+Q and j=−hp−P. The determinant of the consecutive convergents has modulus one, so the pair (m,j) is coprime. Then B=b(he+E) lies in [1,1+be), inside both windows for sufficiently late convergents. The quotient directions are countable, so no exceptional shear chosen after seeing the configuration is needed.

## Recovering the cone as an order property

Given an event q strictly after zero in this reversed convention, declare q null if the interval from zero through q can be extended to arbitrarily many elements while remaining totally ordered. Formally, for every integer N there must exist an endpoint y≥q whose closed interval [0,y] is a chain of cardinality ≥N. Null q passes because every point of an interval with null-separated endpoints lies on that same ray, with arbitrarily remote endpoints by the preceding argument.

**The challenge is a timelike q with ever longer, nearly lightlike extensions.** The [previous argument](../../LAW-0216/records/README.md) requires a replacement for the supply of nearby retained angular witnesses. We have one simultaneously in every direction. For (0,2] choose m=1 and the greatest admissible height B, which exceeds 2−b. For [1,2] take m=1 if u≤2−b or u≥1. Otherwise choose

    m=floor((b+2)/u),    j=−1.

This gives 1≤B≤2 and m≥2 by Lift.gapCandidate. In particular m≤(b+2)/(2−b) uniformly at the fixed root. In either window, every primitive null direction has a point whose displacement is the primitive vector multiplied by a factor bounded above by a root-dependent constant and below by 1/2.

Suppose arbitrarily long chains with q existed. By local finiteness there is a sequence of endpoints y with time component tending to infinity and spatial velocity converging to v, |v|≤1. Seek a fixed observed null point z with z⁰>q⁰. Such a point is incomparable with q. For |v|<1 any such z eventually lies before y. For |v|=1 choose z additionally satisfying

    z⁰−v·z_space < q⁰−v·q_space.

The right hand side is strictly positive. For rational v use the exact ray. For other v use the stereographic chart with coordinates (s,t) and rational approximations a/m,c/m. By pigeonholing the N²+1 fractional multiples of (s,t) in N² boxes, obtain 1≤m≤N² and both errors |ms−a|, |mt−c| at most 1/N. The integer null vector

    W=(a²+c²+m², 2am, 2cm, m²−a²−c²)

has defect W⁰−v·W_space≤4/N² by Lift.exactNull and Lift.defect, reusing the two polynomial identities from LAW-0216. Divide W by its content. Primitive times must tend to infinity because there are only finitely many primitive directions below any fixed time and none equals v. The bounded lift factors preserve the divergent times and vanishing defect. This is deterministic for the fixed root and works even if v is chosen after inspecting the process.

If z were never before these y for sufficiently late terms, the Lorentz square (y−z)² would be negative while (y−q)²≥0. Hence 2y·(q−z)≤q² with the Lorentz dot. Dividing the dot by y⁰ gives a strictly positive limit, impossible by [Lift.contradiction](Lift.lean). Thus the chain would contain both q and an incomparable z. This rules out the timelike impostor. Null classification and the cover test together identify nearest null neighbors. The requirements concern the whole past of the root and use no external future or finite stopping guarantee.

## Counting the selected arrows

For distinct primitive directions the integer inner product is at least one. In a bounded depth-T laboratory cone the chosen displacement y is a factor at least 1/2 times the transformed primitive vector. Hence any two selected rays have 1−cos θ≥1/(4T²), giving O(1+T²) directions by spherical packing, uniformly in the boost.

Write C₀ for the [primitive-null coefficient](../../LAW-0215/variance/chamber.md) of the unit Lorentz quotient lattice on one sheet. If the nearest point uses (m,B), its effective height is H=B/m, giving projected displacement w/H. The null sheet measure scales with degree two, so its mean coefficient is C₀ E[H²]. The expectations below use the Palm law and uniform shear. A constant weight 1/(2π C₀ E[H²]) then reproduces the continuum massless mean. This normalization uses the supplied ensemble law.

### Lower endpoint removed

In (0,2] any unsaturated pair contains a visible intermediate. A nonzero representative of a proper lattice coset in the fundamental parallelogram has both fractional coefficients strictly between zero and one since the two endpoints are primitive. It or its complement has height ≤2 by [Lift.triangle](Lift.lean). Dividing by content produces a primitive point with positive coefficients inside the projected open interval. In a saturated plane, an intermediate would instead require positive integer coefficients, so one exists exactly when the endpoint heights sum to ≤2, via their primitive sum. Therefore only the largest m=1 lift is selected. Its height conditional on b is uniform on (2−b,2]. Averaging 4−2b+b²/3 with density b³/4 gives E[H²]=76/45.

### Original band

In [1,2] the m=1 lift if present is automatically nearest almost surely because m≥2 gives H≤1. In the gap 2−b<u<1 the proposed m=floor((b+2)/u), j=−1 gives H=u−b/m. Any competitor (n,−l) must have l≥1. At l=1, n≤m. At l≥2, n≤lm by [Lift.gapNearest](Lift.lean) since n u−lb≤2 and l u<2(l−1). Hence u−lb/n≤H. In particular the order cover need not span a saturated plane. Z3 checks b=3/2, u=3/4 giving m=4; the strict inequalities also give a neighborhood of such examples.

For b fixed, the two unit-lift shear intervals together integrate H² to 7/3 against du. Multiplying by 4b²/15 and integrating from one to two gives 196/135, the coefficient multiple for the tagged saturated prescription. The additional nearest contribution is

    (4/15) Σ_{m≥3} ∫ b² ∫ (u−b/m)² du db,

with u from max(2−b,(b+2)/(m+1)) to min(1,(b+2)/m) when positive. The b range starts at 2−4/(m+1) and the lower u boundary switches at b=2−4/(m+2). For m>M, both 2−b and u are bounded by 4/(M+1) and H≤2/(M+1). Thus a tail bound is 1024/[15(M+1)⁴]. [Arb](cutoff.py) evaluates polynomial integrals through 4096 with this allowance. The total is 1.494128538495 within 3×10⁻¹³. A finite exact enumeration compares the nearest formula on 62,475 rational shear cases. Neither calculation certifies the parent Haar reduction.

**Limit.** The order supplies the arrows, but the ensemble assumption fixes the units. The order-only rule still chooses one ray neighbor in both directions, admitting consecutive collinear transmissions with positive weights. It cannot remove the repeat discrepancy by itself. The signature, root chart, scale windows and full access are hypotheses. No absolute physical length or duration follows. A fundamental metric with the same statistics remains possible.
