# Can an independent wave measurement select the gravitational scale?

[Primary plan](../plan.md) · [Order instrument](../order/README.md) · [Scale scores](probe.log) · [Rows](probe.csv) · [Averaged field](mean.log) · [Spacelike transfer](form.log) · [Exchange only](pair.csv) · [Joint action](combined.log)

## Probe the operator before comparing scales

**Numerical finite samples.** Use every four-dimensional order from [sprinkle.py](../order/sprinkle.py). Let V=2π/3 be the volume of the full time-two diamond, n the nominal event count, L the nonlocality length, ε=V/(nL⁴). Conditional on retaining the top, average the minimal four-layer operator over independent thinning of the other events. For each interior point i let mᵢ count its strict successors below the top. With c=(1,−9,16,−8), h=4/√6, use

    B_L φ(top)=h/L² [−φ(top)+ε Σᵢ φᵢ Σⱼ₌₀³ cⱼ binom(mᵢ,j) εʲ (1−ε)^(mᵢ−j)].

This follows by conditioning on survival and the binomial layer number. Under Poisson sampling the retained process has density L⁻⁴. Fixed count is a separate control. The field φ=[(t²−r²)/4]^p inside the bottom future cone and zero outside supplies physical calibration, orientation, endpoints and coordinates. The flat (−+++) target at the top is −p(p+1). This probe has more information than the order-only clock. The four training and 128 Poisson test realizations share geometry with that study. The fixed controls in probe.csv cover the 128 tests. Training uses only the four Poisson r=0 cases.

The smallest grid value L=.5 won for p=3 at every density. Relative RMSE on the 128 Poisson tests was .61270 for p=3 and .73204 for p=4. Fixed-count errors were .61078 and .73140. All fail the .10 criterion. There is no inferred physical L. The winner is a boundary choice used as a blind input below.

**Certified post-score check on the mean.** Let u,v be the two null distances from the top divided by two, 0<u<v<1. The normalized radial measure is 12(v−u)² du dv. Up to interchange of bottom and top the field is (uv)^p and the top volume fraction is [(1−u)(1−v)]². Its j-th moment weighted by φ is 12[β(p+2,j)β(p,j)−β(p+1,j)²] with β(i,j)=Beta(i+1,2j+1). Integrate the Poisson polynomial times exp(−a fraction) with a=V/L⁴. Use exact rational moments, Taylor to N=180+floor(4a), absolute exponential error at most a^(N+1)/(N+1)!, propagated by Arb. [Code](mean.py). At L=.5 the mean reading divided by the target is .38881033 and .26836150. Even infinite replication of this finite-window probe retains the bias. L=.25 improves these to .69181 and .57136, requiring nominal n≥537 to realize the thinning. This is a nonlocal response to a specified field with a boundary, not a failure of continuum Lorentz symmetry.

## Independent spacelike scale

Use the [BD integral and assumptions](../boost/README.md). The mean operator in unbounded flat space differs from the inverse of a random finite matrix. Write Z=L²Q, C=π/24, D=−L²g, F=Z/D. For the spacelike side the K₁ expansion gives D=Z−Σⱼ≥₂ (Z/4)ʲ[xⱼ log(Z/4)+yⱼ]. In [form.py](form.py), a=(j+2)/2, P(a)=−(2a−1)(a−1)(2a−3)/3, b=πh Γ(a)/(2 Cᵃ j!(j+1)!). Then

    xⱼ=bP/2
    yⱼ=b[P(ψ(a)−log C−2ψ(j+1)−2ψ(j+2))+P′]/4.

The roots at 1/2,1,3/2 remove the singular term and first two log terms. The other j=0,1 terms cancel the constant and give unit residue, checked by [exact algebra](../algebra.py). For 10⁻²⁴<Z≤64 and j≥162 the absolute term is bounded by 1000 a⁴ 16ʲ Γ(a)/(Cᵃ j!(j+1)!), using |log(Z/4)|<57 and |ψ(s)|≤s at these arguments. The bound's two-step ratio is ((a+1)/a)⁴ 256a/[C(j+1)(j+2)²(j+3)] below 1/2 and decreasing. Twice the first two omitted bounds suffice. Two separate implementations agree on five transfers.

