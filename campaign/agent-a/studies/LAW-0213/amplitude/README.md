# What can a covariant fourth-order amplitude decide?

[Forecast](plan.md) · [Line extension](follow.md) · [Physical continuation](physical.md) · [Lean](Strip.lean) · [Replay](replay.sh)

**Independent physical audit.** The regulated forward amplitude can be integrated including its real part. At s=5 the projected-line result for spin-averaged Dirac probes is **−18.28236 + 132.32636 i** in units e_A²e_B²/(16π²). Its imaginary part agrees with the independent two-body optical sum. The subthreshold loop is regular. A fixed fourth-order calculation does not generate a bound-state pole or select a three-dimensional off-shell continuation. A separate leading threshold resummation gives a moving pole. This does not determine its fully dressed value.

## Action and scope

Use two distinguishable massive fields of opposite charges with minimal derivatives ∂+ieᵢA, either both Dirac or both complex scalar. Set m=ℏ=c=1, metric (+−−−). Add

    −F f(□) F /4 + μ²(A−∂θ) f(□) (A−∂θ)/2.

θ shifts with the gauge parameter. In the Maxwell control f(z)=(z+Λ²)/(Λ²−μ²). In the projected variant choose f(z)=1/[(z+μ²)d(z)] with d(z)=D_P(z+μ²)−D_P(z+Λ²), using the [fixed parent spectral law](../../LAW-0211/optical.md) in electron units. Both give transverse Euclidean propagator d(z), with D_P(z)=1/z for the control. Use μ=1/2, Λ=4 except where varied. The massive negative regulator contribution is auxiliary, with no claim of physical unitarity above regulator thresholds. The nonlocal projected kinetic term is supplied. Hold the line fixed in the expansion in the two probe charges.

Define S=1+iM with the total momentum delta suppressed. Take incoming p,q, p²=q²=1, w=p·q=(s−2)/2, zero transfer. Take the diagonal spin average of M on each line **before** forming any cross section. At finite μ use dimensional regularization for residual local divergences, on-shell masses and LSZ residues, and charge subtraction at zero. The self-energy includes the scalar tadpole. Its derivative in the external legs cancels the zero-transfer vertex correction by the Ward identity Γᵢ^μ(p,p)=eᵢ∂Sᵢ⁻¹/∂p_μ. Magnetic vertices vanish with transfer. A transverse vacuum polarization insertion carries the transfer squared, and the regulated propagator is finite there. Thus the e_A³e_B and e_Ae_B³ corrections vanish in this kinematics. We set the independent scalar cross-quartic contact to zero at the given finite cutoff. Taking Λ to infinity requires a separate quartic renormalization. The disconnected forward delta is excluded. The tree contribution is −4e_Ae_B w d(0).

## Complete two-line coefficient

Write M₄=e_A²e_B² C/(16π²). Fold the two photon orderings on each line into the [parent Compton product](../../LAW-0212/ward/README.md), splitting the scalar −2g contact equally. For each orientation take q′=±q, h=p·q′=±w. Both signs enter once because simultaneous reversal is absorbed by k→−k and the identical-line symmetry factor 1/2. With X=p·k, Y=q′·k, Z=k² the denominators are Z+2X+i0 and Z+2Y+i0, retaining both frequency poles. The numerator tensors on the first line are

    N_D = 4pp + 2(pk+kp) − 2Xg,
    N_S = N_D + kk − Zg.

Each contraction with k gives 2p(Z+2X), so summing photon orderings annihilates longitudinal terms. The product includes box and crossed box, both triangles and the double seagull. The [exact trace checks](tensor.py) give

    D = 16h²+(16h−8)(X+Y)+8hZ+8XY,
    S = D+4(X²+Y²)−8Z+6(X+Y)Z+3Z².

