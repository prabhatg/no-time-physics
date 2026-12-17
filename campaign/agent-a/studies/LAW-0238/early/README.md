# A radiation past fails across the two-parameter plane

[Design](plan.md) · [Empty leaf and numerical checks](added.md) · [Finite benchmark](finite.md) · [Sign box](box.md) · [Parent principal symbol](../../LAW-0237/center.md)

**Analytical result conditional on the principal action.** No fixed pair of finite A,B in the identical-link family supports a regular expanding past of arbitrarily high material radiation density with positive scalar inertia and gradient energy. With nonzero conserved radiation on both leaves, any branch reaching unbounded density has both squared gravitational scalar speeds approaching −1/15 in the hub frame. An exactly empty second leaf changes one limit to −3/5. The obstruction concerns classical homogeneous equations extrapolated to this regime. It supplies neither a universal finite reheating bound nor an observational exclusion of heavy gravity.

## Reduction at a homogeneous event

Use spatially flat expansion, no hub matter, positive lapses and spatial scales, the dynamical branch, separate conservation and J,W>0. No assumption of equal radiation amounts is needed. Use p=.0086543123993 and c=p/(1−2p) in the numerical checks. The limit works for any fixed c>0. Write y_i=a_i/a_hub for scale factors here, n_i=dτ_i/dτ_hub, r_i=n_i/y_i and X=3H_hub²/m²>0, D=Ric_hub,00/m² in proper components. Set C=1−2A+B and L=A−B. Then

    f(y)=C(y³−1)+3L(y²−1)+3B(y−1),
    g(y)=3C(1−1/y)+3L(1−1/y²)+B(1−1/y³),
    J=C+2L/y+B/y²,    rW=rC+(1+r)L/y+B/y²,
    X=c Σ f(y_i),     ρ_i=X/y_i²+g(y_i),     H_i=H_hub/y_i.

Matter density is in pM²m². Conservation gives E_i=ρ_i y_i⁴=I_i/a_hub⁴ for fixed I_i≥0. Assume I_L>0. Define

    R_i=y_i J_i/X,   F_i=y_i²g_i/X,   q_i=√(c y_i³ J_i/X),   V_i=r_i W_i/J_i,    d=D/X.

These q_i are weights, not wave numbers. The proper acceleration equations give the exact closure

    d=−1+(3/2) Σ q_i²(1−r_i),    r_i(2+4F_i+3R_i)=2d+3R_i.

Apply the same congruence diag[(y_i J_i X)^(−1/2)] on both sides of K and G. Differentiation of the parent residuals at fixed matter stresses, imposing the homogeneous background **after** differentiation, gives

    K̂_ij=δ_ij (3R_i+2d)/r_i +3q_i q_j,
    Ĝ_ij=δ_ij [R_i(4V_i−r_i)−4V_i/3+2d/3]+q_i q_j(2V_i+2V_j−1).

[SymPy](checks.py) verifies the hub derivatives, closure and both diagonal and crossed terms. This checks the algebra given the [central symbol](../../LAW-0237/center.md), supported by the parent [homogeneous ADM comparisons](../../LAW-0237/adm/README.md). It does not independently derive the full constrained action. The congruence preserves the generalized speeds and inertia at every finite regular event.

## Why the cubic coefficient controls the past

Consider a sequence going into the past with unbounded visible density. The hub scale is bounded above by its current value, so E_L is bounded below by a positive constant. If Y=max y_i stayed bounded then X would too, and diverging ρ_L would require y_L→0. But E_L=X y_L²+y_L⁴g(y_L) would tend to zero. Thus Y→∞. This argument also covers a finite nonzero limiting hub scale.

If C<0 the cubic forces X negative. If C=0 then 2L+B=1. Positive J at the largest y requires L≥0 in the limit, and g(∞)=1+L>0. Thus the largest leaf carries radiation and its E grows at least as Y⁴. Since X=O(Y²), any other leaf with y=o(Y) has E=o(Y⁴), incompatible with a strictly positive fixed amount ratio. All occupied densities are then bounded. Hence only C>0 can work.

