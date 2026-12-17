# What a microscopic wave sees after flux adjustment

**The minimal scalar fails a common-cone test even arbitrarily close to vacuum.** Pressureless matter and a canonical scalar put opposite sign requirements on the same local stiffness. This is a constraint on the proposed action. It does not demonstrate an observed superluminal signal.

[Initial plan](plan.md) · [Extensions](extra.md) · [Algebra and Z3](cones.py) · [Results](cones.log) · [Lean](Matter.lean) · [Separate spectroscopy check of LAW-0238](spectroscopy.md)

## Local action and principal part

Use signature −+++ and a fixed zero integration constant. Let z=√q, γ=z g and X=−Σᵢ gᵃᵇ ∂ₐφᵢ ∂ᵦφᵢ /2. For neutral canonical scalars and four-dimensional Maxwell theory the local Lagrangian per g volume is

    L = z X − q V(φ) + K(q−1)²/2 − F_ab F^ab_g/4 .

V can vanish or include masses mᵢ²φᵢ²/2. The two inverse γ factors exactly cancel q in the Maxwell density. Its vacuum transverse modes retain the g cone and positive kinetic energy. The gauge action is invariant under A→A+dλ. The counterexample needs no charged condensate. An interacting plasma, trace anomaly, or nonminimal photon operators would require separate analysis.

Write U=K+V and D=3Kq−U. Locally the 3-form equation at fixed flux conjugate μ=0 imposes L_q=0. For D≠0 evaluate the reduced scalar Lagrangian P on that stationary branch. Differentiating before setting the background gives

    X = 2z(U−Kq),     L_qq = D/(2q),
    P_X = z,          P_XX = −L_Xq²/L_qq = −1/(2D).

The constraint adjusts with a perturbed wave. Freezing q in the wave equation would miss the second term in the principal symbol

    M_ij(k) = z (gᵃᵇkₐkᵦ) δ_ij + v_i v_j/(2D),    v_i = kₐ ∂ᵃφᵢ .

A rank-one update leaves N−1 ordinary modes and one factor z g(k,k)+Σᵢvᵢ²/(2D). Coincident roots are possible. Potential derivatives are lower order. In harmonic gauge the Einstein equations have no second matter derivatives in their reduced source and the scalar equations have at most first derivatives of g. This local calculation does not establish well-posed nonlinear evolution.

## A wave experiment and two failures

Let K>0, V≥0, t=Kq. For one timelike gradient in its rest frame the inertia is z(5t−3U)/D and speed squared is D/(5t−3U).

| Domain | Result |
|---|---|
| 3U/5 < t < U | Positive inertia, strictly faster than Maxwell |
| t = 3U/5 | Kinetic degeneracy |
| U/3 < t < 3U/5 | Negative inertia and imaginary characteristic speeds |
| t = U/3 | Algebraic fold where elimination fails |
| 0 < t < U/3 | Locally slower time branch disconnected from vacuum through this parametrization |
| t > U | Pure spatial gradient, positive inertia z, axial speed squared (5t−3U)/D > 1, transverse speed one |

For the spacelike row the inertia column in the log is the analytic combination (P_X+2X P_XX)/z, which is the **axial stiffness** in that frame. At constant fields the scalar principal cone agrees with Maxwell. For a timelike massless field the γ-frame density is ρ=X/z=2K(1−q), with pressure ρ. Its g-frame effective density E=ρ−5ρ²/(8K) and pressure Π=ρ−3ρ²/(8K) give dΠ/dE exactly equal to the wave speed squared.

At V=0 and q=.99 the axial time-background result is 197/195. With simultaneous emission along a surveyed path, subtract the photon arrival time from the scalar arrival time and divide by photon flight time. For constant background this predicts √(195/197)−1 ≈ −.005089, versus zero in the homogeneous vacuum control. Calibrate two clocks and the baseline independently, use a common detector or measure any detector offsets, and keep the geometry fixed over the flight. A valid packet requires background variation rates and mass well below the frequency, which in turn must lie below the actual cutoff. Resolving the delay also requires a packet duration and instrumental uncertainty below its magnitude. No source, aperture, usable scale hierarchy or UV front velocity has been established.