**Certified.** By strict concavity of D the first 1% rise of F occurs at k_BD L=.065203837921… . At the boundary choice .5 this gives .24043406 M_P while 1/L=2 in tower mass units. Neither equals the paired .52601150 M_P. Forcing equality of the two 1% criteria needs L=.22854449 in the nominal units. Thinning then needs n≥768. At n=128,256 the largest possible ratios k_BD/k* are .6391 and .7600 rounded upward. A single admissible L cannot bring the whole panel within 10%. This uses the **assumed** identification of coordinate length one and inverse mass one. Changing this bridge rescales the comparison. No match is forced. For a physical propagator with a unit pole, positive extra weight and constant contact, 2Z times its drop from Z to 2Z must be at least one. [Arb](form.log) finds .913642 at Z=16 and .600604 at 32. The [stress test](../spectral.md) is separate.

## What the same exchange does to moving matter

**Certified finite projection.** Keep [the two-sign model and definitions](../source/README.md). Copies of model.py and scores.py come unchanged from LAW-0203/memory. The unit photon pole alone leaves the original exchange. For the off-shell test take v=|p−q|²−(E−G)² and w the corresponding opposite line virtuality, both positive. Multiply the complete canonical interaction by F(L²(v+w)/2). In the competing prescription average the two F values. They agree whenever v=w. Read [pair.csv](pair.csv) endpoints as outward 10⁻⁹ ticks except the raw columns through L and final two Boolean gates. S and R are the gap and residue divided by their relativistic targets. The slope is dS/ds at zero with e²=s/8. Nominal s=1 iterates the projected interaction and omits other higher orders. Only the rest cost changes with action and depth. With free one-body energies the charged edge is √(4+P²). Cholesky preconditioning followed by interval diagonal dominance verifies positive definiteness below the free block poles. Arb brackets the susceptibility root and derivative.

At P=2 the shallow slope goes from +.02571702 to +.04276080 at L=.5, or +.04227607 on the competing rule. With L=1 it reaches +.08009539. Retaining the on-shell pole gives no correction. Including the off-shell residual makes the defect larger here. The shallow joint-rule gap scores at .5 are 1.013394, 1.040667, 1.065724.

### Joint action with the charged loop integrated through zero

**Exploratory, certified after [additional forecast](combined.md).** In the reduced Coulomb-dressed action add the normal-ordered number-conserving two-charge kernel (F−1) times the joint Born interaction on each pair, acting identically with spectators. It vanishes on one charge. Thus this particular gauged effective action has the original one-body loop, the same shift on both bound lines, the C-even source and a changed exchange. This choice makes no assertion that a retarded propagator alone specifies the vertex. It is not the result of replacing every internal photon in a covariant microscopic theory. Use the [sea-subtracted loop](../source/README.md) including both transverse terms and Gauss. Remove its virtual momentum grid entirely.

For radial variable k, x=p cos θ, y=k−x, e=√(1+p²), u=e²−x², l=√(u+y²), b=l+y, rationalize l+k−e=2k(l+y)/(l+k+e). Including k² measure the full integrand becomes [1−2xy−x²+(x+uy)/b]/(el). Its primitive apart from 1/e is

    (1−x²+u/2) log b − 2x l − x/b + u²/(4b²).

Subtract at k=0 from k=2 before integrating cos θ with measure 1/(64π²e). [SymPy and Z3](combined.py) check the primitive and denominators. Arb integrates the remaining analytic angle. A direct numerical 96×96 Gauss test agrees within 10⁻¹³ at five momenta. This includes the loop's infrared cell. The coincident *exchange* cell is still omitted. After rest subtraction the grid support margin excluding equality exceeds .00482169. No claim about arbitrary external charged momenta off this grid follows.

| P | Charged edge | Deep S,R at .5 | Shallow S,R at .5 | Shallow slope at 0 length → .5 |
|---|---:|---|---|---|
| 1 | 2.236193 | 1.001831, 1.000726 | 1.014849, 1.007118 | .010153 → .015651 |
| 2 | 2.828807 | 1.005573, 1.002306 | 1.046100, 1.022150 | .031291 → .048335 |
| 3 | 3.606169 | 1.009279, 1.003910 | 1.077613, 1.037218 | .052801 → .080895 |

The shallow P=2 gap score at .5 goes 1.042122, 1.046100, 1.043181 on 6×14, 10×26, 14×26. The local P=1 iterated result changes from a failure on the h=1/4 loop to 1.009645 here. Threshold sensitivity matters. On each of the 30 primary shells the normalized double-pole mismatches have overlapping narrow enclosures at L=0 and .5 and remain negative. A regular source vertex cannot remove these double poles. [Combined log](combined.log) gives 10⁻⁹ ticks for slope, threshold, energy, S, R in that order. Shell rows give lower ticks only. The interaction is an instantaneous restriction of an on-shell matching rule. Finite-wave stress, a conserved interacting boost generator, a local microscopic completion and continuum convergence are unresolved.
