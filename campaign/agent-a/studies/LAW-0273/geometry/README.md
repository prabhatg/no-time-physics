# What the real two-field trajectory omits

**The canonical global theory admits the proposed background and fails a stability test.** It has two disconnected sets of F-flat vacua. Near either set an extra massless scalar accompanies the axion. The omitted amplitude grows exponentially on the half-energy orbit and opens a second light decay channel in the cold theory. These results concern an isolated order sector. Coupling it to a bath, the trace force, supersymmetry breaking, supergravity or QCD changes the problem.

[Pre-score test](design.md) · [Symbolic and Z3 checks](proofs.log) · [Monodromy scan](scan.log) · [Interval check](band.log). Run `bash replay.sh` from here or by path with the study dependencies. The thermal, gauge and gravitational models are separate tests.

## Symmetric truncation, two vacuum branches

Use canonical global chiral multiplets S,T,X with phase charges +2,−2,0. With J=4ST/f² and W=X G²(1−J²), the scalar potential is

    V = G⁴ |1−J²|² + 64 G⁴ |X|² |J|² (|S|²+|T|²)/f⁴.

This follows from Σ|∂W|², with no D terms. On the order slice T=S*, X=0 only the auxiliary field of X can be nonzero. The involution (S,T) ↦ (T*,S*) and the vanishing first derivative at X=0 make this a consistent classical truncation in Cartesian variables. Unequal couplings of S and T to other fields need a separate check. Use the [global conventions](https://arxiv.org/abs/hep-ph/9709356) with ℏ=c=1.

At a zero of V, X=0 and J=±1. Each sign admits S≠0 arbitrary complex, T=±f²/(4S). The ordinary phase rotation acts within each sign. QCD wall number one on a single orbit does not count this extra choice. Every continuous interpolation crosses Re J=0 where V≥G⁴ for canonical fields. Equalities are accessible along real J through the origin. Even a pair of points with opposite products can therefore have the same energy and still belong to different components. Wall production, bias and cosmological survival do not follow without an initial condition and a full potential.

Any smooth nonsingular positive Kähler metric preserves these F zeros. A regular holomorphic deformation preserving global phase invariance and an F-flat broken vacuum leaves its complexified phase orbit F-flat. Indeed the holomorphic symmetry identity extends to complex rescalings S→λS and T→T/λ, and transforms the F equations by an invertible Jacobian. This argument assumes no D equations or other symmetry violation. A gauged phase can remove that multiplet but consumes the corresponding Goldstone. A renormalizable superpotential X(A+B J) with nonzero A,B merges the two branches into one and retains the flat orbit. Its origin quadratic 2 Re(A* B J) has nonzero mixed Hessian even for purely imaginary A* B. It changes the inherited flat origin. More general deformations can alter the branch count.

## Endpoint and cold decay test

Write

    2S/f = u+b+i(a+p),    2T/f = u−b+i(p−a),    √2 X/f = x+iy.

The real variables carry a common canonical scale f. Put m²=32G⁴/f² and c=u²(1−u⁴)/4. Differentiation about a real orbit gives the diagonal Hessian in units m², verified in [proofs.py](proofs.py).

| Mode | Mass squared / m² | At u=1 |
|---|---:|---:|
| radial u | u²(7u⁴−3)/4 | 1 |
| phase a | −c | 0 |
| opposite real displacement b | c | 0 |
| common imaginary displacement p | u²(3+u⁴)/4 | 1 |
| x and y | u⁶ | 1 |

At zero the Hessian vanishes. The b axis alone has V/G⁴=(1−b⁴)² and rolls downhill with either sign. At u=1 and a=p=X=0 the exact positive branch u²−b²=1 is flat even after permitting finite b. At fixed u=1 the b potential rises quartically, which would hide the flat direction if radial relaxation were forbidden. Away from the endpoints b is instantaneously tachyonic for u>1.

For canonical perturbations σ=f(u−1), B=fb, A=fa the cubic potential is m²σ(A²−B²)/(2f). The opposite signs give equal tree widths into each identical pair, m³/(32π f²) = 3.23712×10⁻⁹ GeV using f²=.938272×2.435×10¹⁸ GeV² and G=1555848.307 GeV. Each is .0056401 of the initial plateau Hubble rate. A remaining massless species could modify the inferred radiation fraction. The widths are vacuum observables of the isolated action, with no occupation enhancement or proof of thermalization.

**Stronger conditional identity.** Choose [Kähler normal coordinates](https://arxiv.org/abs/hep-th/0006027) at any regular global F-flat vacuum of a two-derivative chiral theory without D terms. The metric there is identity with zero first derivatives, so there is no cubic kinetic vertex. Let L=(B+iA)/√2 be the massless chiral direction from the broken phase and its real partner. Then Wᵢ=0 and WᵢL=0 at the vacuum. For any real massive normal mode, the cubic term with this mode and two L legs can only come from the cross of a linear massive term in Wᵢ with WᵢLL L²/2 plus its conjugate. The real two-by-two coupling matrix is therefore traceless. The diagonal pair widths are equal, possibly both zero. Off-diagonal production is allowed. This conclusion uses holomorphy and the absence of a linear massless term. The Z3 check verifies only the final square identity. No equality of loop-corrected rates is asserted.

## A matched rival and a released coupling

First change only the X metric via K=|S|²+|T|²+|X|²/[1+4(|S|²−|T|²)²/f⁴]. This is regular near the slice. The b squared mass gains u²(1−u⁴)²/4 in m units, preserving both zeros and the cold cubic. It changes the oscillation instability.

Next add the phase-invariant scalar potential

    ΔV = q m² |S−T*|² [1+ζ(2(|S|²+|T|²)/f²−1)] / 2,

with q≥0 and 0≤ζ≤1. This nonnegative deformation preserves the whole prescribed slice and its tangential derivatives. The transverse b curvature becomes c+q(1−ζ+ζu²). At ζ=0 the soft mass lifts both endpoints, at ζ=1 the dimension-four breaking term leaves zero quadratic mass at the origin, with positive leading b quartic for q=1/4. At q=1/4, ζ=0 the mass stays positive across the half-energy oscillation but becomes negative near u⁴=2. At ζ=1 the curvature is u²(2−u⁴)/4. Both set the cold width into B pairs to zero at threshold. Both lift the old negative-product vacuum because |S−T*|>0 there. The remnant pattern of defects depends on the dynamics.

For 0<q<1/4 the tree width ratio is (1−2ζq)²√(1−4q). At q=1/16, equal cold masses and the same tangential action allow .866025 (soft) and .663051 (quartic). Thus a pole fit cannot alone calibrate the reheating width. These specific lifts and the normal-coordinate argument are exploratory extensions. Neither is a demonstration of radiative stability.

## Periodic stress

For energy G⁴/2, start at u⁴=1+√(1/2) at rest. In time mt the orbit satisfies u″=u³(1−u⁴)/4. For each mode integrate both independent solutions of δ″+[k²/m²+M²(u)/m²]δ=0 over one period. The growth exponent per m is acosh(max(1,|trace|/2))/period. The numerical [time solver](scan.py) finds period 7.86329. Peak drift is less than 10⁻⁵ between DOP853 tolerances 2×10⁻¹⁰ and 10⁻¹². Zero-mode radial and phase traces agree with 2 within 5×10⁻⁸ and determinant drift is below 3×10⁻⁸. The full saved grid suppresses growth below 10⁻⁶.

| Mode or rival | Peak k/m | Peak exponent / m |
|---|---:|---:|
| u | .360 | .122641 |
| a | .405 | .086679 |
| b | .365 | .076976 |
| p | 1.320 | .000525 |
| X | .095 | .046602 |
| b with modified X metric | .285 | .077649 |
| b with q=1/4, ζ=0 | .615 | .025858 |
| b with q=1/4, ζ=1 | .640 | .016590 |

Only p fails the .001 growth screen. A positive instantaneous curvature does not ensure stability. The soft threshold control shows why closing a vacuum decay channel does not suffice.

After scoring, an independent integration variable checks the b band using the [LAW-0267 interval transport code](../../LAW-0267/band.py) adapted in [band.py](band.py). For u⁴=1+√e cos α use dt m/dα=u⁻³. Taylor transport of the fundamental matrix over a half-cycle uses 40 steps with interval twelfth-order remainders bounded by the local generator exponential. Reflection and unit determinant give the full trace. Arb encloses growth above .06 m for every fixed |e−.5|≤.0005 and |k/m−.365|≤.0005. The second axial harmonics of both parent boxes pass .069 m for this energy interval using either continuum or nearest-neighbor spatial dispersion, with continuous time. This is a fixed periodic orbit result. Expansion, noise, drifting transfer matrices and nonlinear energy partition need additional analysis. The proposed truncation is dynamically fragile. No late abundance has been computed here.

Phase counts use a prescribed background time and m. Mode labels use an independently supplied physical box length. Neither scale follows from an event order in this test. A metric with identical records remains allowed.
