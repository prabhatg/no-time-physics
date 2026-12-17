# A moving flavor basis and a thermal threshold

[Protocol](plan.md) · [Added absorption test](opening.md) · [Dynamics](release.py) · [Scan](cases.log) · [Analytical checks](check.log) · [Lean](Release.lean)

## What the anomaly fixes

Keep Einstein gravity, canonical Φ=X+iY=r exp(iθ), f²=M m_p, M=2.435×10¹⁸ GeV and ln A=Y/(√6 M) in the matter metric, as in [the condensate proposal](../LAW-0259/one/README.md). Use vacuum subtraction and tuned matching explicitly. The leading roll is G⁴F² with F=1−b r²/(4M²)−[1−bf²/(4M²)] × (r/f)⁴. The effective color source in sector i is

    z=r²/f²,     M_i(Φ)=Φ(ℓ+y_i z),      Q_i=|M_i(f)|,     η_i=ℓ/y_i.

Use one vectorlike color triplet with the electroweak quantum numbers of a right-handed down quark per sector. Assign left PQ charge one and right charge zero. A unit anomaly in each aligned sector leaves domain-wall number one for that potential. Both sectors contribute χ=(.0755 GeV)⁴ at zero temperature by hypothesis. The small-mass vacuum energy −Σ_i Re M_i gives an initial force ℓ(Σ+Σ′). Changing only the duplicate Yukawa at fixed η halves this force in the extreme hierarchy with equal condensates. Holding ℓ instead changes η. At fixed UV gauge data unequal masses also move the low-energy scales. One-loop Λ₃∝Q^(2/27) gives Λ′/Λ≈1.232 for 1.512 PeV versus 90 TeV. Keeping Λ fixed costs a UV inverse strong-coupling offset ln(Q′/Q)/(3π)≈.299 in this approximation. Equal χ is not automatic. See [light quarks](chiral/README.md).

In the heavy limit the scalar threshold sees p_i=d ln |M_i|/d ln r=3−2ℓ f/Q_i. Its dependence on the overall Yukawa at fixed η cancels, as B also noted. Omit the earlier independently chosen abelian decay in the new comparison. For m=mI≈√32 G²/f define Γ₀=m³/(32π f²) from the angular kinetic term. The heavy gluon benchmark per sector is Γ_g/Γ₀=4α_s²p²/(9π²), α_s=.08. For x=Q/m below 1/2 the tree pair ratio is 12p² x²(1−4x²)^(3/2). These are different limits. The small common gluon term retained near and below threshold is a seed model, not a matched loop form factor.

With w=1−4x², the pair ratio at p≤3 is at most 27(1−w)w^(3/2). Lean checks 3125 w³(1−w)²≤108 on [0,1]. The maximum rate ratio is 5.01939. With one visible carrier, a gluon ratio ≤.004, invisible Γ₀ and no recapture, **ΔN_eff≥.5689** even with no duplicate energy. Lowering the duplicate mass alone can open the wrong channel. The 2.8 TeV duplicate takes .8334 in the narrow vacuum model. The [first fall](burst/README.md) also gives no large visible transfer through diagonal particle production. No general bound on repeated production follows.

## Change eigenvectors without changing static masses

Give the visibly charged carrier and the ordinary right-handed down quark canonical kinetic terms in a fixed basis. Multiply the entire mass matrix on the right by an SO(2) rotation. In the broken electroweak phase take

    M = [[m_d, δ],[0,M_i(Φ)]] R(γ_i(z)),      h_i=f ∂γ_i/∂r at f.

The first row really denotes Higgs Yukawas. Both right fields have identical gauge and PQ charges. Take δ from a real 10⁻⁸ mixing with the third generation as in the [decay audit](burst/mix.md). It can be neglected in the radial transfer calculation. A constant orientation is absorbed into a field definition. For γ=2π z, h=4π. Later tests use γ=h z/2. No quantization of h follows. Set h′=0 except in a symmetry control.

At each constant Φ the determinant and left Gram matrix are invariant. Thus even unequal h_i need not move the strong angle, the tree masses or the one-loop static fermion determinant. The derivative contains a visible σ Q_L d_R coupling of magnitude h Q/f, σ=r−f. In a rotating basis the same amplitude comes from a derivative current. Adding a compensating connection cancels the physical effect. This rival matches all static tests. A new flavor interaction has been supplied. The anomaly alone cannot determine h. Complex weak corrections, radial loops and CP breaking by the metric still require matching.

Ignoring m_d, summing the two charge channels and three colors gives

    Γ(σ→Q d)/Γ₀ = 12 h² x² (1−x²)²     for x<1.
    Γ(Q→σ d) = (h Q/f)² Q (1−x⁻²)²/(32π)     for x>1.

At Q=6 TeV and h=4π the visible share is .996168 in vacuum. A thermal dispersion model instead gives .01783 before interbath scattering. This case fails. The large angle excursion also weakens the vacuum expansion. For a carrier heavier than the radial particle the *inverse* of the second reaction can absorb a coherent radial quantum on an ambient quark. This is the most useful alternative.

## Absorption and its failure conditions

