# An arbitrary number of charged fermions cannot hide both responses

[Design](plan.md) · [Lean](Bound.lean) · [Arb numbers](bound.log) · [Independent quadrature and finite differences](kernel.py) · [Z3](tests.py)

**Analytical statement.** Consider canonical Dirac weak doublets of hypercharge magnitude 1/2, any finite flavor dimension, masses M(X)=A+XB on the real ray of Φ=X+iY. A and B can be complex. Work in the electroweak symmetric phase with identical vector generators in flavor space. Assume A singular and every singular value at f at least m. Exact nonzero winding of the determinant enforces singular A by phase covariance at Φ=0. The converse is unnecessary. Use GeV, f²=.938272 × 2.435×10¹⁸, m=1100, G=1555850, H²=G⁴/(3 M_Pl²), reduced M_Pl=2.435×10¹⁸ and B₀=16π². The fitted tree curvature has magnitude .052662 H².

Compare two coefficients, holding renormalized parameters fixed. U is the explicit one-loop curvature derivative per ln μ² in units H² from these fermions. V is the largest absolute mixed gauge curvature remaining in units H² on three samples after a single arbitrary affine matching in the independent squared mass s of D₂. Samples are s₀(1−r), s₀, s₀(1+r), r=.01. Only the diagram with a doublet loop and a D₂ loop enters V. At g_Y=.36 and √s₀=10 PeV,

    max(U,V) ≥ 548.58.

These are two different sensitivities. They do not add. The inequality says nothing definite about a fully matched mass at one point. Running counterterms cancel explicit scale dependence in a physical prediction. A change of the spectrum between samples, non-affine subtractions, extra diagrams, or a complete symmetry cancellation can evade the comparison.

## One-loop scale response

Put D=A†B+B†A, N=tr B†B and P=tr(A†A B†B)+tr(D²)/2. For a unit right null vector e of A,

    N ≥ ||B e||² = ||M(f)e||²/f² ≥ N₀ = m²/f².

The left null space obeys the same bound with B†. Two independent null vectors give twice this norm. A flat light onset with zero projected block between the null spaces also requires at least 2N₀ because the left and right contributions have disjoint support. This follows by eliminating the invertible block at first order. If all nonzero origin singular values are at least h, the right null column must land in the massive left block, giving P≥h²N₀. Here one may interchange A,B with A†,B† by tracing the square of M M† instead of M†M.

With F=M†M the [one-loop potential](https://arxiv.org/pdf/hep-ph/0111209) is −d tr[F²(ln(F/μ²)−3/2)]/B₀ for d=2. The coefficient of X² in tr F² is 2P. Thus U=4dP/(B₀ H²). For a flat onset, U≤.052662 would require h≤.80411 GeV as a lower gap assumption. Taking h=1100 GeV already gives U>98551. The next step avoids assuming any origin gap.

## The flavor sum inside the full polarization

At t>0 expand the log determinant of t+F with R=(t+A†A)⁻¹. Its X² coefficient is

    L(t)=tr(R B†B)−tr(R D R D)/2.

Use a constant singular basis of A. For each ordered pair i,j take a,b equal to the corresponding squared singular values, x=|Bᵢⱼ|², y=|Bⱼᵢ|² and h=|Dᵢⱼ|²≤2(ax+by). Average the two directions before summing all ordered pairs, including the diagonal. Contributions to N, P and Δ=N−tL are

    (x+y)/2,   (b x+a y+h)/2,
    [b(t+a)x+a(t+b)y+t h] / [2(t+a)(t+b)].

Direct comparison of the nonnegative terms gives 0≤Δ≤2N and tΔ≤P, hence Δ≤√(2NP/t). [Lean](Bound.log) proves these comparisons for arbitrary finite lists of such links. SVD and log determinant differentiation are analytical inputs. No positivity of L was assumed. At A=√(3t) I with nonzero Hermitian B, tL/N=−1/8. The complex [numerical test](kernel.log) independently shows a negative response.

Use the [parent conventions](../LAW-0263/matching.md) and [transverse polarization integral, §6.7](https://itp.uni-frankfurt.de/~hees/publ/lect.pdf). Diagonalization at fixed X leaves the vector vertices unchanged. With uniform x,y in (0,1), u=x(1−x), v=y(1−y), z the Euclidean momentum squared and t=uz, each bubble integrates 8g²T/B₀ times u ln[μ²/(m²+uz)] for a single mass. The light derivative gives −2uL(t), the heavy double s derivative gives v/(s+vz)² with common prefactors removed. Multiply by −3/2 from the gauge determinant and z dz/B₀. For C=∂²_X V_mixed at zero,

    C″(s) = 192 w E[tL(t)]/(B₀³ s),     w=g_Y⁴/6,
    dPr = dx dy s v dz/(s+v z)².

The factor u cancels against t/z in this expression. The differentiated integral is absolutely convergent since |tL|≤N. The formula uses local renormalization with the same subtractions across s. With w′=vz/s, the inverse square root moment factors into three elementary integrals,

    √s E[t^(−1/2)] = ∫u^(−1/2)dx ∫√v dy ∫dw′/[√w′ (1+w′)²]
                    = π × π/8 × π/2 = π³/16.

## From a continuous bound to three masses

The second difference equals the integral of C″ against the triangular weight of height r s₀ and support between outer samples. An affine subtraction cancels. Four times the maximum residual dominates the signed difference. Integrating 1/s exactly and using s_min=s₀(1−r) in the loss gives

    n=N/N₀ ≥ 1,  q=B₀ H²/(4d N₀ s_min),  a=√2 π³/16,
    V₀=192 w N₀ s₀ [(1+r)ln(1+r)+(1−r)ln(1−r)]/(4 B₀³ H²),
    V ≥ V₀ [n−a√(n q U)].

Set k²=max(U,V)/(n V₀), ε=a√(qV₀). Then k²+ε k≥1 and max(U,V)≥V₀[2/(√(4+ε²)+ε)]². Lean proves the normalized exclusion below the positive root. [Arb](bound.py) evaluates the expression and [Z3](tests.log) checks slightly loosened rational thresholds independently.

| √s₀ | g_Y=.32 | .36 | .41 |
|---|---:|---:|---:|
| 10 PeV | 342.48 | 548.58 | 922.92 |
| 37.123 PeV | 4719.78 | 7560.14 | 12718.99 |

Entries round the lower bounds down. The independent [seven-doublet construction](chain/README.md) matches the entire normalized S₁ determinant, the light mass and cold slope, and even flattens the light onset. Its heavy states give U≈6.83×10⁹. A full [supersymmetric rival](partner/README.md) can instead cancel the sum on a flat branch. Realizing that branch with inflationary energy, soft breaking and the observed spectrum is open.
