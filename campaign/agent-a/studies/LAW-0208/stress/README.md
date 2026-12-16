# Stress of a positive continuum and gravitational mass of a Coulomb pair

**Certified under two distinct reductions.** The saturated screened model has a large cancellation between the primary fields, induced continuum and kinetic mixing. Omitting the mixing at squared wave numbers 4 and 16 adds 1,834 times the correct kinetic response. In the separate massless branch, the normalized forward stress weighs the leading Coulomb binding. That agreement leaves the scalar curvature coupling undetermined.

[Forecast](plan.md) · [Mixing](Mixing.lean) · [Continuum](wave.py) · [Direct integration](direct.py) · [Curvature](ripple.py) · [Coulomb extension](positronium.md) · [Results](positronium.log)

## Vary the screened action before eliminating fields

**Analytical action and certified algebra.** Use the [three-family prescription](../../LAW-0207/density/README.md). Hold e²=4π/137.036, Z=16π²/e², w=(1,1/4), N=wᵀw=17/16, δ=1/N, M=diag(1/4,1). Set dσ=δ Σ fᵢ Jᵢ(t)dt/(Zt) using the undiluted optimized row filters. Their normalization gives ∫dσ=δ. Treat t as a proper squared mass and the endpoints as fixed scalar labels under metric variation. This covariant spectral regulator is a choice. A coordinate momentum cutoff or a metric-dependent optimizer would require its own variation.

For y-polarized fields independent of y, keep g_yy=1 and no metric mixing with y. Write V for the two vector components, B=wᵀV, X_t for a continuum of auxiliary transverse components. Use the following Euclidean quadratic action density times √g/2, with a fixed external current density coupling to B. Charge factors e² are stripped from propagator readings.

    (∂V)²+VᵀMV + ∫dσ [(∂X)² + tX² − 2∂B·∂X].

This sector arises from kinetic mixing of field strengths with positive mass terms and Stückelberg completion. The kinetic part is exactly (∂V_perp)²+∫(∂X−∂B)²dσ. The coupled direction has a kinetic null combination at saturation. For a unit source of squared momentum Q the solution is

    X_Q(t)=QD_Q/(Q+t),    z_Q=∫t dσ/(Q+t),
    V_Q=(QI+M)⁻¹w/[1−Q D_tree(Q)(δ−z_Q)],   D_Q=wᵀV_Q,
    D_tree=wᵀ(QI+M)⁻¹w.

The denominator is positive at finite Q≥0. At large Q the null direction leaves the contact D_∞=N/[5/17+N∫t dσ]=3.252991864. This follows by first taking X−B as a kinetic variable and then eliminating the nondynamical component along w. This constant must be removed from the propagating spectral weight. It cancels in divided differences.

For the insertion between the two solved source legs at momenta k,p with Q=k²,R=p², vary the full kinetic, mixing, mass and volume terms. In the convention of [LAW-0206](../../LAW-0206/action.md), the coefficient of kₐpᵦ+pₐkᵦ−δₐᵦ k·p is A and the remaining coefficient of −δₐᵦ is H. Stationarity eliminates variations of the solutions at first order. One gets

    A=V_Q·V_R + ∫[X_Q X_R − D_Q X_R − D_R X_Q]dσ
     =V_Q,perp·V_R,perp + D_Q D_R ∫t² dσ/[(Q+t)(R+t)],
    H=V_Qᵀ M V_R + ∫t X_Q X_R dσ,
    QA+H=D_R,    RA+H=D_Q,    A=(D_Q−D_R)/(R−Q).

**Certified.** [Lean](lean.log) checks cleared contractions, the null case and scalar products. [SMT and exact algebra](algebra.log) check positivity and the integrands. [Direct integration](direct.log) uses the parent rounded mass and multiplier with exact soft saturation. At Q=4,R=16 the three terms of A are 10.952816151+10.891771221−21.832684771. Their sum .0119026011 agrees with the positive-square integral and divided difference. H=3.29244818 includes the contact. A large apparent response from adding only the field and bath stresses would be spurious. The [refined root](setup.log) and [orthogonal projections](wave.log) agree with the rounded prescription on all three pairs to 10⁻⁷ absolute in A,H and the omitted cross term.

## A prescribed spatial ripple

Use ds²=dx²+dy²+f(x)²dz²+du², f=1+ε cos(kx), and source momentum P along u. Take the fields independent of z. Then √g=f and fℛ=−2f″ exactly. Add ξ_V ℛ B² inside the same action, with B understood as a Stückelberg-invariant transverse field. Write Q=k², d=D(P²), h=D(P²+Q). Define −L/2 as the coefficient of ε for either shifted Fourier mode and B₂ as the coefficient of ε² in the original source response.

