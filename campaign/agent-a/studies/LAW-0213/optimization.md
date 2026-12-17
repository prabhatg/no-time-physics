# Minimizing the ratio over measurable filters

[Linear duality](duality/README.md) · [Root](optimum.log) · [Near interval](loss.log) · [Far interval](far.log) · [Lean](Joint.lean)

**Certified under H1/H2, with analytical reductions.** In tower units H1 is n=ρ=∫t dS, H2 is k_c=C n^(1/4), C=.0652038379215 exactly in this test. Use the [five-group table](../LAW-0211/gravity/README.md), its 15 aggregated rows and freely measurable common current and stress filter fᵢ∈[0,1] per row. The fixed Z=4π×137.036 here has no Maxwell subtraction. This calibrated exercise has a collider problem and does not satisfy the separate Maxwell requirement. For t>a, v=1−a/t, β=√v, use

    T=β³(j+hv),    r=(c+dv)/[(t−a)(j+hv)],    dμ=T dt
    ∫f dμ=B−P,    ∫fr dμ=Z,    B=8 ln(2)/3,    P=1/3
    dS=P 1_[0,1] dt + f dμ,    M_P²=B/(2π)
    W_f(Q)=∫K(t,Q)dS,    K=12Q²/[(t+Q)(t+4Q)].

Matter integrals sum over rows. The unique positive solution W_f(Q_f)=B/20 defines k_g=√Q_f by strict monotonicity and the limits 0,3B. Minimize R=k_c/k_g. Infinite first moments cannot lower it. Agent B's improved linear dual value 1.4779583745 at w=6 and g=15.758314 and k_g<.118 M_P give the approximate 12.3% floor. [The continuum LP](duality/Strong.lean) proves strong duality under crossing hypotheses. [Arb](duality/interior.log) places the attained min ρ in (1.477983883279,1.477983883282). A strict point and budget neighborhood exist, while uniform lower slack would demand infinite mass. At this optimizer R is about 1.1692002306. Maximizing the denominator independently wastes information.

## A stationary selector

For Fᵢ=1 below each unknown upper edge uᵢ, write s=ρ(F). Solve the two budgets, W_F(Q)=B/20, 2Ls=Q W_F′(Q), and 15 switch equations

    Φᵢ(uᵢ)=0,    Φᵢ(t)=K(t,Q)+L[t+w(g−rᵢ(t))].

The last scalar equation matches the derivative of W_F(Q√(ρ/s)) with respect to ρ at s. Integrals in [optimum.py](optimum.py) use β as variable, 2 atanh β=log[(1+β)²u/a], and the same identity for β/√(1+a/Q). Taylor coefficients to order two give both derivatives. [solve.py](solve.py) supplies the moment primitives. All thresholds and edges use tower units.

The fitted extra mass from the parent is tightened by opposite charge signs inside its old bracket at relative offsets ±10⁻³². For uniqueness, translate the extra row to x=t−a∈[0,12/g]. Its shear decreases with a at fixed x and its charge/shear ratio 12/x exceeds g in the interior. Hence Z_a/B_a>g with B_a<0 for the varying contributions. At fixed a the moving edge ratios are ≤g, so Z_g/B_g≤g with B_g<0. At constant shear the charge decreases strictly with a. This refinement changes no input. Straight interval evaluation with the initial uncertainty and a wide Newton box gave a useless Lipschitz estimate above 6000.

**Arb.** Let Y denote these 19 residuals, D the point preconditioner from the inverse midpoint Jacobian. On the closed infinity box of radius 10⁻²², x↦x−DY(x) has displacement at center below 8.24×10⁻²⁹ and derivative norm below 6.4×10⁻⁸. It maps the box into itself and contracts. DY′ is invertible by the norm bound, so D is invertible too. The fixed point solves the actual equations. The bounds hold with interval-valued inputs for each fixed underlying table.