For the Maxwell control give the matter denominators weights a=uv, b=u(1−v), photon weights (1−u)t,(1−u)(1−t), with u,v,t∈[0,1]. Put x=a+bh, y=b+ah, c=ax+by, Δ=c+(1−u)[t m₁²+(1−t)m₂²]. Sum photon masses m₁,m₂∈{μ,Λ} with signs +,− per propagator. The shift k=ℓ−ap−bq′ and Lorentz tensor integration yield coefficients of 1,ℓ²,(ℓ²)²

    D₀=16h²−(16h−8)(x+y)+8hc+8xy,  D₁=10h,  D₂=0,
    S₀=D₀+4(x²+y²)−8c−6(x+y)c+3c²,
    S₁=D₁−6−9(x+y)+9c,  S₂=3.

For each orientation and mass choice integrate u(1−u)[N₀/Δ²−2N₁/Δ−6N₂ log Δ] over the cube. Mass-independent logarithmic constants cancel in the signed sum. These expressions follow by shifting the common regulated integral before removing the dimensional regulator. [Direct and analytically t-integrated quadratures](loop.log) agree to the frozen tolerance after refinement. The 32-node comparisons fail for some regulator changes.

| w | Maxwell Dirac | Maxwell scalar | Projected Dirac | Projected scalar |
|---|---:|---:|---:|---:|
| 0 | 12.947586 | 33.711206 | 12.949191 | 33.721788 |
| ±.5 | 28.077622 | 49.344549 | 28.080497 | 49.356463 |
| ±.8 | 61.277757 | 83.711780 | 61.283216 | 83.726408 |

[Interval control](cert.py) · [Enclosures](cert.log) · [Projected radial results](radial.log). Omitting one orientation violates crossing. A single scalar subtraction cannot flatten the response. At w=0 raising Λ to 8 gives scalar 44.04476 and Dirac 13.98760. These are regulated coefficients.

**Quadrature certificate for the first two columns.** On either u or v alone, with the other coordinates real, take the mapped Bernstein ellipse of radius exp(.1) on [0,1]. The real overshoot is below .00251 and |Im|<.0501. Write c=u²[(1+h)/2+(1−h)(2v−1)²/2]. On the real cube Δ≥.1u²+.25(1−u)≥.1. For complex u the real part loses at most .0501²+16·.00251 by projection to the real interval. For complex v the loss is at most 4·.0501². Hence Re Δ>.04 and |Δ|<20. From |a|,|b|<1.01, |x|,|y|<2.1, |c|<5 both constant coefficients have magnitude <500 and linear ones <110. A uniform integrand bound 10⁷ suffices. Cauchy's estimate on the ellipse gives Chebyshev coefficients ≤2·10⁷ exp(−.1j). Gaussian exactness through degree 511 and total positive weight one bound each integral error by twice the tail. Summing both coordinate errors, both orientations and four signs gives <4×10⁻¹³. Arb evaluates the 256-point tensor rule and exact t primitive with this allowance. The analytic error derivation is outside Lean.

**Continuum result.** [Forward.positive and regular](Strip.lean) prove positive Δ and continuity of the actual class of logarithmic and reciprocal parameter integrals over compact spaces with continuous inputs, for every −1<h<1. Use the cube with Lebesgue measure and absorb its weight in N. [Forward.noResidue](Strip.lean) proves vanishing would-be simple-pole residue. This proof applies directly to each finite Maxwell term. Compact positive spectral superpositions with a strictly positive infrared mass also fit by adjoining their two compact mass coordinates. The physical interpretation and embedding of the inputs are analytical.

## Second derivation and physical continuation

[Radial](radial.py) and [cut](cut.py) use z=−k²>0 after Euclidean rotation in the analytic strip with imaginary external vectors. The normalized four-dimensional angular average of 1/(z−2X) is H=2/(z+√(z²+4z)), from integrating the semicircle density. Combine the two matter denominators with one parameter and differentiate this one-denominator average. With a=(1+h)/2, b=1−a, their averaged reciprocal product is

    J=∫₀¹ 2 dx/[R(z+R)],    R=√z √(z+4a+4bx²).

