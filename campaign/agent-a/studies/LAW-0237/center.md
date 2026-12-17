# A relative lapse can repair the center

[First test](plan.md) · [Additional path](added.md) · [Component algebra](local.py) · [Lean](Moving.lean) · [Exact certificate](exact.py) · [Independent action test](adm/README.md)

## One action and two clocks

Use the [three Einstein terms](../LAW-0230/gravity.md) with squared Planck weights p,r,p in units M², p=.0086543123993, r=1−2p, c=p/r. On each leaf add pM²m² times its volume times e₂(I−S)+a₃e₃(I−S)+a₄e₄(I−S) for the positive square root S of the relative hub metric. Each matter action uses one leaf metric. On the eigenaxis omitted in each polynomial the [stress](../LAW-0236/family.md) is e₁+A e₂+B e₃ of the other three eigenvalues of S−I, A=−1−a₃ and B=a₃+a₄. On the hub the inverse root uses coefficients (1−A,1−2A+B). Thus the original link A=B=0 loses the higher leaf mixing terms. The hub still has coefficients (1,1). Dropping every nonlinear interaction of the dynamical hub would require a separate argument.

At a regular, isotropic central event write S=diag(a,b,b,b). Both a=dτ_hub/dτ_leaf and b=dℓ_hub/dℓ_leaf are physical local comparisons. Put t=a−1, d=b−1, n=1/a, y=1/b and use

    J=1+2Ad+Bd²,   Xs=A+Bd,   Y=A+Bt,   W=J+(a−b)Xs,
    U(d)=3d+3Ad²+Bd³,       V(t,d)=U(d)+(t−d)J.

Measure curvature in m² and matter stresses in pM²m². With a tilde for dual coefficients the Einstein equations at the center read

    X=G_hub,00=c Σ Ũ(y_i−1),      D=Ric_hub,00=(X−3c Σ Ṽ(n_i−1,y_i−1))/2,
    X_i=ρ_i+U(d_i),               D_i=(X_i+3P_i−3V(t_i,d_i))/2.

Use orthonormal components throughout. The cosmological constant, independent hub matter and singular branches are absent.

## Relative shift and curvature constraint · analytical

Use Cartesian Fermi coordinates about the leaf's central worldline. Put −g₀₀=1+α|x|² to quadratic order, g₀ᵢ cubic or higher and gᵢⱼ=(1+β|x|²)δᵢⱼ+γxᵢxⱼ at this order. Write S⁰₀=a+U₀|x|², S⁰ᵢ=jxᵢ, Sⁱ₀=−jxᵢ, Sⁱⱼ=(b+V₀|x|²)δⁱⱼ+wxⁱxⱼ. Coefficients vary in proper time. The stress has mixed term −Jjxᵢ and spatial quadratic term

    (JU₀+2WV₀+Ww+Xs j²)|x|² δⁱⱼ − (Ww+Xs j²)xⁱxⱼ.

Separate stress conservation gives

    3J(ḃ+j)=0,
    J[2U₀+α(a−b)−j̇]+W(4V₀−2w)−2Xs j(ḃ+j)=0.

Keep J nonzero on a neighborhood, so j=−ḃ and j̇=−b̈. In the pulled-back hub metric the shift gradient is −(a+b)j/b². The normal expansion is [ḃ/b+(a+b)j/b²]/a. Substitution in the Hamiltonian and normal curvature identities gives

    b²X−X_i=6(w−2V₀)/b,       abD−D_i=3[b̈+2U₀+α(a−b)]/b.

Hence the two residuals satisfy

    E_i=2W_i(X_i−b_i² X)−2J_i(D_i−a_i b_i D)=0.

[SymPy](local.log) checks the spatial stresses and cancellation of relative motion in this combination. [Lean](Moving.log) checks the reduced elimination. Treating a as unity or setting the radial shift gradient to zero before conservation would restrict the solution space.

## Principal test and its scope

For the longitudinal displacement in hub coordinates take the pure Hessian changes δn=−ω²π and mean δy=q²π/3 up to common sign, holding proper matter stresses fixed. Rotational invariance annihilates the traceless spatial part in a scalar equation and forbids linear dependence on a lone spatial vector. For the central residual the candidate principal action in displacement units is (π̇ᵀKπ̇−Σ∂πᵀG∂π)/4, with

    K=−diag(n_i y_i³) ∂E_i/∂n_j,      G=−diag(n_i y_i³) (∂E_i/∂y_j)/3.