Use a zero-momentum radial quantum and mass poles M_l=c_T T and M_H²=Q²+M_l². These are quasiparticle surrogates. For related kinematics see [Drewes and Kang](https://arxiv.org/abs/1305.0267). Write t=c_T T/m and u=x²−1. The rest-frame delta function gives

    E_l=m |u|/2,    E_H=m(1+x²)/2,    2p*/m=√(u²−4t²).

A positive root and positive energy flow distinguish decay from absorption. Sum the chiral spin trace 2p_H·p_l using the model pole four-vectors. The rate in Γ₀ units is

    12 h² x² √(u²−4t²) (|u|+sign(u) 2t²) × occupation factor.

The factor is 1−n_F(E_l)−n_F(E_H) for u<0 and n_F(E_l)−n_F(E_H) for u>0. This implements inverse loss for a macroscopic mode. It does not describe the creation of a thermal radial gas. The spin stress deletes the positive 2t² for absorption. Near the edge multiply by min(1,(u²−4t²)/(.02 u²))² on the open side, zero on the closed side. A .002 stress tests edge rounding. The actual residues, continua and widths in a chiral plasma are unknown. Thermalized poles are especially questionable for hard quarks far in the tail.

Multiply Γ_g by j+(1−j) max(0,1−4t²)^(3/2). Here j=1 retains the vacuum seed, j=0 blocks it. An optional tail adds ξ(hQ/f)²T, without asserting a known ξ. With no interbath transfer, ρ_D/H≤G⁴/H_initial implies that at a given temperature, Γ_v G⁴/H_initial < 4ρ_v forbids upward crossing from below. At 18 TeV, Q=90 TeV, h=1, G=1.552499 PeV and c_T=.5, [Arb](check.py) gives a necessary surviving gluon fraction above .14107 with no tail. A prepared seed already above this temperature evades the test.

## Evolve the energy, then check the pivot

[Combined protocol](combined.md) · [Cases](trial.log) · [Blocked scan](band.log) · [Controls](controls.log) · [Rate stresses](stress.log)

Treat the remnant as pressureless D and both baths as radiation with g=106.75. Include relativistic axion energy u_a. Use local sources and H²=(D+ρ_v+ρ_w+u_a)/(3M²).

    Ddot+3HD=−Γ D,    Γ=Γ₀+Γ_v+Γ_w,
    ρ̇_i+4Hρ_i=Γ_i D−J_i,     u̇_a+4Hu_a=Γ₀D+Σ J_i,
    J_i=Γ_ai(T_i)[ρ_i/g−u_a].

Use the [carrier and gluon opacity](bridge/README.md). An exchange switch of −1 omits J, zero keeps gluons only, positive numbers scale the carrier term. This grey approximation replaces an energy-dependent collision operator. For thermal spectra at temperature T_a the entropy source per physical volume is D(Γ₀/T_a+Σ Γ_i/T_i)+Σ J_i(1/T_a−1/T_i)≥0. The empty initial state is a limit. A cold nonthermal axion population has no such prescribed entropy.

The independent variable X_d=−ln(D exp(3N)/D_initial) has derivative Γ, with N the logarithm of expansion. Start at energy G⁴, zero radiation unless stated, and integrate comoving energies exp(4N)ρ/G⁴ to X_d=36. With exchange enabled continue in N until total radiation has equivalent temperature 200 GeV. The histories tabulate N, visible, mirror and axion comoving energies, then two temperatures in GeV. The energy check includes expansion work ∫D exp(4N)dN. The time profile comes from this reduced system. It assumes a prepared reservoir and linear response about f. Fragmentation, entropy of heavy carriers and the full transition from the first turn are unresolved. No scalar coordinate is reset to derive this fluid.

At Q=90 TeV, h=1 and j=1, the first pass gives V=.99936 without exchange. With exchange, Q′=90 TeV leaves V=.51215 while Q′=1.512 PeV leaves .990715. A 6 TeV copy gives .94039 and ΔN_eff=.467. With the heavy copy, j=0 shuts off the 90 TeV solution. A tail ξ=10⁻⁷ restores it. In the fully blocked scan at c_T=.5 a 60 TeV carrier succeeds and 65 TeV fails. This is not a universal mass bound. At .7 the 60 TeV example fails the spin stress. The 30 and 45 TeV tests keep ΔN_eff below .028 before late leakage in the eighteen selected controls. The nominal thermal tadpole and radial mass corrections near the hot 90 TeV example are small in [one equilibrium expansion](stress.py). Nonlocal damping remains uncertain.

For visible comoving energy v the required pivot shifts by −ln(v)/4. Use [the parent perturbation equations](../LAW-0259/one/README.md) and [recalibrate](pivot.py) with the release estimate at G₀. Recompute release at the new G and check the mismatch. The search uses the tree surrogate. The refined solve restores the two smooth condensate terms with independent cubic coefficients. The printed η is for the mean cubic coupling. The microscopic chiral match changes ℓ and each η. It is a separate stress, not a QCD refit.

| Q, Q′ in TeV | j | G in PeV | m in GeV | actual / required N before late correction | V | ΔN_eff before late correction |
|---|---:|---:|---:|---:|---:|---:|
|60, 1512|0|1.55585|9059|32.9404 / 32.9363|.990719|.02678|
|90, 1512|1|1.55351|9032|32.9948 / 32.9950|.990715|.02680|
|90, 90|1|1.54664|8952|33.1553 / 33.1534|.512399|7.045|

The first two are conditional examples after model selection. [Late leakage](fate.md) changes their predictions. All three meet the provisional pivot tolerance even though the last radiation result fails. The [two refit logs](pivot.log) and [blocked example](blocked.log) give tilt .9650003 and running .000457–.000468. A good fit does not protect the slope or strong CP. The empirical temperature history, strong scales, ℏ, speeds and conversion from horizon to Mpc are independent inputs.
