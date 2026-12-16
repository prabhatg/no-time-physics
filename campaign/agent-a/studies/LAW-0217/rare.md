# Small turns and the cost of memory

[Forecast](plan.md) · [Third-step extension](review-plan.md) · [Lean](Rare.lean) · [Bounds](constants.log) · [Finite gates](turn/README.md)

## A bound uniform over height laws

**Analytical geometry with Lean limiting argument.** Retain primitive sites independently with probability w(b) in [0,1], with 0<Z=∫b³w(b)db<∞. At a typical middle event let N_s count all ordered incoming and outgoing null pairs of depths in [1,2] whose total chord has squared interval in (0,s], 0<s≤1. Use the same Minkowski frame for both. The continuum product of δ₊/(2π) gives **s/4**. Radial factors u du and v dv cancel the denominator in the angular fraction s/(4uv). Straight repeats are excluded.

At middle height r write the two future increments as mΛv/b and lΛu/c for primitive transverse null v,u, positive integers m,l and outer heights b,c. The incoming lift uses the negative transverse sign. Distinct directions give independent shear phases by [the Palm formula](chart.md). Dropping coprimality, the lift sums cost w(b)w(c) db dc/r². The transverse depths are in [R₁,2R₁] and [R₂,2R₂], with R₁=b/m and R₂=c/l. Since v·u≥1, sR₁R₂≥2 is necessary. In particular bc≥2/s.

Take R=max(R₁,R₂). The observed directions have Euclidean chord separation ≤√s. Distinct directions in the larger transverse band are separated by at least 1/(√2 R), again by integer pairing. Disjoint caps of chord radius d=1/(2√2 R) about these partners fit in a cap of radius √s+d. Area πd² and d≤√s give at most 32sR² partners per smaller-band vector. The expected smaller-band count is 3πC₀ min(R₁,R₂)² by the primitive null measure. No bounded angular correlation was assumed. Consequently

    E N_s ≤ 96π C₀ ζ(2)² E[r⁻²] s ∫_{bc≥2/s} b²c² w(b)w(c) db dc
          ≤ D s² Tail(s),
    D = 48π C₀ ζ(2)² E[r⁻²],
    Tail(s) = ∫_{bc≥2/s} b³c³ w(b)w(c) db dc → 0.

Here E[r⁻²] is finite by the retention bound below one and the intensity condition above one. [Rare.absorb, area, strip and tail](Rare.lean) verify the packing inequalities, extra power and dominated tail limit along cutoffs 2/s tending through integers. Changing the Palm root to the first or last event gives the same mean count. Integrate over its translated location per unit volume and apply Tonelli to this stationary path measure.

Let V be the total absolute path weight in the two depth bands of a fixed instrument and Y the indicator of any admissible path. Equality of joint means requires E[VY]≥s/4 including for arbitrary signed or complex paths. By [Rare.cost and impossible](Rare.lean),

    E[V²] ≥ 1/(16 D Tail(s)).

If the tail vanishes at a finite cutoff the support already fails. Otherwise **no finite second moment of total absolute transfer** permits the exact joint law. This conclusion allows direction memory and thinning. It requires actual null steps on the same configuration. It need not hold for the signed total after cancellations, off-site propagation, a finite set of probes, or only an endpoint test.

For w=min(1,b⁻ᵖ), a=p−4>0 and L=2/s, split the b integral at 1 and L to obtain Tail=L⁻ᵃ(log(L)/a+1/a²+2/[a(a+4)]). At s=10⁻⁶ the [Arb](constants.log) second-moment floors exceed 55.41 and 1.532×10⁸ for p=5 and 6. The chart's ordinary count variance remains finite for either law. Its third moment diverges.

## Positive control through three steps

**Analytical construction using hidden lift information.** Use either power tail. Memory is reset at the source. For the first step retain saturated arrows, with coefficient C₀ E[r⁻¹]∫b²w(b)db, and constant weight giving δ₊/(2π). For step two keep only turns with v·u=1 and both transverse vectors primitive (m=l=1). For step three require the lift products 02,13,03 to be −1,−1,−3 respectively. At each new step multiply by the desired net path weight divided by the previous net weight. This explicitly depends on path history and supplied height and chord information.