For C>0 one has X of order Y³ and E at the largest leaf of order Y⁵, forcing a_hub→0. If χ=I_R/I_L>0, a smaller y=o(Y) is again impossible. Both E_i are asymptotic to X y_i² and y_R/y_L→√χ. Then R_i,F_i→0 and q_i²→y_i³/Σy_j³ in the sense of vanishing difference. The closure is linear in d after eliminating r_i. Its limiting coefficient on d is 5/2, so d and both r_i tend to 1/5 without assuming bounded lapse ratios in advance. Then V_i→1/5. Writing z=(1,χ^(3/4))/√(1+χ^(3/2)) gives

    K̂ → 2I+3zzᵀ,          Ĝ → −(2I+3zzᵀ)/15.

Both scalar gradients therefore fail at finite points before the formal limit, unless regular continuation already fails. A ratio approaching zero with the density is a different model if it requires changing the conserved amounts.

**Exactly empty R.** The equation X=−y_R²g(y_R) rules out any subsequence y_R bounded away from zero since the right side would be O(Y²). For y_R→0, X→∞ requires B>0 and y_R asymptotic to B/X. Then F_R=−1, R_R→1 and q_R→0. The right closure denominator tends to 1. The left and hub equations still give r_L,d→1/5, and r_R→17/5, V_R→1. The limiting matrices are diag(5,1) and diag(−1/3,−3/5). This conditional argument requires no assertion that such a branch connects to a regular late vacuum.

## A finite sufficient condition

For both occupied leaves suppose R_i≤.01, |F_i|≤.01, |V_i−r_i|≤.01 and |Σq_i²−1|≤.01. [Z3](checks.log) gives 14 unsatisfiable checks across the limits and finite tests. If d≤.18 then each r_i<.20, contradicting the weighted closure. The first attempted bound .21 was too weak, with d=23/128 and Σq_i²=127/128 satisfying the relaxed inequality. If d≥.22 then each r_i>.21, also inconsistent. Thus .18<d<.22, .17<r_i<.24 and .16<V_i<.25. The diagonal part of K̂ is positive and that of Ĝ lies below −.055. For any real unit vector u let b=q·u and t=Σ q_i(V_i−.2)u_i. Cauchy gives t²≤1.01×.05². The remaining Ĝ form is 4bt−.2b²≤20t²≤.0505. Hence Ĝ is strictly negative definite throughout this box. This condition is sufficient and conservative.

[110-digit numerical tests](test.log) on A=B=0 at χ=1 and 4 and on A=0,B=4 with an empty right leaf agree with the limiting matrices to within 7×10⁻⁶ at y_L=10⁸. At y_L=1.01 and χ=1 the trace case gives two positive squared speeds. These are local checks at selected roots. They do not certify continuity through all intermediate densities.

## A finite obstruction before H=m in the original link

For A=B=0 and equal amounts take the symmetric history y_L=y_R=y≥1. The [exact polynomial root isolation](finite.py) checks positive lapse and both kinetic eigenvalues throughout, and one zero of each gradient eigenvalue. X=2c(y³−1) and ρ=X/y²+3−3/y increase along this past sequence. The [brackets](finite.log) establish the ordering.

| Event | y | H_leaf/m | ρ per leaf |
|---|---:|---:|---:|
| Even scalar loses gradient | 4.663016 | .164643 | 2.43796 |
| H_leaf=m | 170.32403 | 1 | 5.98239 |
| Odd scalar loses gradient | 338.89004 | 1.41056 | 8.96018 |

The first calculation inadvertently used rW in place of W in the unscaled diagonal, predicting a spurious odd zero at y≈1.740. The [independent symbolic derivative](checks.py) and retained wrong-factor control show the discrepancy. The earlier [A=1,B=−1 candidate](../../LAW-0237/condensate/README.md) never reached H=m. The trace model reaches it algebraically, after the even scalar has failed the principal test.

For m=20 meV and M=2.435×10²⁷ eV a thermal conversion T⁴=30ρ p M²m²/(π²g_*) with g_*=106.75 yields about 1.093 TeV at first failure. This conversion exceeds the nominal gravitational scale near 45 MeV. No thermal calculation above that scale or accessible band of growing modes is established. A finite reheating temperature, additional hub matter, unequal couplings, nonconserved radiation, a transition out of this branch or modified high-energy equations require new tests. Proper durations and spatial scales are metric inputs. A fundamental metric with equal records is allowed.

[Lean](Early.lean) checks five conditional results including limiting closure, the two-dimensional projection bound and the strict finite margin below −.0045. The asymptotic analysis and action interpretation remain outside the kernel. Run bash replay.sh with the study dependencies, or add --skip-lean to omit compilation.
