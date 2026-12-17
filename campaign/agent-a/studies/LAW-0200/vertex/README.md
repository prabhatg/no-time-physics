# Which magnetic coupling can observers identify?

**Certified ambiguity.** The same free matter spectrum, linear current, electric work and soft light speed allow a change of the W=16 photon phase speed at P=2 from .990963 to .955491. Even a measurement of the complete transverse propagator at the zone edge misses this change. A stronger rival preserves *every axial propagator* and every uniform flux energy. It changes a mixed static inverse response by about .02325968 per complex field at the rounded coupling.

[Original test](plan.md) · [Axial poles](axial.log) · [Mixed extension](mixed.md) · [Nonlinear extension](flux.md) · [Lean](Compact.lean) · [Z3](restrictions.py) · [Link arrays](links.py)

## Same calibration, different answer

I received the LAW-0199 rounded dispersion at η=0 and the proposed β term. I specified the axial attack before seeing the new bulk scores and computed β independently. The two extensions followed the first axial run. All claims concern the zero-field quadratic saddle except the stated finite-flux calculations. Canonical time, oriented spatial pitch and the preparation of static fields or calibrated wave sources are external. A metric giving the same records remains possible.

For the plaquette angle Φ in a spatial plane ij, put B=(exp(inΦ)−1)/n. Apply a real symmetric nine-face averaging stencil to B within the plane, then take its absolute square. Add β/a² times this scalar to the charged matter potential for each plane. Average over the four incident face centers per site for reflection symmetry. This convention agrees with the oriented original at quadratic order and uniform flux. For one oriented anchoring it also reproduces the original term pointwise at n=1 without smoothing, since the two path amplitudes have equal magnitude and relative phase Φ. Averaging the **squares** over anchors costs no extra form factor in the quadratic trace.

Use the same integer n on both species. Link gradients cancel on each face. All additions are nonnegative even with signed stencil coefficients. They vanish to first order at zero field and vanish on all flat spatial connections. Thus the free charged dispersion, zero-field neutral bubble, one-current matrix elements and density response are unchanged. The correction to a spatial Hessian comes entirely from the second variation of the potential. For a wave in the ij plane, with unit polarization along the transverse lattice curl direction, this adds

    β a² U (kᵢ²+kⱼ²) F(u,v)²,     kᵢ=2 sin(aqᵢ/2)/a,
    u=cos(aqᵢ), v=cos(aqⱼ),      U=Σp 1/x(p) divided by the volume.

Here x is the charged energy. Indeed the linearized B is i times the curl of the link angles for both n=1 and n=2. The trace variation of √K supplies 1/(2x), canceled by differentiating a square twice. The correction is independent of frequency and has zero longitudinal projection. The same β makes all soft corrections equal when F(1,1)=1.

Write g for the rounded axial energy squared minus one and let ⟨·⟩ denote the same volume sum as U. The independent soft calibration uses K=⟨g′₁²/(16x⁵)⟩, H=5⟨g′₁²g′₂²/(64x⁷)⟩ and β=(K−H)/(a²U). It gives .0023516369 within 10⁻¹⁰. The rounded prescription is .00235164. The detector couples to the same unsmoothed link angles in every law.

First take separable weights (d/2,1−d,d/2) in each direction, 0≤d≤1. Then F=(1−d+du)(1−d+dv). Costs include one neighbor layer and, at n=2, two windings. The null omits the curvature term. **Certified** speeds √z/P for W=16,L=64 at β=.00235164 and twist subtraction follow, each within .000001. The gate is |speed−1|<.01.

| P | Null | d=0 | d=1/2 | d=1 |
|---:|---:|---:|---:|---:|
| 1 | .923379 | .997765 | .992426 | .987264 |
| 2 | .917999 | .990963 | .971942 | .955491 |
| 4 | .891931 | .961144 | .910384 | .891931 |
| 8 | .694982 | .752174 | .694982 | .752174 |

