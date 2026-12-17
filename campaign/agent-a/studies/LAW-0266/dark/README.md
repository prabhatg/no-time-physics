# A dark-sector crossing exists, but its position requires a subtraction condition

At μ=N a single real Yukawa gives the **Higgs mass-parameter target at N=1368.44355 GeV and y=.005645369**. This is a conditional match in the split sector. The same calibrated gap and relic admit other masses, and the isolated match disappears at μ=N/2. A four-background comparison retains a measurable shape in the restricted operator basis.

[B #570](https://github.com/prabhatg/no-time-physics/pull/570) · [Design](design.md) · [Scan](scan.py) · [Log](test.log) · [Related spectral analysis](../spectra/README.md). Run `bash replay.sh`. The [inherited relic evaluator](../../LAW-0264/proton/freezeout.py) is copied into this directory. Units are GeV.

## General phase and full mixed one-loop dependence

Use left Weyl fields (L,Lᶜ,N) with symmetric mass matrix rows (0,m,u), (m,0,w), (u,w,N). Along the neutral Higgs background t=H†H set u=y√t, w=y′√t. Choose N>0, m=|m(Φ)|, y≥0 and put the invariant phase arg(uw m* N*) into y′ after rephasing. Write X=N², d=m², T=|y|²+|y′|², s=Tt, p=|yy′|/T and c=cos(arg(uw m* N*)). The squared Takagi masses solve

    P(x)=(x−d)²(x−X)−2s(x−d)(x+2Nmpc)+s²(x−4dp²)=0.

For all Φ,t the neutral MS-bar determinant is −Σ x²[ln(x/μ²)−3/2]/(2B), B=16π², with the continuous zero convention. Charged states cancel in the mixed contrast. For a simple root use x_s=−P_s/P_x in the derivative. At t=0 the light roots are degenerate. Expanding the heavy eigenvalue and the sum of the light pair gives exactly

    C(d,c)−C(0) = 2T(d+2Nmpc)/B [1 + r ln r/(1−r) + ln(μ²/X)],   r=d/X,

where C=∂V/∂t at t=0. Use the continuous limit at r=1. This reproduces the small-d result for y′=0, but r=.7744 at N=1250 and the suppression is substantial. The origin here means m(0)=0. For a bare L the mass and phase never change, and the secant is zero. Seven has no N.

There is **no scheme-independent absolute potential supplied by this loop**. The scheme-independent comparison must project out local terms or specify physical matching. The trace of the fourth mass power is

    2d²+X²+4s(d+X+2Nmpc)+2s².

The explicit derivative per ln μ² is this trace divided by 2B. Add the allowed local potential terms. At this order their scale derivative cancels the displayed expression with opposite sign. In particular a mixed counterterm has slope −2[T(d+X)+2N Re(m* y y′)]t/B in an N-real convention. This includes Higgs mass renormalization. For m∝Φ a portal κ|Φ|²t absorbs the d term, with dκ/d ln μ²=−2T m(f)²/(B f²) at fixed other inputs. For higher profiles include d(Φ)t separately. With both Yukawas the last term requires explicit phase-breaking operators for nonzero winding. Independent finite coefficients are matching data.

A subtraction-independent shape at y′=0 follows in the basis 1,z,D(z), with z=|Φ|²/f², D=d(z)/d(1). Use S₂ with D=z⁵(3−2z)² or quadratic with D=z². Write R(z)=C(z)−C(0)−z[C(1)−C(0)]. At the mass crossing form

    R(1/4) − R(1/2) [D(1/4)−1/4]/[D(1/2)−1/2].

The result is −.0205749 GeV² for S₂ and −.0206461 GeV² for quadratic. All three local shifts and the explicit μ variation cancel algebraically. Arb checks a ten-unit shift in ln μ². Additional local operators outside this basis can change it. No experiment capable of dialing these four backgrounds is assumed.

## Crossings and rivals

For y′=0 and the fixed recoil gap δ=.001991465, use the [exact signed roots](../../LAW-0263/options.md) l,−l−δ,N+δ with l(l+δ)=m²N/(N+δ), and y²v²/2=δ[(N+δ)−m²/(N+δ)]. Take m(f)=1100 and v=246. Vary N with y recalibrated. Hold mixed finite coefficients zero at μ=N for this trial. The target is κ₀ f²=.0989117643 GeV². We test the size of the mixed term separately from pure vacuum subtractions.

| N | y | Leading secant | Exact tadpole at v | Mixed energy divided by v²/2 |
|---|---|---|---|---|
| 1250 | .00430818 | .03481259 | .03481257 | .03481258 |
| 1368.44355 | .00564537 | .09891176 | .09891175 | .09891176 |
| 10000 | .02549898 | 9.425405 | 9.425413 | 9.425409 |

The mixed energy is V(d,s)−V(d,0)−V(0,s)+V(0,0) at s=Tv²/2. At μ=N the three crossings occur at 1368.44354916, 1368.44357510 and 1368.44356213 respectively. The Arb endpoints in the log bracket a sign change for each continuous function. These statements certify existence and do not claim uniqueness. A minimized moving Higgs vacuum differs from the fixed-amplitude contrast. Precision displayed isolates the different definitions, with no comparable physical accuracy.

The leading cold tangent divided by the target is −1.11175 for S₂ and −2.22350 for quadratic at the secant crossing. An affine tree portal would give +1. The leading one-Yukawa bracket at μ=N/2 is negative for every N>m because ln r<0 and 1−ln 4<0. At μ=2N even the 1250 point is above target. Varying μ with the counterterm run consistently instead leaves the matched physics unchanged to this order. The apparent coincidence spends the chosen finite boundary and the fitted N. It does not predict the Higgs portal or scalar tilt.

## Scan and phenomenology

The log gives 55 numerical cases with N=1250, the first crossing, 1500, 2000 and 10000, |y′/y|=0,.5,1 and phases 0,π/4,π/2,3π/4,π for nonzero ratios. Each norm is solved by SVD and a numerical root, then the squared roots are independently enclosed by three disjoint polynomial sign intervals using Arb for the rounded inputs. The gap is within 10⁻⁹ GeV of target. The last column compares the neutral determinant at opposite phase cosine. A zero for c=0 does not imply phase independence. The equal-Yukawa choices at the first crossing give roughly +.12305 and −.12305 GeV² for aligned and opposite phases. The [PQ assignment](../../LAW-0264/controls.md) allows only one of the two couplings with an exact winding mass and constant N. Both nonzero violate that selection rule and can induce a large angular potential. These phase stresses are excluded as protected solutions. Bare L permits two couplings but cannot generate the desired contrast at fixed mass.

All cases retain the chosen gap above the [illustrative Xe, W and solar Fe thresholds](../../LAW-0262/dark/README.md) .404, .512, .528 and .754 MeV. This covers endothermic kinematics, not elastic loops, EDMs, lifetimes or a velocity likelihood. The charged gap column includes the inherited .355 GeV heavy-doublet estimate. The rest of the particle and gauge spectrum would require a new fit at the changed N.

For the relic test add an inactive-in-annihilation Majorana species in chemical equilibrium with the doublet. Its Maxwell–Boltzmann number ratio is (N/m)² K₂(xN/m)/(4K₂(x)), x=m/T_bath. Multiply equilibrium yield by one plus this ratio and divide effective annihilation by the square. Use the same radiation bath, g=86.25, x=14 to 500, negligible late singlet density and an annihilation-only tail. Tightening the relative tolerance from 10⁻⁸ to 10⁻⁹ gives changes below 10⁻⁷. At the crossing Ωh² changes from .11246766 to .11248279. The inherited nuisance multiplier .934973 gives .120, inside the [.8,1.2] rate window. All five masses bracket .120. This numerical approximation neglects detailed singlet annihilation, electroweak corrections, conversion failure and late entropy. It cannot promote any phase stress into a precision relic fit. The expansion rate and recoil geometry remain external inputs.