Polynomial division and rotational averaging then give

    D̄=2+(8−16h−4z)H+(16h²+8hz+2z²−8z)J,
    S̄=D̄+2[h+(1−h)zH]+2zH+(8z−z²)J.

C is the sum over orientations of ∫₀^∞ z d(z)² times the applicable average dz. The projected line uses all original rows and their calibrated weights. The angular forms for |h|<1 follow by x=√(a/b)tan θ. Continue w→w+i0. For h=−w and w>1, put z*=2(w−1). In z<z* the square root is negative imaginary up to x=√[(z*−z)/(4b)]. Using a sine substitution there gives Im J=π/(2z√(b z*)). Use hyperbolic substitution on the remaining segment and a half-angle primitive. This is analytic continuation of the combined integral, not a direct rotation across a pinch.

| s | Line | Re C Dirac | Im C Dirac | Re C scalar | Im C scalar |
|---|---|---:|---:|---:|---:|
| 5 | Maxwell | −18.279730 | 132.316390 | −2.242988 | 140.126284 |
| 5 | Projected | −18.282357 | 132.326359 | −2.236713 | 140.137148 |
| 6 | Maxwell | −74.480519 | 168.227197 | −61.554969 | 175.681794 |
| 6 | Projected | −74.487975 | 168.241646 | −61.553912 | 175.697422 |

[Physical results](cut.log) are numerical. Split z=z*(1±exp u) where z* denotes the branch point, omit u<−30 and truncate the upper tail at u=32. [Coarse](coarse.log) angular quadrature misses the 10⁻⁶ refinement gate. [Mapping](mapped.log) the low endpoint quadratically passes it for complex relative change. Closed primitives stabilize the displayed figures. Z3 checks the two cut numerator identities. Independently integrate the tree probability over two-body phase space. In these units Im C=π√[(w−1)/(w+1)] times the uniform mean over z∈[0,z*] of d(z)² times 2[(2w)²+(2w−z)²−4z] for Dirac and (4w−z)² for scalar. Both agree. No bound on numerical tails or regulator-removal error is claimed. Development corrections included avoiding a shadowed spectral function and fixing an interleaved quadrature index before scoring the mapped control.

## Pole and off-shell interpretation

The invariant amplitude fixes none of the four instantaneous ultraviolet ratios. Density alone (.702608) already changes tree scattering. The transverse, full spatial and tapered continuations (1.702558,1.999901,.917027) can each absorb a different iteration in their irreducible term, as [the matching identity](../../LAW-0212/matching.md) shows. Forward spin averaging does not determine singlet partial waves or a hard repulsive kernel.

A separate **leading threshold** prediction uses the soft unit residue, attractive α=1/137.036, and μ→0 before the weak-coupling limit. Near threshold E=√s−2, repeated potential photons carry the same order when α/√|E| is order one. Use the [summed Coulomb Green function](https://arxiv.org/pdf/1402.5690#page=3) and its [digamma poles](https://arxiv.org/pdf/hep-ph/9803454#page=17) with unit color factor. The singular factor ψ(1−α/(2√(−E))) has poles at α/(2√(−E))=n≥1. For the ground state s=(2−α²/4)² to this accuracy. Thus the pole is in an invariant function before choosing a frame. No frame-by-frame interaction is refitted.

| P/m | Leading pole energy/m | Free pair minus pole, in 10⁻⁶ m | Frozen rest gap error |
|---|---:|---:|---:|
| 1 | 2.236056070 | 11.90736 | 11.80% |
| 2 | 2.828417711 | 9.41358 | 41.42% |
| 3 | 3.605543891 | 7.38462 | 80.28% |

[Forward.poleGap](Strip.lean) and [Arb](tensor.log) cover kinematics and arithmetic. The summed threshold formula is an external weak-coupling input to the matching argument. The finite-regulator four-point result alone has no such pole. No all-orders binding energy, infrared-finite inclusive rate or high-energy stability follows. Duration and length enter via the background Lorentz metric, masses, asymptotic propagation and supplied ℏ,c. A fundamental metric with the same records is allowed.