Only d=0 passes at 2. Even d=0 fails at 4 and 8. All roots lie below the free pair edge. Removing the twist subtraction or using the exact soft β leaves every gate unchanged. At P=8 the curvature multiplier is (1−2d)², equal for d and 1−d. At P=4 the multiplier (1−d)² identifies d. Matching the original *curvature part* within 1% there allows d=.005 and rules out d≥.00502. This requires isolating the known background by subtraction. The tolerance is on the difference.

## How many readings suffice?

**Proved for cleared rational weights in Lean and certified for real weights in Z3.** Expand to the symmetric nine-face class. Give the central face weight 1−2d+r, the four axial neighbors total 2(d−r), and the four corners total r. Then

    F=1−d(2−u−v)+r(1−u)(1−v).

All axial records at quadratic order lose r. For d=0, r=−1 hides against r=0 but cancels the added curvature response at (4,4,0). Signed coefficients cost destructive interference before the square. The static Hessian difference there is 4βU, enclosed by [axial.py](axial.py). This probe needs a second wave direction and a transverse polarization. For nonnegative weights and d=0 only the original survives. For d=1/2 even nonnegative weights permit r=0 or 1/2.

With signed weights, the two axial readings at 4 and 8 fix d. Mixed readings of the isolated multiplier F² at (4,4,0) and (8,8,0) fix r except possibly at d=3/4. At that value r=0,1 agree on both. A third mixed reading at (4,8,0) always suffices with those two. With nonnegative weights one mixed reading at (4,4,0) suffices because F there is the center weight. [Direct reconstruction](invert.md) gives a finite-precision test. Let X,Y be the two axial values of F² and A,B,C the three mixed ones in the order above. In this class one can reconstruct the signed stencil **without taking square roots**.

    4d = Y − 4X + 3
    8r = 16A + B − 8C + 5 + 2Y − 16X

Lean proves the cleared identities. Z3 certifies that if each normalized reading has absolute error at most ε, the recovered d and r have errors at most 5ε/4 and 43ε/8 respectively. Error in the baseline subtraction and magnetic calibration must already be included in ε. This bound uses no prior restriction on the signs.

## Nonlinear control

**Certified bounds conditional on the static oscillator energy.** Uniform flux is allowed here since the torus side is divisible by four. The squared n=1 and n=2 costs differ by (1−cosΦ)². All quadratic data coincide, yet at π through one plane they differ by 4 per plaquette. At fixed links this adds m=4β/a² times identity to the n=2 matter operator. Its spectrum before this shift lies between 1 and D=1+3g(π/a) by the separate unitary shifts and monotone rounded symbol g. The energy density difference is at least m/(2a³√(D+m)), above .0431. Thus the π reading identifies n in this two-winding class. The unrestricted claim fails. The additional positive term β sin⁴Φ/a² hides even at π. At π/2 it shifts the n=1 operator by m/4 above its existing m/2. The density difference exceeds .0107 by the same bound. These finite fluxes require externally prepared links and work. They probe a static cost, with no claim that an autonomous observer can generate the backgrounds.

## Replay

Run bash replay.sh. [Arb](axial.py) folds two ordinary reflections and the reflection around −P/2. It sums the seagull and pair response separately, keeping the uniform twist. NumPy proposes roots. Arb verifies the signs at speed endpoints and shows every mode with nonzero transverse current lies strictly above the minimum pair energy. The inverse kernel decreases strictly in z below that edge since each nonzero current contributes −R z/(s²−z) with R>0. The log uses ±1 tick of 10⁻¹⁰ for all real quantities, first exact soft β then rounded β in the labeled tests. An initial edge scan missed the reflection index and raised an index error. An initial real-space check double-counted axial weights and failed. Both were corrected before acceptance. [Rational checks](links.log) now verify all 40 wave factors on periodic link arrays with an added gauge gradient, plus both flux backgrounds. No interacting recoil, continuum extrapolation of these differences, or empirical validation follows.
