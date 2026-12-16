# One source, three readings

[Forecast](plan.md) · [Algebra](Source.lean) · [Z3 and exact derivatives](check.py) · [Numerical values with interval checks](line.log) · [Operational follow-up](instruments.md)

## What is assumed

Work on a prescribed four-dimensional Lorentzian metric (+−−−), perturbatively near Minkowski space, ℏ=c=1. Use infinite volume and decaying static fields, retarded radiation, and the usual vacuum propagator for exchange, continued to spacelike Q≥0. The chosen spin-one eigenmodes have squared masses t=μ²,1 and positive source residues 1,1/16. Default μ=.5. The charge is fixed at e²=16π²/z₀=.4996981043 from the [earlier calibration](../LAW-0205/action.md). In canonical units add to the matter action

    Σᵢ ∫√−g [−Fᵢ²/4 + (√tᵢ Aᵢ−∂θᵢ)²/2 − e√wᵢ Aᵢ·j] d⁴x.

Take j to be the sum of the Dirac number current, any conserved external test charges, and ∇ᵦMᵃᵇ for antisymmetric transition magnetization. The last current has zero divergence by antisymmetry and symmetry of Ricci curvature. The gauge shifts are Aᵢ→Aᵢ+dαᵢ, θᵢ→θᵢ+√tᵢ αᵢ, with the corresponding matter phase. The [pair action](pair/README.md) adds a local neutral pseudoscalar. Its rest cost, the transition matrix element and the pump are independent inputs. The test charges and magnetization are ideal sources. They have not been derived as bound eigenstates of that Dirac Hamiltonian.

Integrating the vectors once between conserved currents gives e²D(Q), D(Q)=∫dν(t)/(Q+t), where dν=Σwᵢ δ(t−tᵢ)dt. The same line enters the two charged self-energies, production and exchange, the field stress and radiation. At one loop the selected fermion adds a matrix vacuum polarization along the current direction. The [vacuum calculation](vacuum/README.md) shows that retaining both pole masses and residues already needs further calibrations. We distinguish the tree transfer, its explicitly included loop terms, and a possible all-order theory.

## Stress carried between two currents

**Analytical variation, proved algebra and certified contractions.** Use external conserved sources as fixed current densities, with polarization along y, wave numbers k,p orthogonal to y, Euclidean Q=k²,R=p² and transfer l=k−p. For a metric variation in directions a,b orthogonal to y the transverse action reduces to that of a massive scalar for each mode. At stationarity varying the action differentiates the kinetic, volume and mass terms at fixed fields. Remove external source amplitudes and e². In the stress sign convention of LAW-0205 the insertion between the two propagators is

    Γ_ab = A(k_a p_b+p_a k_b−δ_ab k·p)−δ_ab H,
    A=∫dν/[(Q+t)(R+t)],    H=∫t dν/[(Q+t)(R+t)].

In particular QA+H=D(R), RA+H=D(Q) and l·Γ=D(R)p−D(Q)k. This source variation measures a propagator insertion. The inverse-field vertex would have external legs amputated. At Q≠R, A=[D(Q)−D(R)]/(R−Q), and A=−D′(Q) on the diagonal. [Lean](Source.lean) proves the finite sum identity. Omitting H loses 51.13% of the first contraction at Q=.25,R=1. For orthogonal k,p project onto nn−zz with n parallel to Rk+Qp and z perpendicular to both and y. The transverse traceless projection 2QR A/(Q+R) is .65 at this pair and .09737557 at Q=4,R=16, respectively 1.5625% and 5.078125% above the single light mode. All four signs are positive in this convention. Absence of either current gives zero.

These are minimal Hilbert stress predictions. A curvature coupling such as Ricci contracted with a field-strength bilinear vanishes on flat space yet can shift the transverse response at nonzero transfer. Explicitly add λ(l²δ_ac−l_a l_c)(l²δ_bd−l_b l_d)(k_c p_d+p_c k_d). Both contractions stay fixed, and the stated projection shifts by 2λ(l²)² QR/(Q+R). Its coefficient is set to zero as an assumption. Flat radiation cannot rule it out.

## Binding stress in a controlled limit

**Certified external-source test.** Opposite static unit charges at z=±L/2 have interaction energy, after subtracting both self energies,

    V=−e²/(4πL) ∫ exp(−√t L) dν,
    F=V′(L)=e²/(4πL²) ∫ (1+√t L) exp(−√t L) dν.