The row weight comes from the leaf volume, with sign and normalization fixed by the flat response 3(I+c11ᵀ). The off-diagonal terms become symmetric. Proper matter at fixed leaf coordinates mixes with the metric at lower derivative order for regular minimally coupled fluids. At a degenerate sound point or beyond the short-wave limit this separation needs rechecking. The scalar residual by itself does not prove the physical kinetic normalization in every inhomogeneous solution. The trace case has the [parent action proof](../LAW-0236/action.md). An independent [ADM reduction](adm/README.md) agrees at seven expanding homogeneous events after correcting the sound variable. The [direct curvature calculation](local.py) checks the leading dense terms from the complementary Hessian minors. The static profile below uses the independent Einstein response. These are distinct checks of the extension.

For a transverse relative displacement the eigenvalue sum in a time-space block changes by −(∂₀ξ)²/[2(a+b)] at fixed determinant. The spatial block gives +(∂₁ξ)²/(4b). Varying the elementary potential at fixed determinant weights these sums by −J and −W respectively. Thus the leaf vector speed squared is (a+b)W/(2bJ), multiplied by b²/a² for the hub frame. Require J,W>0. Leaf tensor speed is b/a in the hub and hub light speed is one. A regular fluid adds its leaf sound speed times b/a. Vanishing J removes the vector inertia and invalidates the conservation substitution. Vanishing W or a scalar eigenvalue requires lower orders and interactions.

## Large central excess · general implication

Let ρ_L=3T+O(1), P_L=(θ−1)T+O(1), with bounded curvature on the hub, finite positive maps and inverses, and strictly positive limiting J. At large T,

    2W=θJ,        2(a−b)Xs=(θ−2)J,
    K_LL/T → 6a Xs/b³,          G_LL/T → 2(Y−θXs)/(ab).

For the independent leading stress check use the leaf Hessian rows proportional to (θ,−1,−1,−1). The complementary minors in the temporal and spatial variations give 6Xs and 2(Y−θXs) after reversing the Wick sign. The Jacobian and momenta give the displayed factors.

**Lean implication.** For 1≤θ<2 strict leading health implies Xs>0, a<b and B<0, since Y−θXs=(1−θ)Xs+B(a−b). This excludes B=4 even for order-one drift. At θ=2 and Xs>0 one gets a=b and negative leading gradient. For θ>2 the ordering can reverse. A zero leading gradient, including the marginal B=0 cold balance, requires subleading tests. For θ=1 the equation implies 1+2At+Bt²=B(d−t)²<0 on the strictly healthy branch. This temporal polynomial differs from the vector J(d). For A=1,B=−1, Xs>0 and J(d)>0 imply b<2, hence a<2−√2. Small corrections around a=1 cannot do this.

## Continuous expanding endpoint · exact rational certificate

Choose A=1,B=−1 and b_L=b_R=.99. Begin on spatially flat expanding equal radiation with X=2c Ũ(1/b−1), ρ₀=b²X−U(d), a₀ fixed by D_i=a₀bD₀. This gives X=.00053370582, ρ₀=.0302220851, a₀=1.03041098. It also satisfies the radiation conservation equation n=y+dy/d ln R_hub. Keep this material radiation fixed while adding excess N to L with pressure wN. The added fluid's w is unrelated to the Taylor coefficient above. Let θ=1+3w. Define

    H=bD₀+3J/2,  g=a₀H,  κ=3cJ/(2b),  e=κg/(g+κ),
    a*=b−(2−θ)J/(2Xs),  λ=N Xs/J,  M₀=bD+3J/2.

The right residual gives a_R M₀=g. Since M₀=H−κ(1/a_L+1/a_R−2/a₀), eliminate a_R to get M₀=H+e(1/a₀−1/a_L). The left residual gives a_L M₀+λ(a_L−a*)=g. Thus

    a_L=(g+e+λa*)/(H+e/a₀+λ),           a_R=g/M₀.

[Exact rational arithmetic](exact.log) verifies both residuals and both matrix symmetries. For u=N/(1+N), v=30w in the unit square, clear the large-load pole by multiplying the LL element and determinant separately by 1−u. Write numerator and denominator of each rational test in the tensor-product Bernstein basis. The coefficient of uʳvˢ in the power basis contributes binom(i,r)binom(j,s)/[binom(n,r)binom(m,s)] times itself to entry (i,j). All tested numerators and denominators have strictly positive coefficients after common sign adjustment and degree elevation. Thus K,G,K−G are positive definite for every finite N≥0 and 0≤w≤1/30. W and a are positive. The zero-pressure endpoint tests gravity only. The N→∞ extension checks scaled limits.

All scalars are slower than the hub. At N≥10 the visible light cone contains the other tested gravity cones, since .5<a_L<.63, a_R>b and the vector inequalities in the certificate hold. At N=0 the hub outruns visible light. [Numerical speeds](scales.log) show this change. This is a family of central data connected to an expanding event. A radial integration, finite-frequency stability and an origin for the time ratio are separate requirements.
