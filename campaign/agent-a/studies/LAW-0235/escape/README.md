# How a regular center can evade a static density argument

[Protocol](plan.md) · [Exploratory screen](added.md) · [Exact tests](escape.py) · [Output](escape.log) · [Action](../../LAW-0230/gravity.md) · [Static predecessor](../../LAW-0232/compact.md)

**Regular positive roots at a point allow an arbitrarily dense visible source.** We exhibit a family satisfying the Einstein and link constraints through the central curvature and first Bianchi orders. However, it fails a short-wave scalar test. In fact **no such center with T_L ≥ 36 can have both positive K and positive G under the principal-symbol premises below**. The argument applies even to a time-dependent relative radial shift at a smooth spherical center. A local jet does not establish radial continuation. Conversely the symbol test needs a physical scale range or a continuum assumption before it has observational force.

Use the unchanged trace link, p=.0086543123993, r=1−2p, c=p/r, signature −+++, masses in m=√s, curvature in m². Write T_i=(ρ_i−3P_i)/(pM²m²). The hub has no matter. The R leaf is empty or has traceless matter. The result below also permits T_R≥0. Each leaf stress is separately conserved. At the common smooth center the three metrics have the same timelike line by rotational symmetry. Assume this line is timelike and the positive roots are on the diagonal branch there.

## A moving center still obeys the trace identity

Use a rest frame with Cartesian spatial coordinates centered on a leaf geodesic and z²=Σxᵢ². Fermi coordinates suffice. Up to quadratic terms, allowing arbitrary time dependence, write

    −g₀₀=1+A z²,    gᵢⱼ=(1+B z²)δᵢⱼ+C xᵢxⱼ,    g₀ᵢ=O(z³)
    S⁰₀=a+U z²,    S⁰ᵢ=j xᵢ,    Sⁱ₀=−j xᵢ
    Sⁱⱼ=(b+V z²)δⁱⱼ+W xⁱxⱼ.

S=√(g⁻¹f), f the hub. The omitted cubic corrections to either mixed component do not affect the calculation. The time and spatial components of div S=d tr S give respectively

    j=−ḃ,     dj/dt+2W−4V−2U+A(b−a)=0.

For f=gS² its lapse squared is a²(1+Q z²), shift is −(a+b)j xⁱ/b² and the central extrinsic expansion is H. Direct ADM curvature gives

    Q=A+2U/a+[(a+b)²/b²−1]j²/a²,     H=[ḃ/b+(a+b)j/b²]/a
    D=Ric_f(e₀,e₀)=−3(Ḣ/a+H²−Q/b²)
    R³_f=6[2bW+b²C−j²−2(2bV+b²B)]/b⁴
    R_f=R³_f+12H²+6(Ḣ/a−Q/b²),     R_g=6(C−2B−A).

Here e₀ is the hub unit central observer. Substituting j=−ḃ and its derivative into R_g−b²R_f+2b(a−b)D leaves −6/b times the spatial Bianchi residual. SymPy verifies this cancellation. Omitting the time derivative of the temporal equation spuriously leaves −6(ḃ̇+dj/dt)/a. Thus acceleration of the relative frame is not an independent source for this central identity.

For a strictly static leaf with no g₀ᵢ, the mixed time–radius Einstein equation fixes S⁰ᵣ=0 if there is no radial flux. A regular stationary conserved Killing current has constant luminosity, proportional to the area times lapse factors times radial flux. The area vanishes at a regular center and the other factors are bounded. A steady nonzero luminosity requires a source, a sink or a singularity. Self-adjointness of S then removes the opposite mixed entry on that leaf as well. This argument about stationary flow does not exclude moving relative frames in dynamical stars.

## An exact central rival with large strain

Define u=1/b_L, v=1/b_R, n=1/a_L, h=1/a_R. Let X denote the hub time Einstein density and D its timelike Ricci component. The two hub and leaf equations at the center are

    X=c(u³+v³−2),      2D=X+6c−3c(nu²+hv²),      R_f=2(X−D)
    R_i=2b_i² X−2a_i b_i D=T_i+3(a_i+3b_i−4).

Set n=1, v=4/3, T_R=0 and choose

    h=[3v²+v(X+6c−3cnu²)]/[2X−9v+12v²+3cv³].

