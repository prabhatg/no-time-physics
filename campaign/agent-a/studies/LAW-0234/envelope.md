# Which sector sees the peak, and which bound fails first?

[Agent B #502](https://github.com/prabhatg/no-time-physics/pull/502) · [Arb proof](empty.py) · [Boundary values](empty.log) · [Physical mode audit](auditflow/README.md) · [Epochs](epochs/README.md)

## Three different bounds

B independently reconstructed the two previous maxima from the formulas. The larger positive curvature occurs on the side with less conserved radiation in the tested mixtures. In the reference example e_L/e_R≈.008678 but ρ_L/ρ_R≈.067 at the peak. In the .0001 comparison the proper ratio is about .282. The distinction matters because the local scale ratios also change. We do not assume global monotonicity over mixtures.

The [Higuchi inequality in de Sitter and its cosmological extensions](https://arxiv.org/abs/1308.1647) motivate checking the actual helicity-zero action. A constant mass comparison to 2H² alone is insufficient on this branch. The two lapse ratios differ and there are two dynamical radiation fields. Use the canonical and [principal matrices](../LAW-0233/scalar.md) in hub units. The following are quadratic criteria for this action. They do not imply positivity of a quantum Hilbert space in an arbitrary evolving background.

1. **Short-wave helicity no-ghost inequality.** Complete the two positive radiation squares. In the remaining kinetic form the positive prefactors and invertible diagonal changes leave K=diag(y²J)+3c YYᵀ. This is the same K that solves the temporal link constraint in [the direct evolution](dynamics.md). With h=H/m, define zᵢ=yᵢ^(3/2). Congruence by diag(1/√y)/√3 gives the explicit mass and enthalpy test

       diag[y−2h²+(ρ+P)y²/p] + c z zᵀ > 0.

   Here ρ,P are in M²m² units. Indeed yJ=3y−2x+4Ry² for R=ρ/p, x=3h² and P=ρ/3. In the proportional unit-ratio, vanishing-enthalpy expression the two eigenvalues become 1−2h² and 1/r−2h², r=1−2p. This is a check of the algebra. The tuned vacuum in this study is flat. An arbitrary de Sitter solution cannot be inserted into its equations. The [Lean identities](Flow.lean) check the Jacobian, determinant and quadratic reduction. For y>.5 and R≥0 the two J are positive. Both previously certified histories stay in this region until gradient failure. Consequently the principal kinetic test **does not** coincide with or precede their long-wave sign change. The hypotheses of that proposed equivalence fail.

2. **Kinetic sign at all nonzero momenta in the specified variables.** Retaining the radiation momenta gives the stricter test S₀+q²S₁+q⁴C⁻¹>0 from the [inertia derivation](../LAW-0233/scalar.md). Since S₁ and C⁻¹ are positive up to each first kinetic boundary, this reduces there to testing S₀≥0 in the q→0 limit. If S₀ is indefinite the small-q form fails by continuity. [Prior intervals](../LAW-0233/certificate.md) put the first boundaries at H/m≈.486667 and .186641. Neither is .707. A zero of the momentum Hessian in this canonical chart is a different event from a vanishing principal helicity kinetic term. A time-dependent canonical transformation can change kinetic signs. [Counterexamples and interval checks](auditflow/README.md) locate every such failing mode before gradient loss outside the local Hubble radius in all three metrics.

3. **Gradient test.** The gravitational spatial matrix G must be positive with K>0. It can fail before either kinetic test as the L radiation is removed. The coupled off-diagonal gradient term grows with the relative lapse. A finite maximum obtained by stopping only at the first kinetic boundary could include a gradient-unstable region.

## Limit of the connected positive-sign envelope

Hold p fixed. Approach e_L/e_R=0 from positive ratios on the branch connected to dilution. At zero ratio the left density disappears and the remaining background is conveniently parameterized by u=y_L decreasing from one. With v=y_R,

    x=3u(1−u),    v³=x/c+2−u³,    E/p=v²[x+3v(v−1)].

Thus H/m≤1/2 on this edge. The bound follows by completing a square and is checked in Lean. At u>.5 both x and v increase as u decreases. The empty-leaf Hubble ratio limit need not continue the trend at .0001. The right loading is monotone.

For the continuous check define f=1+v(v−1)/[u(1−u)], bᵢ=3c yᵢ²/Jᵢ, g=−x′/x=4b_R f/(1+b_L+b_R) and D=x(g/2−1). Use wᵢ=(3+2D/yᵢ)/Jᵢ, L=(0,3f), C_L=2+(2−g)/w_L. The apparent ratio at u=1 is removed with (v−1)/(1−u)=(3u/c+1+u+u²)/(1+v+v²). The remaining matrices are exactly those of the parent certificate, evaluated in the one-sided limit. The L fluid's own kinetic coefficient is lost at zero density. There is no literal fluid clock on the empty leaf.

[empty.py](empty.py) checks the positive pivots, lapses, first minors and determinants of S₀ and S₁ and first minor of G. The sign of det G reverses inside the following u bracket. On the bracket through .511, Arb first-order series on closed intervals verify that det G increases and C_L decreases with u. On [.511,1] a subdivided cover proves det G>0 and C_L<1.991. The first trial interior ceiling 1.990 failed because C_L near .511 is slightly larger. The revised 1.991 ceiling remains strictly lower than the boundary value.

| Limiting value at first gradient zero | Enclosure |
|---|---|
| u | [.50953373109,.50953373110] |
| E/p | [910.205134920,910.205134923] |
| H_hub/m | [.4999090997084,.4999090997087] |
| Supremum of positive C_L | [1.99177230513,1.99177230515] |

These bounds use the Arb endpoint intervals and monotonicity. The limiting result also needs a continuity argument. At fixed u the derivative in v of u²[x+3u(u−1)]−λv²[x+3v(v−1)] at λ=0 is 3cu²v²>0. The implicit solution therefore continues smoothly for small λ on this compact arc. Both x and the right load vanish at u=1 with simple zeros, so the divided ratios extend smoothly there. The load remains monotone. All strict sign margins on closed subarcs persist, and the simple det G zero continues by the implicit function theorem. The separated interior ceiling and negative peak-side derivative persist too. This gives the limit of the supremum **before first sign failure on the connected branch**. We have not bounded its convergence rate or classified disconnected branches. The upper value lies at a marginal characteristic and is approached from the positive side. It is a mathematical limit, with no detector claim.

The link drives the lighter leaf even as its stress tends to zero. On the regular branch C_L>1 also excludes a spatially flat Einstein model with nonnegative total pressure and zero vacuum term. At an interior maximum above one, [the adiabatic derivative obstruction](rival/README.md) extends to mixtures of separately conserved stable barotropes plus a constant vacuum. An independently evolving scalar or arbitrary anisotropic stress can evade those restrictions.
