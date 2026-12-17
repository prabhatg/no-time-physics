# Replacing a prescribed current by created carriers

[Grid](grid.md) · [Equations](plasma.cpp) · [Driver](plasma.py) · [Scores](plasma.log) · [Selected trajectories](paths.csv) · [Earlier sections](section.log)

## Gauge fields and matter from one candidate

Use the [parent gravitational and axial action](../LAW-0251/dynamics.md) in flat expanding 3+1 FLRW with signature (−+++), Jordan time, ℏ=c=1 and periodic spatial averages. Replace the charged matter by two complex scalars Cᵢ of equal mass M_c, each charged under just one rotated U(1). The additional terms per √−g are

    −Σᵢ [ |(∂−igAᵢ)Cᵢ|² + M_c²|Cᵢ|² + λ|Cᵢ|² H†H ] .

Here H is a Higgs doublet, g=.3. Opposite charges carry a gauge current without an axial fermion anomaly. This deliberately tests a change in particle content. The local pair rate and annihilation kernel are effective closures. They do not solve a thermal electroweak plasma. For the contact interaction, two distinguishable massless complex output channels give σv=λ²/(16π ε²) in the center of momentum at energy ε per incident scalar. Include a competing coefficient .04 in the same units for hidden losses. It is a stress parameter, not a calculated electromagnetic cross section. Assume immediate deposition and no inverse reaction. Bare mass, couplings, initial mode and occupation remain independent choices.

Take a circular transverse curl eigenfield of constant magnitude in one original gauge species. In the charge basis this gives equal parallel electric and signed magnetic amplitudes per copy, each physical field G²/√2 times e,b respectively. The transverse direction rotates with position along the propagation axis. With longitudinal momenta along the local polarization there is no magnetic deflection. The pressure trace is explicit. FLRW replaces directional stresses by isotropic averages across domains. Anisotropic gravity and fragmentation could invalidate this truncation.

## Autonomous equations

Use G=1500 GeV, A₀=G⁴, reduced M=2.435×10¹⁸ GeV, m=5 meV, x=mt, u²=A₀/(3M²m²), r=f/M, q=φ/(2M), l=q′, Y=R/(3m²), V=Y′, N=ln a and h=H_J/m. K=2l²/(3u²), Uφ=(1−q²)². Densities below use A₀. In each of four equally populated species/sign streams use the same magnitude convention with opposite signed momenta. Let n be total number density in units n₀=√2mG²/g, P the sum of longitudinal momenta weighted by charge sign per volume in units A₀, U the carrier energy, W=U²−P², v=P/U and d=M_c n₀/A₀. Replace the second velocity moment by v². The physical rest-energy floor is U≥dn. This closure preserves energy while losing information about the spread and signs of different birth cohorts.