This solves the R constraint. As u→0⁺, X→10c/27>0, h→.57518, and T_L grows as 2X/u². The relative deviation R_L/T_L−1 falls as 9u/(2X). The opposite metric remains highly deformed. In particular the center is finite at every nonzero u tested, while the limiting sequence has an unbounded link eigenvalue. A bound assuming all eigenvalues are order one misses these pointwise solutions.

The [exact rational construction](escape.py) takes P_L/ρ_L=10⁻⁶ and R matter absent. For each leaf D_i=ρ_i/(pM²m²)+3(b_i−1)−R_i/2. Take B=V=0 in static areal coordinates, A=D_i/3, C=A+R_i/6, U=a_i(b_i²D/3−A)/2 and W=U−A(b_i−a_i)/2. The f time and space coefficients from both leaves agree in shared central proper time and hub areal radius. Hydrostatic conservation fixes the quadratic pressure coefficient −A(ρ_i+P_i)/2. This specifies necessary central Taylor data only. We have no common outer boundary or uniform radius of regularity for the sequence.

## Principal stability test, conditional on the local equations

Use the longitudinal reduction of [LAW-0233](../../LAW-0233/scalar.md) at the center. Its extension requires independent covariant matter with a regular linear response away from its own characteristic roots. At leading derivative order the leaf metric perturbation is a pure coordinate displacement relative to the hub. Advect the material perturbations by the same displacement. The trace perturbation of a scalar source is then a Lie derivative of its background, lower by one frequency power than the metric Hessian. The mixed tensor components can still vary at the leading order. An unadvected material perturbation, a second resonant characteristic, additional curvature derivatives or a direct coupling of the same field to several metrics requires a separate symbol analysis.

The geometric reason for trying this extension is local. In symmetric coframes the difference of spin connections has zero contracted trace by div S=d tr S. At the center isotropy leaves only an isotropic boost gradient, which that trace removes. A spatial axial rotation term is excluded by parity of spherical metric data and the symmetric root. Equivalently the Fermi shift condition j=−ḃ removes the relative boost derivative there. Thus the contraction of the curvature difference has no linear connection-square correction. The scalar relation above linearizes for a general wave at this point with the spatial eigenvalue variation replaced by its mean, since the hub Riemann tensor is isotropic. This is the same local trace-symbol argument as the homogeneous case, with X and D determined by central matter. This extension is analytical, **not a complete constraint or matter hyperbolicity theorem**. We test positivity in the inherited two-scalar normalization. A singular reduction or a different propagating field count requires fresh analysis.

Write y=(u,v), Y_i=y_i², w_i=1/(a_i y_i), and adopt the pencil

    K=diag[y²(3+2D/y)/w]+3c YYᵀ
    G=diag[y²w(3−(4X−2D/w)/(3y))]+c Y_iY_j(2w_i+2w_j−1).

For the left diagonal put a=a_L, T=T_L. Elimination of D using the center relation gives

    K_LL/u+3a G_LL = −2u²(T−12)−9u−3au²+15cu³−3ca u⁴.

If K and G are positive definite and T≥36 then 15cu>2(T−12)≥48, hence cu>16/5. Set z=cv. The elementary minimum 2z³−12z²≥−64 for z≥0 gives

    c²(2X−12v²)=2(cu)³−4c³+2z³−12z² > 0

since 0<c<.01. Subtract the c-dependent outer terms to obtain the bare gradient diagonal

    3a_i G⁰_ii=−2X−y_i²(T_i−12+3a_i).

Both entries are now negative for T_L≥36 and T_R≥0. On the nonzero polarization (v²,−u²) the outer terms in G vanish exactly because each contains Y on at least one side. This contradicts positive G. The threshold 36 is sufficient and deliberately conservative. It is independent of a small-lapse prior. In the explicit rival K_LL is positive while G_LL is negative. Its local center trace can look screened despite the adverse sign.

The algebra excludes simultaneous strict positivity of the two displayed matrices. It does not convert the upper bound to a universal growth rate, prove a separation of gravity wavelengths from matter microscopic scales, or exclude another theory with an altered interaction. If the cutoff lies below the local approximation window, the effective calculation lacks predictive control there. A stellar observer still needs calibrated proper times and physical lengths to determine ρ, P, m and their ratios. The construction supplies no order-only ruler or clock. A fundamental metric with identical records remains possible.

Run **bash replay.sh** with the parent package versions. SymPy tests identities and exact rational jets. Z3 checks nine exclusions and two satisfiable controls. No empirical measurement is used.