Write δδ for the product of forward null sheets of the first two increments. In the transverse lattice the [unit-turn orbit](../LAW-0216/memory.md) has measure F δδ δ(A−2), A the two-step chord square, F=2C₂/π and C₂=1/(4V_chamber). This follows by endpoint integration, since δ₊*δ₊=π/2 and the splitting direction is uniform. Root at the middle, then transport to the starting site. Write a,b,c for the three heights. Scaling the two sheets gives a²c² and the extra delta contributes 1/(ac). Thus relative to δδ the density is

    D₂(A) = (F/Z) ∫ abc w(a)w(b)w(c) δ(A−2/(ac)) da db dc.

It is positive and finite for A>0, by setting c=2/(Aa) with Jacobian c/A. Weight each accepted pair by 1/[(2π)²D₂(A)]. This recovers the full massless joint mean. It fails the second-moment test above.

For the next step fix the three lifts P₀,P₁,P₂. The endpoints span an integral hyperbolic plane. Its orthogonal lattice is I₁,₃ with P₁ primitive null there. The fourth lift must be q=3P₂+W, with W null in this complement and P₁·W=−1. Such W exist by splitting a second hyperbolic plane. Its residual negative rank-two unimodular lattice is the square lattice up to sign (a shortest-vector reduced basis has first squared length ≤2/√3 by area, hence one). The companions are parametrized by two transverse coordinates z, with the coefficient along P₁ fixed quadratically. Integer z require even norm, a lattice of area two. The stabilizer of the triple acts by translations and orthogonal transformations in z. Its conditional uniform translations modulo this lattice give density d²z/2. Equivalently this is

    d⁶q δ(q²) δ(q·P₀+3) δ(q·P₁+1) δ(q·P₂).

Indeed the hyperbolic-plane Jacobian is one and the final null equation has derivative of magnitude two after fixing the unit pairing. The conditional averaging uses Haar unfolding over the stabilizer of the triple as in [the one-site calculation](chart.md). No other retained events have been conditioned upon. Unit pairing guarantees primitivity and the displayed unimodular Gram matrix guarantees saturated adjacent planes.

With fourth height d, B the 13 chord square and C the 03 square, this measure supplies the third null sheet times

    4 w(d)/(abc) δ(B−2/(bd)) δ(C−6/(ad)) dd

after retention. The ambient null delta gives d³/2 and the other three constraints contribute 8/(abcd³). Restrict to future steps. Given future first and second steps, B>0 forces the third null step to be future. Set c=2/(Aa), d=6/(Ca), b=Ca/(3B). [Exact Jacobian](review.log) gives the raw density relative to three forward sheets

    D₃(A,B,C) = 4F/(ZABC) ∫₀^∞ bcd w(a)w(b)w(c)w(d) da.

For A,B>0 and C>A+B this is finite and positive. The integrand without retention scales as 1/a and at least one height grows at either end. No extra constraint comes from the directions by [the Gram construction](turn/README.md). Thus the net weight 1/[(2π)³D₃] recovers all three-hop local insertions at the first-moment level. Collinear boundaries have zero continuum measure. The rule is engineered to match a known target, and the constants from conditional orbit unfolding here are an analytical prediction for independent review. A fourth power cannot be repaired by reweighting this lattice because of the countable cross ratio. These statements do not imply a consistent quantum state or an all-orders action.

## Comparison of the local probe

At timelike endpoint (1,0) two forward null increments place the middle uniformly on the rest-frame sphere of radius 1/2 by rotation symmetry. Both the memory control and the hard saturated model therefore give **zero** for the normalized cos(2π y_z) setting. For the hard model the A=1 shell has nonzero continuous density by the same D₂ integral at ac=2. The collinear calibrated rival gives one. This is a massless test. The [prior massive bound](../LAW-0216/probe/README.md) is 49/143, with unit-mass value about −.12115. A zero reading passes that inequality alone and does not reproduce the unit-mass number. The [hard-window spectral test](mass.md) rejects exact massive matching independently. A prescribed diagonal SU(3) holonomy with phases ±2π y_z,0 gives normalized mean trace 1/3 here versus one on the collinear rival.