For the absolute physical fields E,B of one copy take the [scalar rate](https://arxiv.org/abs/hep-th/0301132)

    w=(gE)² exp[−πM_c²/(gE)] (z/sinh z)/(8π³),   z=πB/E.
    S=4w/(mn₀),   γ=n n₀(λ²+.04)/(64πm ε²),   ε=A₀U/(n n₀).

Take zero rate at E=0. Ignore finite magnetic energy of transverse excitations at birth, so the rest work is the minimum cost. With p=k exp(46−N), μ=2l/r and Q the deposited radiation,

    b′=pe−2hb,    e′=(μ−p)b−2he−nv−dS/e,
    n′=S−(3h+γ)n,   P′=ne−(4h+γ)P,
    W′=2dUS−(6h+2γ)W,   Q′=γU−4hQ,
    l′=3u²q(1−q²)−3hl−3u²eb/(2r),
    V′=u²[4Uφ−2K+U(1−v²)]−Y−3hV,
    (1+Y)h²+hV=u²[K+Uφ+(e²+b²)/2+U+Q]+Y²/4.

Use the positive root, v=0 when empty. From U=√(W+P²) one obtains U′=nev+dS−γU−hU(3+v²). The electric field pays for acceleration and particle creation. W−d²n² has nonnegative source 2dS(U−dn) and linear dilution. The visible share is λ²/(λ²+.04) of Q. No hand reset, timer or density switch enters this system. A common flaw of a cold moment treatment is that cohorts reverse together. Apparent bursts on these reversals need comparison to kinetic transport.

## Time-dependent electric response

At fixed n,W, differentiating the conduction current nv gives the restoring coefficient Ω_parallel²/m²=n²(1−v²)/U. The transverse cold estimate is n²/U. Both vary with creation, expansion and losses. Equivalently each charge sector has ω_p²≈g² n_phys/(2ε) for the latter. Ultra-relativistic streams can carry substantial energy with almost no longitudinal restoring response. A static Debye mass cannot replace this calculation.

For a separate Drude description with J=Ωc, ċ+(2H+ν)c=ΩE use the [integrated work identity](../LAW-0251/bound.md) on any interval with positive differentiable Ω. Write z=1/Ω. The boundary term becomes [ωzμ〈c·XB〉] and inside the integral the coefficient of c·XB becomes z[(H+ν)μ−μ̇+μΩ̇/Ω], with the curl term multiplied by z. The extra derivative has no smallness guarantee. Starting empty requires retaining the earlier interval's work and taking the boundary limit, so the constant-Ω veto does not automatically apply. A shifted electric field gives a stronger result for the [new plateau](exit.md) with its small excursion.

## Score and limits

Use the old hilltop strictly as a stress source. Start q=10⁻¹⁶, l=uq(√21−3)/2, Y=4u²,V=N=0 and no carriers. At q=.1 prepare a circular seed e=b=10⁻²⁷, costing 10⁻⁵⁴ A₀. This is a classical coherent preparation. The phase control changes the sign of e. Mass zero labels the disabled source. The C++ DOP853 tableau uses SciPy and the embedded fifth-order estimate with component thresholds. The endpoint x=480 tests an early burst, without assuming final exit. Times −1 denote missing events. Birth means n first exceeds .01. Hit uses total received energy D. Trial counts include rejected steps.

* 25 of 48 settings reached the endpoint at both tolerances, including six disabled controls. None of the completed cases deposited more than 7.35×10⁻²³ A₀ visibly. The largest changes on the paired significant peaks were .268% in field, .070% in carrier count and .0071% in visible heat. These tests are conditional on completion.
* At r=.005, k=3, mass 600 GeV, λ=1, the peak carrier energy is .08476 A₀, yet peak visible energy is only 1.13×10⁻²⁷ A₀. Number density peaks near 1.04×10⁻⁴ GeV³. For all n_phys≤n_max the instantaneous visible power ≤λ² n_max²/(64π M_c). Even at λ=3, M_c=200 GeV, reaching D in 480/m needs n_max≥1.168 GeV³. This bound assumes equal streams and the contact kernel. The energy scale of a dilute accelerated population is not its temperature.
* **23 settings remain unresolved.** At tighter tolerance eight hit the minimum dt (rows=−1, zero diagnostic placeholders), 15 hit two million steps (−2 with partial diagnostics). Some partial runs appear to heat past D. They cannot be treated as passes or exclusions. Example 14 gives .00989 A₀ visibly before stopping at x≈446.43. The [follow-up](section.py) uses extended elapsed time, a smaller step floor and stops at the first accepted point with number ≥1 GeV³. It recovers 20 early sections at tighter tolerance, with three still step-limited. Heat at all scored follow-up endpoints remains below 2×10⁻¹⁴ A₀ at that tolerance. None tests subsequent equilibration.

These results do not measure a viable fraction of a continuous parameter space. They expose a transition between small-number acceleration and rapid plasma dynamics. A full solution must include a distribution of birth times, secondary emission, inverse scattering, occupation and plasma masses. The independent calibrated potential fails before needing that extrapolation.