| Quantity | Value rounded |
|---|---:|
| w, g | 5.715642471976, 15.72814616482 |
| L, Q | .029603712803, .00378296174683 |
| s | 1.478778036760 |
| k_c/M_P, k_g/M_P | .132568928067, .113398892321 |
| R* | 1.169049585533 ± 5.4×10⁻¹⁴ |

## Why unrestricted filters cannot do better

For 1.477≤ρ≤1.5 set x=ρ−s and Qρ=Q√(ρ/s). Then |x|≤.023 and Qρ≤.00382=qₘ. It suffices to prove W_f(Qρ)≥B/20, since the trial momentum is k_c/R*. Denote the moving kernel by Kρ. It is proportional to ρ/D with D=a₀+b₀√ρ+c₀ρ, coefficients nonnegative. With v₀=ρD′/D in [0,1],

    0≤ρKρ′/Kρ≤1,
    −ρ²Kρ″/Kρ=2v₀(1−v₀)+ρ²D″/D≤1/2.

Taylor's bound integrated for F gives W_F(Qρ)≥B/20+Lx−c₁x² with c₁=(B/20)1.5/(4×1.477³), using Kρ≤(1.5/1.477)K_s throughout. A fourfold coarser curvature bound was insufficient.

Take α=.055, δ=f−F and e=Kρ−K_s−αxt. Exact budgets give

    ∫δKρ dμ=−Lx+αx²+∫δ(Φ+e)dμ.

On each row Φ′(t)≥L+m/(t−a)², m=Lw low−4qₘ>0. Indeed −∂ₜK≤4Q/t² and −(t−a)²r′≥low. Use d/h for pure scalar, (c+d)/j for h=0 and .95c/j for heavy Dirac. In the last case k(v)=(1−v/3)/(1−.4v)≥1 and k′≤5/27 imply k−v(1−v)k′≥1−5/108. Integrating from u gives

    |Φ|≥|t−u|[L+m/((u−a)(t−a))].

Thus δΦ=|δ||Φ|, so δ(Φ+e)≥−[|e|−|Φ|]₊. Set p=u−a, l=a+.8p, r₊=a+1.2p. Everywhere |e|≤|x|[K(t,qₘ)/1.477+αt]. Left of l use |Φ|≥m/(4p) and K≤3. Right of r₊ use |Φ|≥m/(6p)+L(t−u) with L>α|x|. [loss.py](loss.py) verifies all margins. On the remaining strip the positive part is bounded by

    [V|x|−M|t−u|]₊,    V=K(l,qₘ)/1.477+αr₊,    M=L+m/(1.2p²).

Its area is V²x²/M. Multiply by β(r₊)³(j+max(h,0)) and sum. The total is below .026632x². The gain α−.026632−c₁ exceeds .01761. At x=0 equality requires f=F almost everywhere since all switches have zero measure. [Joint.lean](Joint.lean) proves the triangle integral, switching inequality, integrated comparison, curvature inequality and strict gain. The kernel differentiation, assignments and specialization of these estimates are analytical.

## Removing the upper rate cutoff

[far.py](far.py) applies [the parent chord and tail derivation](../LAW-0212/dual/README.md) at R=1.16905>R*. For the lower reference selector w=5.85179884, g=15.751021 the linear dual D>1.477. On [1.5,2] subtract .02(ρ−D) and the integrated positive part of K₂−.02[w(r−g)−t] on the selector. Here K₂ uses trial Q=(C/R)²√2. This bounds loss from deleting any material, since the integrated dual slack is ρ−D. The remaining lower bound is concave. Its two endpoint margins exceed .000167 and .00370. For ρ≥2 the [light-row surplus estimate](../LAW-0211/gravity/README.md) at g=16.052 and weight .25 exceeds threshold by .00790 at 2, and the kernel only increases thereafter. Thus the stationary solution gives the **global minimum**, with the exact value specified implicitly by the contraction. Arb encloses the value. No end-to-end Lean proof of the numerical specialization is claimed.
