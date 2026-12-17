# An exact obstruction and its weak-field limit

[Protocol](plan.md) · [Additional assumptions](added.md) · [Action](../LAW-0230/gravity.md) · [Lean](Screen.lean) · [Z3](checks.py) · [Moving center](escape/README.md) · [Independent force test](strengthen.py)

The model is the three-site Einstein tree on the identity branch, in 3+1 dimensions with signature −+++. Each leaf i has a separate matter action and the link potential tr S−3−det S, with S²=g_i⁻¹g_C. Hold p=.0086543123993, r=1−2p, c=p/r, M²=1/(8πG), and m²=s. Set the speed of light and ℏ to one. Here c denotes only a share ratio. This orientation of the link matters. The variations in the leaf and hub equations are (tr S−3)I−S and S/det S−I respectively. The latter enters with coefficient c. No material hub source is present. The hub is dynamical, so a [fixed reference metric result](https://arxiv.org/abs/1401.0497) alone cannot decide this case.

## A center without a static boundary condition

Use hub-to-leaf positive lapse and spatial ratios a_i,b_i at the common smooth center. Put T_i=(ρ_i−3P_i)/(pM²m²). In units m² let X,Y be the hub Einstein density and isotropic pressure. With b=b_L, a=a_L, z=b_R,

    X=c(b⁻³+z⁻³−2),   Y=c[2−1/(ab²)−1/(a_R z²)].
    T_L=12−3a−9b+b(2b−a)X−3abY.

To get the last line use the [central Bianchi identity](escape/README.md) R_L=b² R_C−2b(a−b) Ric_C(e₀,e₀), R_C=X−3Y and 2 Ric_C(e₀,e₀)=X+3Y. The identity is local and includes a relative shift derivative. The right equation interchanges the leaves.

Take a continuous family from unity, both a_i in [.5,1.5], T_R=0 and T_L≥0 throughout. This is continuity of central data across a family, distinct from radial continuity of a static solution. At z=.75 the right trace would be strictly positive using X≥−.018, Y≤.018. Thus z>.75. For 0<b≤2 write U=z⁻³≤3 and V=1/(a_R z²)≤4. The X,Y contribution becomes

    c[(5b−a)/b²+b{(2b−a)(U−2)+3a(V−2)}].

The first term inside the brackets is ≤12.5 by completing the square. The braces are ≤33. Hence T_L<11−8b. In particular b cannot first reach 2. The bound T_L<11 therefore persists. The [disconnected rival](escape/README.md) shows why the continuity and lapse assumptions matter. A positive square root alone supplies no such ceiling.

## A radial obstruction independent of central parameter continuation

Assume a static spherical domain with regular center and conserved matter, no flux, empty R, no horizons, and strictly increasing areal radii. With a stationary regular flux the integrated luminosity would be constant and vanish at the center. In a static diagonal leaf frame its mixed Einstein equation therefore sets the mixed link entry to zero. The symmetric positive root makes the hub diagonal too. Static coordinate time is common up to normalization. This argument does not force a time-dependent exterior to be diagonal.

Write the line elements as −Q²dt²+dR²/W²+R²dΩ² on each leaf and −q²dt²+dU²/Z²+U²dΩ² on the hub. Define b=U/R, a=q/Q, D=W/Z, A=4D/(1+D). The radial eigenvalue is D dU/dR. Use z for the other b. Require W,Z∈[.99,1.01] from the center through the comparison radius on both leaves, and both a_i∈[.9,1.1]. Define dimensionless quantities

    h=(1−W²)/(mR)²,   x=(1−Z²)/(mU)²,   P=P_radial/(pM²m²),
    L=∫₀ᴿ ρ(s)s²ds/(pM²m²R³),      y=c[2−1/(ab²)−1/(a_R z²)].

Here ρ is physical local density and L equals one third of the mean coordinate-volume density in the given units. Assume 0≤P≤.03L and ρ≥0 on L. The construction works for smooth matter, with no anisotropy needed. In the isotropic case support also requires dP/dR=−(ρ/(pM²m²)+P)d ln Q/dR.

The integrated time equations, with no point mass constants, are

    h=L+jb−1,       x=(c/3)[i/b³+i_R/z³−2].

Indeed the leaf interaction integrand is R²(D U′+2U/R−3) and the hub contribution before subtracting unity is U²/(D U′ b²) dU=R²dR/D. Thus j=1+∫R²(D−1)dU/(R²U) with endpoint values in the denominator, and i=3∫R²dR/D divided by the endpoint R³. Positive slopes give i,j∈[.97,1.03]. No smallness of b or U′−1 was used.

Radial conservation div S=d tr S gives a ∂_U ln q+2/R=D(∂_R ln Q+2/R) after cancelling U′. The two radial Einstein equations give 2W²∂_R ln Q=m²R(h+P+3−a−2b) and 2Z²∂_U ln q=m²U(x+y). Use (Z−W)(Z+W)=m²R²(h−b²x) to obtain

    (A−1)(L+jb−1)=P+3−a−2b+E,
    E=(A b²−a b D)x−a b D y.

Enter from an outer shell with b_L<2, b_R>.65. In the R equation at z=.65 the coefficient of x is positive. With x≥−.006, y≤.018, L_R=P_R=0 the left side is strictly smaller than the right. This forbids that first crossing. Until b reaches 2, put B=i_R/z³−2∈[−2,3], V=1/(a_R z²)∈[0,3]. Then

    E/c = [(Ai/3+D)b−aDi/3]/b² + b[(Ab−aD)B/3+aD(V−2)].

[Z3](checks.log) bounds Ai/3+D≤1.74, aDi/3≥.28 and the second bracket by 7.5. [Lean](Screen.lean) bounds the first fraction by 3. Thus E≤.027+.068b. With .96≤A−1≤1.04 this gives

    .93L ≤ 3.2−2.8b,    hence b<2 and L<3.5.

Consequently there is no first crossing of b=2 and the load bound applies throughout the connected domain. This is an exact necessary condition within the stated box. It survives large spatial strain. It does not require an asymptotically flat infinity, and it cannot be used where there is no such outer shell or where hub or R fields leave the box. A short quasi-static timescale estimate cannot prove exact stationarity.

For a uniform body write ε=GM_body/(p R_s), so L_s=2ε/(mR_s)². At ε=2.12×10⁻⁶ and R_s=6.957×10⁸ m the shell bound requires m>3.12×10⁻¹⁹ eV. Separately T_L=3L_s(1−3P/ρ) with P/ρ≤.01 and the central family bound require m>3.00×10⁻¹⁹ eV. These numbers use the stipulated G/p calibration. The [table](star.log) varies R_s and m. In particular 1.36×10⁻³² and 3.17×10⁻²⁸ eV demand loads of 1.84×10²⁷ and 3.39×10¹⁸. A factor of order unity change in fitted GM cannot bridge these gaps. The 4.23×10⁻¹⁵ eV case is outside the near-zone approximation at the surface. See the [independent orbit test](windows/README.md).

## Static decoupling limit and first turning point

Take M→∞, m→0 with Λ₃³=m²M√p and source stress divided by M√p fixed, p fixed. A canonically normalized leaf metric perturbation enters as h_i/(M√p), the hub as h_C/(M√r). In the longitudinal radial map U=R+∂_Rπ/Λ₃³, the leaf mixing scale follows from pM²m²/(M√p)=Λ₃³. The hub mixing coefficient in these units is √c. Flat pure Hessian terms are total derivatives, while hub response in its own coordinates retains the inverse map. This power counting supplies a nominal scale, not a scattering or redressed cutoff. The [star table](star.log) sets M√p=2.435×10²⁷ eV in that column. For a long-distance laboratory normalization M=2.435×10²⁷ eV multiply the column by p^(1/6). The [short-window calculation](null/windows.md) uses the latter choice.

Equivalently take weak potentials and m²R² of order ε at fixed L and fixed regular radius ratios. For hydrostatic support P=O(εL). Set a,D,i,j→1 in the exact equations, retaining arbitrary b. Errors in these dimensionless equations are O(ε) on compact regular portions at fixed load. The expansion need not be uniform near a singular Jacobian, through cancellations or at R≈1/m. This is a static sector reduction, without a dynamical helicity action for general perturbations.

Set u=R_L/U and v=R_R/U, so b_L=1/u. Use X=c(u³+v³−2), Y=c(2−u²−v²). Then x=X/3, y=Y. Writing T=3L, the two equations are

    T=9(1−1/u)+(2−u)X/u²−3Y/u,    0=9(1−1/v)+(2−v)X/v²−3Y/v.

The right equation times v² is strictly increasing in u>0 for 0<v≤1. [Arb](fold.py) uses interval Newton inclusion along v from 1 down to [.53224659012,.53224659014]. It verifies du/dv<0, dT/dv<0 until the last bracket and negative second derivative with opposite first derivative signs across it. [Output](fold.log) gives

    u≈5.275081067,   L★≈2.424801480,   r★/r_V=L★^(−1/3)≈.74434556.

Here r_V³=2GM_body/(p m²) is a dimensional reference. It does not establish screening. In the exterior L∝R_L⁻³. Writing subscripts L for load derivatives, dU/dR_L=(1+3L u_L/u)/u and dR_R/dR_L=(v/u)[1+3L(u_L/u−v_L/v)] are positive and diverge at the turn. A uniform interior has constant positive ratios. A smooth edge avoids one-sided derivative jumps. A denser star cannot be reached along this reduced branch. For a uniform isotropic center the [symbolic Jacobian](jacobian.log) gives det G=u³v³ det(∂T/∂(u,v))/9, so a gradient eigenvalue vanishes at the turn under the inherited scalar reduction. Exterior shear precludes importing that isotropic test there.

## What a clock, a slow body and a ray see

Set d=1−1/u. The acceleration in units GM_body(<R)/(pR²) is F=1+d/L from the lapse equation. The radial spatial potential has factor 1−d/L. Their local ratio γ=2/F−1 need not equal a constant fitted post-Newtonian parameter. The sum of both potentials' radial slopes is unchanged in isotropic coordinates at this order. A grazing ray therefore bends by 4ε in the leading near-zone limit, with the far matching correction omitted. Fitting GM at any radius on this branch changes the Einstein reference to 4εF_cal. Exterior differential redshift between x₁,x₂ in surface radii is ε∫ F(L_s/x³) dx/x². In a constant-density core it is εF(L_s)/2 from center to surface. These formulas use clocks of fixed proper rate and test probes with negligible support stress.

The [continuous challenge](continuous.md) removes dependence on a sampled minimum. Exactly,

    3L=9d+c(dB+E),
    B=8−(u−2)²+2/u≤10,
    E=(v−1)/u [(2/u−1)(v²+v+1)+3(v+1)]≤0.

The last bracket is ≥−v²+2v+2>0. Since u>1, 0<v≤1 and c<.009, [Lean and symbolic checks](strengthen.log) imply d/L>.33 throughout the positive-load branch. Thus F>1.33 and γ<.504. The dilute limit gives (2+p)/(4−p)=.5032524. Even a calibration that hides the slow boost leaves the leading angle below 1/1.33 of the calibrated Einstein result. The limit at the fold is γ≈.49899746.

For L_s=2.4 the weak equations predict a surface force 1.002413 times the value extrapolated from 3R_s, center-to-surface redshift 1.41368×10⁻⁶ versus 1.41028×10⁻⁶, and grazing angle 8.48 versus 11.28 microradians. See [all three numerical trials](star.log). At L_s=.1 the small surface residual is −2.55×10⁻⁷. An independent [finite-mass linear sphere](strengthen.py) gives +1.68×10⁻⁴, using the two [Yukawa terms](windows/README.md). This exposes truncation sensitivity. It is a rival, not an additive nonlinear correction. Neither the small residuals nor the last digits at the fold are controlled predictions for a real star. No full solution to an expanding boundary is claimed.
