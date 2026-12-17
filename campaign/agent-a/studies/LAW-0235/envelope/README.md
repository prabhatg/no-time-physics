# The radiation curvature ceiling over all mixtures

[Protocol](plan.md) · [Tightening](add.md) · [Agent B #504](https://github.com/prabhatg/no-time-physics/pull/504) · [Background and matrices](../../LAW-0233/scalar.md) · [Vacant predecessor](../../LAW-0234/envelope.md)

**Two is too high.** For p=.0086543123993 and the specified flat expanding two-radiation branch, the supremum over all mixtures and either observer satisfies

    1.99177230513 < sup C < 1.99177230515,     C=R_leaf/(3H_leaf²).

The limiting point has one vanishing load and a zero gravitational gradient determinant. The upper bound applies to all positive-lapse states with nonnegative radiation densities and positive definite principal gravitational K and G, even if disconnected from dilution. The lower witnesses approach the bound with positive loads. The [parent continuity argument](../../LAW-0234/envelope.md) also supplies the limiting sequence with the stricter kinetic signs along histories connected to dilution. Physical preparation and stability beyond these tests remain separate questions.

A second correction concerns the finite split e_L/e_R=.0001. Its point at E/p=1305.3, H_hub/m≈.56884 and C_L≈1.6288 **passes** the sign tests along the entire trajectory from dilution. B's comparison to .499909 uses a boundary for a different mixture. The trace ceiling concerns a dimensionless response. It does not impose the same Hubble-rate cutoff for every split.

## Reduction to two variables

Sort the positive scale ratios u≤v and write y=(u,v), c=p/(1−2p), x=3(H_hub/m)²=c(u³+v³−2)>0. Thus v>1. Nonnegative loads require x+3y(y−1)≥0. Write J=12y−9+2x/y, j=J_u, k=J_v, w=n/y the proper lapse ratio divided by y, and D=Ric_hub(e₀,e₀)/m². The background equations give

    J_i w_i=3+2D/y_i,    2D=x+6c−3c Σ y_i³ w_i,
    C_i=2−2D/(x w_i).

Define P=jk+3c(v²j+u²k)=det K/(u²v²)>0. Solving the three background equations gives

    d=2DP=(x+6c)jk−9c(u³k+v³j)
    M=P w_u=3k+9cv²+(x+6c)k/u−9cv³/u
    N=P w_v=3j+9cu²+(x+6c)j/v−9cu³/v.

These formulae avoid dividing by j, including at j=0. With W=(M,N), the normalized diagonal entries g_i=P G_ii/y_i² and off-diagonal h=P G_uv/(uv) simplify to

    g_i=W_i[4y_i−2x/(3y_i)+4c y_i²]−(1+c y_i²)P
    h=cuv(2M+2N−P).

We need M,N,g_u,g_v positive and F=g_u g_v−h²>0. In particular x<6u²(1+cu) from g_u>0, giving 1<3u+2cu² and u>.33. [SymPy and Z3 checks](algebra.py) test the algebraic steps.

## Compact domain and tails

Where both J are positive put β_i=3cy_i²/J_i. Then

    D=(x+6c−9c Σ y_i³/J_i)/(2+2Σ β_i).

* If x≥8, J_i>18 and J_i>x/y_i by minimization in y_i. Thus Σβ_i<3(x+2c)/x, so x/18<D<(x+6c)/2. From w_i=3/J_i+2D/(y_i J_i), w_i<2.
* If 0<x≤.001, the load and u>.33 imply u>.998, and v³=x/c+2−u³ gives v<1.05. Then 2.976≤J_i≤3.61 and Σβ_i<.023. Let A_i=9y_i³/[J_i(1+y_i+y_i²)]∈[.75,1.2]. Rewriting the lapse equation gives D/x=2[Σβ_i+(c/x)ΣA_i(y_i³−1)]/(1+Σβ_i)−1. The one possible negative weight obeys c(1−u³)/x≤c(1+u+u²)/(3u)<.011 when u<1. The signed sum with weights totalling one therefore lies between .745 and 1.205. Hence .4<D/x<3 and w_i<2.

Both tails give C_i<1.95. Between them v<10. For .33≤u≤.7 use independent coordinates (u,j) with −.02≤j≤50 by j>−3cu² from K_uu>0 and x≤8. Recover x=u(j+9−12u)/2. For .7≤u≤10 use (u,x).

## Interval certificate and active corner

[envelope.py](envelope.py) subdivides these two closed rectangles with 128-bit Arb arithmetic. The [counts](envelope.log) record splits, domain exclusions, kinetic/lapse exclusions, boxes with both C_i<1.99177, gradient exclusions and boxes contained in the corner. Every nonexcluded box is bounded by the ceiling or covered by the following local argument.

In the rectangle .509434≤u≤.509634, .057202≤j≤.057402, [corner.py](corner.py) uses interval first derivatives to verify

    ∂u C_left>0,   ∂j C_left<0,   (∂u+6∂j) C_left<0,
    ∂u F>0,        ∂j F>0,        C_right<1.99.

Here left denotes the u side. The left load requires j≥6u−3. On that line a unique F zero is bracketed at u★≈.5095337310944872, j★=6u★−3. For u≤u★, positivity of F requires j>j★ and hence C_left<C★. For u≥u★ the largest allowed value at fixed u lies no higher than the boundary j=6u−3, which decreases along that line. All comparison paths stay inside this rectangle. The [enclosure](corner.log) gives C★≈1.991772305139097 at H_hub/m≈.499909099708555. Both positive diagonal and kinetic pivots persist there. Holding u=u★ and increasing j infinitesimally gives strictly positive left load and gradient determinant, so this bound is sharp. Exactly empty radiation has no material clock on that side.

## Finite-ratio check

[ratio.py](ratio.py) adapts the [previous interval Newton code](../../LAW-0233/cert.py) for λ=e_L/e_R=.0001. With d=v−1 and u=1+zd, divide the load relation u²[x+3u(u−1)]−λv²[x+3v(v−1)]=0 by d. Strict interval Newton inclusion establishes a root with u>.64 and positive z derivative in each box for 0≤d≤3.82. The undivided relation has second u derivative

    2x+12cu³+6cu(u²−λv²)+36u²−18u>0

for u>.64 and 1≤v≤4.82, using x≥−c. Thus the positive-derivative root is unique and the boxes join. At d=0 the divided equation is linear. Monotone right loading and the [parent principal and all-wave sign tests](../../LAW-0233/certificate.md) are checked through d=3.82. [Endpoint intervals](ratio.log) at d=3.81940 and 3.81942 bracket E/p=1305.3 and give C_L>1.628. This verifies the comparison point without claiming a new peak location.

## Physical interpretation

In a flat leaf C=4+2Ḣ_leaf/H_leaf² with proper-time derivatives. C=2 gives zero acceleration at that instant. Sustained equality on an expanding interval means a linear scale factor and Einstein-equivalent total pressure ratio −1/3. The source radiation itself has ratio +1/3. The uniform gap rules out coasting and acceleration in this specific positive-sign radiation model. The proof assumes supplied proper times, metric lengths and the fixed action. A fundamental metric generating the same records remains allowed.

Run **bash replay.sh** with the study packages. The symbolic checks and eight Z3 exclusions plus one satisfiable control complement the interval proof. No numerical scan is used as a proof.