F is the magnitude of attraction. On the symmetry plane the potentials cancel identically, leaving only normal electric fields. Each normal field has magnitude e√w L (1+mr)exp(−mr)/(4πr³) with r the distance to either charge and m=√t. Thus T^zz=−E²/2 per mode. Integrate the traction with area 2πr dr. The radial primitive of (1+mr)² exp(−2mr)/r⁵ is −(1+2mr)exp(−2mr)/(4r⁴). [Direct Arb integration](line.py) from L/2 to 150 with an exponential outer bound independently agrees with F at L=1,2,4. For L=2, V=−.007482484 and F=.007566571. The extra mode increases F by 3.449%. This verifies momentum transfer including the interaction energy in the heavy static limit.

The vector stress diverges by minus the force density exerted on the currents. Charges alone must be held apart. For the separated interaction piece the integrated longitudinal field stress is −LF, from the first spatial moment of its divergence. A stationary strut carrying +LF in integrated stress cancels it. Its work changes by −F dL in a quasistatic change without loss. A spatially uniform lapse variation multiplies the total static energy including the negative V and support energy. Dropping the support makes the integrated stress nonzero and spoils the boost of a closed system. The strut's energy, switching and stresses at nonzero momentum require its own dynamics. This check neither computes the full moving composite metric vertex nor derives nonlinear Einstein equations.

## Inferring the same insertion from radiation

**Analytical sum rule in the free-mode model.** For an immobile magnetic transition of moment d and gap ω, the rest current is the curl of a point magnetic moment. A mode of momentum k contributes an amplitude proportional to e√w (k×d)·ε. Longitudinal modes give zero. Summing the transverse polarizations gives k²d² sin²θ. With one-particle measure d³k/[2E(2π)³], angular integral 8π/3 and 2πδ(ω−E), the leading emission width is

    γ(ω)=e²d² G(ω²)/(3π),   G(x)=∫ (x−t)₊^(3/2) dν(t).

The massless limit gives the magnetic dipole law. The support absorbs momentum at negligible energy cost. Free recoil would replace k²=x−t by (x−t)[1−ω/M+(x−t)/(4M²)] for a parent of mass M and daughter M−ω. Already the k³ factor at gap 16 requires a mass of order 2400 for a percent approximation without cancellations. A finite source form factor, switching and corrections to the transition current can invalidate the predicted transfer.

Let b be the squared upper scan gap. Define

    D_b(Q)=(5/2)∫₀ᵇ G(x) dx/(x+Q)^(7/2)
          =∫ [(b−t)₊/(b+Q)]^(5/2) dν(t)/(t+Q).

Differentiate the right integrand in b to verify the equality and use nonnegative integration to exchange the order. The [exact check](check.py) verifies this primitive. [Independent quadrature](line.py) uses x=t+y². Nonnegative convergence gives D as b grows. The divided difference yields A_b for distinct waves. On the diagonal use the positive kernel (35/4)/(x+Q)^(9/2). With W=∫dν one has G(x)≤W x^(3/2), so

    0 ≤ D−D_b ≤ 5W/(2b),     0 ≤ A−A_b ≤ 35W/(8b²).

The second estimate follows from averaging the diagonal kernel over the interval between Q and R. The extra inverse power is the cancellation of the wave-independent leading tail. [Finite spectra and estimates](line.log) use gaps 2 through 128 on the frozen dyadic grid. The largest relative errors over Q=0,1/16,1/4,1,4,16 and the four unequal projections are

| Upper gap | D error | A error | Certified tail limit for A relative to target |
|---:|---:|---:|---:|
| 2 | 98.51% | 80.55% | 1909.49% |
| 8 | 43.41% | 4.888% | 7.459% |
| 16 | 14.31% | .416% | .467% |
| 32 | 3.871% | .0283% | .0292% |
| 64 | .988% | .00181% | .00183% |

For tabulated errors, values are rounded for display. The A bound column rounds upward. These are truncation tests with perfect inclusive widths and calibrated normalization, not finite-data inversions. [Detector costs](instruments.md) include counting error. A new pole with weight 16 at mass 17 leaves the entire gap-16 record unchanged while raising A(4,16) by 1.177%. It violates the original W limit and demonstrates why an independent tail restriction is essential. The [adversarial split](rival/README.md) respects W. Fixed W still permits inaccurate pole identification at finite precision.
