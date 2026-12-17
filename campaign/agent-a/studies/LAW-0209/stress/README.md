# Which stress is fixed by a matched Coulomb core?

**Certified under two explicit spatial couplings.** Two local radial Hamiltonians can have the same lowest energy, Coulomb exterior, boundary logarithmic derivative and derivative with respect to energy, yet different spatial stress. The first transverse difference is quartic in wave number. At κR=1/8 and qR=4 the difference changes from −.4483% to −2.1489% of binding when the relative-coordinate volume prescription is replaced by the two-particle volume in Breit kinematics. Both conserve total momentum.

[Forecast](plan.md) · [Exact radial calculation](core.py) · [Results](core.log) · [Volume challenge](extension.md) · [Breit comparison](breit.log) · [Lean](Core.lean) · [Formal identities](algebra.py)

## Matched interactions with a common exterior

Set ℏ=c=m=1, α=1/137.036, κ=α/2, B=κ², x=r/R, a=κR. Supply the relative Hamiltonian −∆+V and the same Coulomb potential −α/r outside R. Let the reduced ground wave be U=x exp[−a(x−1)] outside. Inside choose

    f=1+a(1−x²)/2,    g=(1−x²)²(x²−c),
    U±=x(f±g),        R²V±=U±″/U±−a².

Choose c as the mean of x² with weight x² f(1−x²)² on [0,1]. It is strictly between zero and one. The potentials are fixed real functions once constructed. Both waves are regular at zero and strictly positive inside, by [Z3](algebra.log). At x=1 both have U=1 and U′=1−a, hence there is no delta potential. Nodelessness gives the ground state, also by the nonnegative ground-state transform of H+B into the quadratic form ∫ψ²|∇(φ/ψ)|². This is a finite-R lower bound for these deliberately constructed cores.

Write I=∫₀^∞U²dx. The normalized wave is ψ=U/(x√(4πR³I)). Orthogonality ∫x²fg dx=0 makes I equal. Thus the bound energy −B and exterior normalization agree. For the regular interior solution define L(E)=u′(R)/u(R) with physical radial derivative. Differentiating the equation in E and integrating the Wronskian from zero gives L′(−B)=−R∫₀¹U²dx. Hence the Robin data agree to first order **at the pole**. This supplies two confluent data. It does not show equality at two distinct positive scattering energies or equality of a point-source matrix element at zero separation.

## Energy, support and the Ward test

**Analytical reduction, certified finite integrals.** A uniform lapse multiplies all energy terms including both rest masses. The total is 2+T+V_in+V_out=2−B. [The radial log](core.log) records each contribution in units of B. For the spatial trace, the scale derivative of the energy gives

    2T − ⟨r V′_smooth⟩ − [V_out(R)−V_in(R)]/I = 0.

Here smooth means separately on both open regions. The last term is compulsory because the jump is at fixed proper R. In units of B the outer force term equals V_out/B. At a=1/512 the jump contributions are +.0414914 and −.0415219. Leaving out the jump gives the opposite trace defects, both larger than 1% of binding. With an unmodified Coulomb core the potential is continuous and 2T+V=0. The different finite radii are separate model settings, with no assertion of a universal zero-range limit.

The primary relative-coordinate action has kinetic energy from the spatial Laplacian, invariant volume in relative space, and V of the proper distance. Pull a small spatial metric perturbation back from the two half-separation endpoints via their average at ±r/2. The variation of the geodesic length between them integrates the perturbation on the straight segment. For real ψ and k=q/2 this gives the spatial matrix element

    ∫d³r { [2∂ᵢψ ∂ⱼψ − δᵢⱼ ∆ψ²/2] cos(k·r)
             − ψ² rᵢ ∂ⱼV sinc(k·r) }.

The isotropic term follows by varying the volume in the stationary action, using ∆ψ=(V−E)ψ. The divergence of the kinetic bracket is −ψ²∂ⱼV, including the distributional jump. Contracting the Fourier expression with kᵢ cancels by integration by parts. Both the supplied spatial metric and Hamiltonian time are background inputs. This is a nonrelativistic instantaneous interaction and cannot substitute for the metric variation of the full quantized electromagnetic field.

## Why the leading difference is fourth order

Subtract the two insertions. Only the core and jump differ. Choose q along z and write z₀=|q|R/2. In each Taylor order j put d=2j+1. Let A,C,F be differences of the x^(2j) moments on [0,1] of

    (U′−U/x)²,    UU″,    x(UU‴−U′U″),

respectively, with the jump a²−2a−U″(1) added to the last moment before subtraction. Divide by a²I and multiply by (−1)^j z₀^(2j)/(2j)! after angular averaging. The longitudinal coefficient is 2A/(d+2)−(A+C)/d−F/[d(d+2)]=0. Half the trace, hence one transverse component, is

    −(A+3C)/(2d)−F/(2d²) = −2 j² Δ∫₀¹ x^(2j−2) U²dx /d     (j≥1).

The second equality follows by using the longitudinal equation and integrating A+C by parts with the matched boundary data. At j=0 the virial identity cancels the trace. At j=1 the norms coincide. The first remaining term is −z₀⁴ Δ∫x²U²dx/(15a²I), strictly negative since the weighted variance of x² is positive. All 15 nonzero-wave differences are nonzero but below .01B in the primary calculation.

## Independent volume challenge

**Exploratory, certified coefficients.** Couple the ordinary two-body Schrödinger action to the product of the two invariant spatial volumes and use a kinetic term −∆ᵢ/2 at each endpoint. Keep the proper separation law. Initial and final center momenta are ∓q/2. Stripping the common phase, each differentiated leg at endpoint 1 contributes ∂ψ−iqψ/4, and endpoint 2 has the opposite relative derivative. The plane-wave probe adds exp(±ik·r). The sum of the derivative products acquires −3qᵢqⱼρ(k)/8 after integrating the cross terms by parts, where ρ=∫ψ² cos(k·r). Each volume variation supplies −∆ψ²/2+q²ψ²/8 because the center kinetic energy is q²/16. Subtracting the single relative-volume term gives the net improvement

    3(q²δᵢⱼ−qᵢqⱼ)ρ(k)/8.

It is conserved and leaves the integrated stress unchanged. The order-z₀⁴ coefficient in the difference now has factor −19/60 instead of −1/15. At z₀=2 the a=1/2 and 1/8 cases breach .01B. The other 13 do not. At a=1/512 this probe would require q≈7.47 in constituent mass units, well outside a controlled nonrelativistic application. At a=1/8 it requires q≈.117. These tests constrain spatial couplings of mathematical models. The choice between physical stress prescriptions requires matching to a microscopic action.

**Verification.** [Lean](lean.log) checks integer cancellation implications. Z3 and SymPy check positivity and local radial identities. [Two moment evaluators](breit.py) agree for j=1,…,19 using exact rational arithmetic. Cosine and sinc remainders are bounded by the first omitted Taylor monomial integrated against absolute polynomial coefficient sums including the surface term. The primary bound is below 10⁻²⁰ in binding units. [Breit log](breit.log) lists propagated truncation errors before rounding the nine-digit display. Formal verification does not cover the continuum field variation. Run `bash replay.sh` here.