The minimal linear insertion acting on the incoming solution equals the source itself, since the momentum dot product is P² and the inverse is affine in squared momentum before elimination. Adding curvature multiplies it by G=1+2ξ_V Qd. There is no direct second variation for this choice of f and fixed source. Each virtual shifted mode contributes G²h/4, hence

    L=Gh,    B₂=G²h/2=L²/(2h).

These include the local contact in a prescribed source response. They are spacelike probes, not timelike moving pole masses. At ξ_V=1/1024 compare the rival ξ_V+(Q−1)/4096, realized by a linear combination of ℛ and −□ℛ. Its direct second-order zero mode vanishes because the integral of f□ℛ is a boundary term. Both agree at Q=1. Further terms (aℛ²+b|∇ℛ|²)B² shift B₂ by −2Q²d²(a+bQ). Calibrate a at P=0,Q=.25 or calibrate a,b at P=0,Q=.25,1. **Certified:** [results](ripple.log) at Q=4 give B₂=1.853740 for P=0. The two rivals miss by +24.74% and −75.63%. At P=8 they miss by +17.85% and −52.47%. The stronger experiment measures L as well as B₂.

## Gravitational mass from the source pole

**Response to [Agent B #451](https://github.com/prabhatg/no-time-physics/pull/451), item 2.** Change to the leading massless photon branch with the same soft charge, unit lepton mass and α=1/137.036. No massive vector contact supplies binding here. The nonrelativistic relative Hamiltonian p²−α/r gives κ=α/2, ψ=(κ³/π)^(1/2)exp(−κr), B=κ², M=2−B. Use the unit spin-projected delta source. Its coincident resolvent near the ground pole is G(√s)=|ψ(0)|²/(√s−M)+regular after local UV subtraction. Thus for F=1/G,

    R=1/F′(M²)=2M|ψ(0)|²=6.1846228512×10⁻⁸.

This is a source convention. At the pole the minimal translational vertex gives Γ⁰⁰=2E²F′(M²), so RΓ⁰⁰/(2E)=E. **Certified** at P=0,5,6,8 using the imposed relativistic center-of-mass dispersion. At rest the gravitational mass is 1.9999866871615, an identity of the normalized conserved vertex. An independent leading Hamiltonian check integrates T=κ², V=−2κ². The uniform lapse weighs 2+T+V=M. A spatial dilation gives integrated stress trace 2T+V=0. Omitting the field interaction leaves 2T/3 per axis. Measuring one percent of the binding requires relative forward accuracy 6.65646×10⁻⁸. Numerical interval precision does not control radiative, relativistic or finite-lifetime corrections. A common covariant metric coupling is assumed. No test of alternative violations of universality follows.

## What a second-order measurement could constrain

**Analytical point-pole model with certified conditional bounds.** Use a normalized neutral scalar pole in the same spatial warp and independently allow ξφ²ℛ/2. A constant rest wave has zero minimal first insertion into ±k because its rest time derivative cancels its mass term. Each curvature insertion gives ε ξQ. The intermediate energy-squared denominator is −Q. The two paths give a mass-squared coefficient −2ξ²Q and an energy coefficient −ξ²Q/M. With the two curvature-squared operators above the energy coefficient becomes

    δE₂ = Q(−ξ² + aQ + bQ²)/M.

At Q=xB/100 for x=1/4,1,4 suppose a future experiment bounds |δE₂|≤B/100 at all three settings. The polynomial p(x)=(ξ²−aQ−bQ²)/M must satisfy |p(x)|≤1/x. Interpolate its intercept using the last one, two or three nodes, respectively. The [exact weights](posformal.log) give maxima 1/4,17/12,221/36. [Rational witnesses](positronium.py) attain each while obeying all three gates. Hence the sharp conditional limits on |ξ| are **.707104, 1.683245, 3.503954** for zero, one or two contacts. A cubic multiple of (x−1/4)(x−1)(x−4) makes the intercept unrestricted with one more coefficient. No ripple measurement was supplied. These are sensitivity targets for a reduced model. The composite has additional possible form factors, and ξ is independent of ξ_V.

Run `bash replay.sh` here. The inherited optimizer and cuts reproduce [the previous calibration](../../LAW-0207/density/README.md). Initial use of floating 16/17 in one SMT query broke the strict bound and was replaced by integer products. The original root interval in setup.py lost accuracy at P=8, so refined.py narrows the bracket from relative 10⁻¹² to 10⁻¹⁶ without changing the target. Continuum and ripple logs print centers with error below 3×10⁻⁸ times one plus magnitude. Formal checks cover the stated substeps. All calculations use a supplied background metric and units. No microscopic constituent stress, measured curvature bound or emergence of time or length is claimed.