A sharper control holds q exactly fixed. In a flat decoupling patch take two free massless fields with ∂₀φ₁=∂ₓφ₂=2√(Kε) as their only nonzero derivatives. This solves the local equations with X=V=0, q=1. Along x the extraordinary factor is

    −(1−ε)ω² + (1+ε)kₓ² .

The other mode is luminal. Arbitrarily small ε>0 widens one cone. At ε=1 the quadratic inertia degenerates and at ε=2 the squared speed is −3. Large gradients may be outside the effective description. The background carries energy 4Kε. Equal volume density does not imply equal stress, geometry or all detector records.

## Contact interaction and scale

Near vacuum the reduced Lagrangian starts at

    P = X − V − (X/2−V)²/(2K) + O((|X|+|V|)³/K²).

With a single massive scalar the derivative quartic contributes −Σ_{a=s,t,u}(a−2m²)²/(16K) to the invariant amplitude. The other quartics give at most first degree in Mandelstam variables. The forward second derivative is −1/(4K). For comparison a conventional crossing-symmetric, unitary, analytic, sufficiently bounded **gapped** scalar theory without massless exchange has a positive pole-subtracted forward second derivative at the crossing point by a twice-subtracted dispersion relation. See [Adams et al.](https://arxiv.org/abs/hep-th/0602178) for the connection between the sign and characteristics. This tension assumes the neutral scalar sector can be isolated with gravity decoupled and the calculated term dominates. Graviton poles, additional states and unknown matching terms limit its use. No finite-gravity dispersion theorem is claimed.

In the massless kinematic limit the angular projection ∫₋₁¹ M dcosθ/(32π) is −5s²/(768πK). Thus K^(1/4) sets a nominal derivative scale up to numerical factors. This neither fixes a cutoff in eV nor licenses the high-gradient examples physically. Small inertia can lower a background-dependent scale.

## Why flipping the sign fails for dust

For K<0, V=0, q>1 a timelike scalar can be slower, while low-density dust has dΠ/dE=ρ/(16qK+3ρ)<0 at q=1+ρ/(4K). This opposite requirement extends to a smooth algebraic volume potential F(q) replacing the quadratic and γ=s(q)g. Normalize s(1)=1, F(1)=F′(1)=0, j=s′(1)≠0 and κ=F″(1)≠0. At the vacuum the scalar has P_XX=−j²/κ. For separate cold dust the constraint gives F′=s s′ρ/2 and the g-frame pressure and density are F and s²ρ−F. Hence

    lim_{ρ→0+} (dΠ/dE)/ρ = j²/(4κ) = −P_XX(0)/4 .

Either the scalar has the adverse quartic or the pressureless component has a negative leading squared sound speed. This uses two separate matter backgrounds of one action, with no independent gradient contact, bare pressure or dynamical mediator. A zero slope j evades this leading test and removes the linear density response. For κ>0 an added bare bX²/2 in the g-frame with b>j²/κ repairs the scalar sign locally at the cost of a new coefficient. Neither escape is a proof of full stability.

**Emergence.** Duration needs a metric plus calibrated oscillators. Length needs a metric plus rulers or an independently calibrated path. The flux constraint alone supplies neither. A fundamental metric with matching records remains allowed.

Run `bash replay.sh` with the parent dependencies and MATHLIB_ROOT. The script checks three plan digests and compares output to the logs. `--skip-lean` reuses the Lean log. Lean proves eight algebraic implications and identities given the displayed equations. SymPy checks the reductions and Z3 tests the branch constraints. None certify the physical premises, dispersion argument or data reduction.
