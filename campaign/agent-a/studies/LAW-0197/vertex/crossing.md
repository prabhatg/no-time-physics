# Which charge operator is being crossed?

**Certified obstruction to a direct identification.** The static density and forward current of the LAW-0196 Hamiltonian fail to match the on-shell gauged Gaussian face source at finite transfer. Already at physical 0→2 the spatial current differs by more than 8% for the coarse link convention below. The common zero-transfer limit is insufficient. Adding only the crossed part would use different normalizations on the two branches.

[Review-driven test](cross.md) · [Direct paths](cross.py) · [Independent Arb check](ward.py) · [Crossed ticks](cross.csv) · [Brackets](ward.log) · [Lean](Contact.lean) · [SMT](guard.log)

## Charged and crossed matrix elements

Use the [same gauged face action](README.md). Restrict the incoming and outgoing spatial momenta and the external link dependence to the x axis. Each spectator has zero momentum. Removing spectator steps leaves the active-axis order uniform because every reduced permutation has the same number of extensions. Summing spectators yields weights 1/6, 1/3, 1/3, 2/3 for the empty, spatial, temporal, and two-axis faces. Thus the subtracted hopping has symbol

    K=(1+2x²+2u²+4x²u²)/6,
    x=cos(p/2),   u=cosh(E/2),

on the incoming leg, and replace x,u by y,v on the outgoing leg. Here p,r are dimensionless spatial momenta, E=a w(p), F=a w(r), with

    Bp=(2+cos p)/3,   cosh E=(2+cosh a)/Bp−2,
    N=√(Bp Br sinh E sinh F).

Use Euclidean energies i s E and i t F with signs s,t=±1. For a fine-link plane wave sampled at the midpoint, differentiating the phase on the spatial step and averaging over its two orientations gives −sin((p+r)/4) in the face average. The temporal spectator on a two-face gives (u+v)/2 since it can precede or follow the insertion. Differentiating the outgoing face average adds the other external factor. Swapping axes gives the time insertion. Dividing the two results for the inverse propagator by N, and removing i on the temporal insertion, gives

    Jf = sin((p+r)/4) [x+y+(xu+yv)(u+v)] / (3N)
    ρf = sinh((sE+tF)/4) [u+v+(xu+yv)(x+y)] / (3N).

The pole residues are 2/(Bp sinh E) and 2/(Br sinh F), from the free inverse kernel Bp(cosh E−cos p₀)/2. The factor two in their geometric mean cancels the half-step source convention. Neither formula requires an energy-shell extrapolation of a fitted form factor. [Enumeration](cross.py) sums all four-dimensional paths before removing spectators. All 56 sign, momentum and pitch combinations agree within half a tick at 10⁻¹⁸.

**Proved algebra.** Write q=r−p and δ=tF−sE. The on-shell Ward identity is

    4 sin(q/4) Jf = 4 sinh(δ/4) ρf.

Indeed 2 sin(q/4) sin((p+r)/4)=x−y and −2 sinh(δ/4) sinh((sE+tF)/4)=u−v. Lean proves the polynomial difference of hoppings yielding zero on shell. Interpolate the coarse spatial connection by a single fine plane. The sum of the two fine link values on each coarse edge multiplies the amplitude by 2 cos(q/4). With the spatial difference and continuous Hamiltonian time of LAW-0196 this yields

    Jc = Jf/cos(q/4),     ρc = [4 sinh(δ/4)/δ] ρf,
    (δ/a) ρc = [2 sin(q/2)/a] Jc .

At δ=0 take the continuous ratio. These formulas define the projected source convention only on the displayed rays. A general alias-dependent interpolation is additional information.

The ++ matrix element multiplies the particle scattering operator a†_r a_p. The antiparticle scattering current has opposite charge with reversed field-line routing. The −+ matrix element creates a particle at r and an antiparticle at −p through a†_r b†_{−p}, with energy cost (F+E)/a. The reverse transition is the adjoint with reversed source momentum. Crossing changes the sign inside the temporal sum. In particular at zero spatial transfer the crossed density vanishes and the spatial current can be nonzero. At equal outgoing particle and antiparticle momenta both vanish. The anomalous bilinear carries zero net charge. A backward pole in a scalar two-point product by itself specifies neither this numerator nor its seagull.

## Projection test

**Certified**, W=8 on all three L=384,512,768 grids. Values below are rounded. The mesh changes without changing these particular rays. The crossed density uses s=−1,t=1 with the same incoming field-line label. Both columns for Jc use the same spatial numerator.

| Physical p/a→r/a | J196 | Jc | ρc forward | ρc crossed |
|---|---:|---:|---:|---:|
|0→1|.4263843|.4328681|1.0152065|.1746331|
|0→2|.6878105|.7437861|1.0813824|.4135520|
|1→2|.8445237|.8660736|1.0255172|.2309754|
|1→1|.7100555|.7100555|1|0|

For nondegenerate forward transfers LAW-0196 fixes J196=(F−E)/(2 sin(q/2)) and unit density. The Ward equation gives Jc/J196=ρc. Even the two equal-transfer rays 0→1 and 1→2 require different factors. A single spatial momentum-transfer multiplier fails. A change of basis acting by a ratio of external factors also cannot change both reciprocal matrix elements by the same positive factor different from one. Z3 checks both exclusions. The W=16 0→2 ratio still exceeds 1.082.

**Analytic limit with proved normalization inequality.** At fixed physical momenta p₀,r₀ send a to zero. Then E/a→A=√(1+p₀²), F/a→D=√(1+r₀²), and Jc→(p₀+r₀)/(2√(AD)). Meanwhile J196→(p₀+r₀)/(A+D). The ratio wherever defined tends to the arithmetic/geometric mean ratio. Lean and Z3 check its strict inequality for positive unequal energies after clearing factors. A finer mesh cannot remove this difference by itself.

**Scope.** This is an external axial test. A purely axial nonzero momentum mode has zero longitudinal projection onto a transverse photon in the three-dimensional Maxwell vacuum. Coupling an axially confined charge to modes with transverse momentum requires specifying how to restrict the gauge field to the wire. The wire Hamiltonian already makes a choice. The comparison above neither derives that confinement from four-dimensional face matter nor excludes alternate interpolations, extra vertices or a unitary reduction with induced many-body operators. To use both face branches as a common action one must also treat the normal density, Coulomb work, contact and vacuum response consistently. No numerical change of the nonperturbative gap follows just by crossing the source.
