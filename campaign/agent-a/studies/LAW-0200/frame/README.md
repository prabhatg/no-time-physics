# Shared frame passes long-wave redshift and fails the gravitational sign test

**Certified for a nearest-neighbor Gaussian determinant.** At fixed pitch the weakly bound pole needs a much slower lapse variation than a single charge. All three clocks agree within 1% on the longest test. A thermal detector obeys the Tolman relation on a supported line. These successes survive alongside a decisive failure. The same determinant gives the **same sign** for two static gradients for which a single Einstein curvature term requires **opposite signs**. Removing a vacuum energy or an arbitrary potential for the frame cannot repair that discrepancy.

[Initial design](plan.md) · [Further tests](extra.md) · [Einstein test](curvature.md) · [Lean](Frame.lean) · [Z3](guards.py) · [Intervals](result.log) · [Decisions](decide.log) · [Thermal line](thermal.log)

## One finite-range action

Use the elementary stencil from the light calculation, without a fitted plaquette interaction. Add positive lapse N and diagonal scales bᵢ, with J=∏bᵢ. Use two flavors of complex triplet, each carrying unit electric charge. A nearest-neighbor link U is a compact U(1) phase times an SU(3) matrix. For Dᵢφ=(Uᵢφ₊−φ)/a use

    H = Σsites [(N/J)|π|² + NJ φ†(1+H_aux)φ + 3NJ g⁻¹ |h|²]
        + Σlinks average_endpoints(NJ/bᵢ²) |Dᵢφ|² .

Here H_aux has interflavor entries h,h*, with |h|≤.1. The color-singlet contact g⁻¹ is in site units per color. The temporal gauge potential couples to the on-site Gauss generator. The first-order matter Hamiltonian, field normalization, time coordinate, static external frame and arithmetic link average are supplied. There is no bare gauge or frame kinetic term. This is a strong-sector toy. Empty links have no independent electric dynamics in the microscopic Hamiltonian. The induced action is a saddle calculation, without a proof of full gauge integration, confinement or chiral matter.

For static sources write P=N/J, K the spatial quadratic form in φ and D=P¹ᐟ² K P¹ᐟ². Eliminating the canonical momenta and normalizing the Gaussian coordinates gives Tr log(−∂ₜ²+D) in Euclidean time, plus the local auxiliary cost. Its zero-temperature vacuum term is Tr √D. For time-dependent sources we use canonical matrix elements, retaining contact terms. At zero background each mode satisfies

    fᵢ = 4 sin²(apᵢ/2)/a²,    X²=1+Σ fᵢ,    vᵢ=sin(apᵢ)/(aX).

Brackets below denote the average over the entire periodic cube per complex component per site. Color trace multiplies the electric response by 3. A color generator diag(1,1,−2) multiplies it by 6, with mixed response zero since its trace vanishes. The same color speed follows for all generators by the trace inner product at quadratic order. This checks only the linear response around trivial links. For d=2 sin(ap₁)/a the soft squared gauge speed is 5⟨d²v₃²/X⁵⟩/⟨d²/X⁵⟩. The pair term with transverse vertex d at energy squared z and momentum transfer k along axis 3 is ⟨d²(X+Y)/(2XY[(X+Y)²−z])⟩ with Y=X(p+k). Subtract its static value from the uniform one, expanding the symmetrized difference as below. The uniform twist cost is a distinct finite-box reading.

## Gravity and vacuum

**Proved scalar algebra and certified coefficients under the canonical response reduction.** First consider constant lapse and isotropic bᵢ=exp σ. At the flat point the lapse derivative of the vacuum energy is ρ=⟨X⟩>0 and the σ derivative is −⟨Σ fᵢ/X⟩<0. A single volume term ΛNJ contributes Λ and 3Λ. No Λ makes both derivatives vanish. Prescribing only volume-preserving variations could discard a trace equation. It still leaves the shear obstruction.

For the traceless polarization b=(exp u,exp(−u),1) propagating along axis 3 the first and second vertices are V=2(f₂−f₁) and W=4(f₁+f₂). The Hessian is

    Γᵤᵤ(z,k) = C − ⟨V²(X+Y)/(2XY[(X+Y)²−z])⟩,   C=⟨W/(2X)⟩.
    Γᵤᵤ(0,0) = C−D₀,    D₀=⟨V²/(4X³)⟩ ≤ C/2.

This mode is massive or absent at low frequency, even for a volume-preserving source. At k=0 no zero exists for 0≤z<2 since the pair enhancement factor is at most 4/(4−z). Only for a diagnostic remove the homogeneous cost. Then Γᵤᵤ−Γᵤᵤ(0,0) has coefficients −T for z and A for k² with T=⟨V²/(16X⁵)⟩ and A=5⟨V²v₃²/(16X⁵)⟩. For the spatial derivative, pair each X with Y and use the identity

    (X⁻³+Y⁻³)/8 − 1/[2XY(X+Y)]
      = (X−Y)²[(X+Y)²+XY] / [8X³Y³(X+Y)].

The small-wave coefficients are quadratures of the expanded integrands. They do not resolve a physical zero below the first finite momentum.

| W | ρ per site | C−D₀ | Diagnostic √(A/T) | Electric and color speed | Mixed gradient / A |
|---|---:|---:|---:|---:|---:|
| 8 | 3.211 | 3.492 | .6500 | .7345 | +35.65 |
| 16 | 6.168 | 7.181 | .6921 | .8238 | +23.10 |
| 32 | 12.204 | 14.464 | .7092 | .8759 | +19.76 |
| 64 | 24.342 | 28.981 | .7155 | .9070 | +18.74 |

### Even after clearing all homogeneous costs

**Certified sign obstruction.** Restore σ as the isotropic scale and write N=1+n. Let Q=4 sin²(ak/2)/a². The spatial mass and gradient vertex for n is Z=(X²+Y²−Q)/2 from the endpoint average. With opposite signs of the creation terms of π†π and φ†φ, the pair vertices before normalization are

    Vₙ=Z−XY=[(X−Y)²−Q]/2,     Vσ=Z+2+3XY .

The mixed nσ contact has no k dependence since both variations act at the same endpoint. Its spatially varying part comes entirely from −⟨VₙVσ/[2XY(X+Y)]⟩. The Euclidean lengths of (1,(exp(iapᵢ)−1)/a) at p and p+k are X and Y. Their difference vector has norm √Q. A nonzero k makes the reverse triangle inequality strict because the first component is fixed. Thus Vₙ<0 and Z≥−XY by Cauchy, giving Vσ>0. The mixed coefficient B is positive, and the pure lapse response starts at fourth order,

    B = ⟨(1−v₃²)(4X²+2)/(8X³)⟩,    Γₙₙ = −k⁴ ⟨(1−v₃²)²/(16X³)⟩ + o(k⁴).

For a static metric, a single curvature action reduces up to a boundary to λ∫NJ R₃. The shear metric has R₃=−2(u′)². The conformal metric gives J R₃=exp σ [−4σ″−2(σ′)²]. Integrating by parts, the mixed term is 4λ n′σ′. The two Hessian coefficients must therefore be A=−4λ and B=4λ. Both computed coefficients are positive. This rules out a single induced Einstein coefficient for the chosen frame coupling even with arbitrary derivative-free subtractions. Added curvature couplings, altered link averaging and other regulating fields can change the test. Field redefinitions that change the operational lapse or the proper scales require retesting matter. The fixed-frame lapse Hessian alone does not solve the coupled gravitational constraints.

## Charged and bound clocks in a varying lapse

**Certified linear response.** At W=16, set P=2π/(La) along axis 3. Apply N=1+ε cos(2Pz₃) and measure the splitting of equal-energy ±P standing waves in a fixed transverse sector. Define R by δω/ω=±εR/2. The common reference is the uniform fractional redshift 1. This is a form factor measured by a static grating. It does not measure an acceleration trajectory. For a single charge, varying D gives R=1−Q/(4X(P)²) with Q evaluated at 2P. These charged energies are matter propagator poles at trivial links, without dressing by dynamical gauge fluctuations.

For neutral clocks write r=X(p), x=X(p−P), y=X(p+P) and

    b(x,r,z) = (x+r)/[2xr((x+r)²−z)],
    g⁻¹=⟨b(r,r,E₀²)⟩,    ⟨b(x,r,z)⟩=g⁻¹,    z=ω² .

These two time orders result from integrating two canonical Euclidean propagators with the external frequency continued below threshold. At J=1 the neutral insertion in D is N²h. The two vertices therefore contribute 4g⁻¹ to the bubble variation on shell. The explicit auxiliary contact contributes g⁻¹ to the inverse response. The variation of D on either internal line is M=x²+y²−Q/2. Applying the two-resolvent identity to that line gives the divided difference in the two squared energies. Reflection exchanges the internal lines. Thus

    δΓ = −3g⁻¹ − 2⟨ M [b(x,r,z)−b(y,r,z)]/(x²−y²) ⟩,
    R = δΓ / [2z ⟨∂zb(x,r,z)⟩].

The coincident quotient uses the derivative. A useful normalization check is uniform N. The propagator product scales as N⁻³ with z→z/N². The full inverse becomes N[g⁻¹−⟨b(x,r,z/N²)⟩], giving exactly R=1 on shell. The derivative denominator, the lapse in the contact and the lapse at both vertices matter.

| L | 2P | Charge | E₀=1.50 | E₀=1.99 | All within 1% and pairwise |
|---|---:|---:|---:|---:|---|
| 64 | .5 | .94136 | .85995 | .67690 | Fail |
| 128 | .25 | .98463 | .96355 | .87355 | Fail |
| 256 | .125 | .99611 | .99079 | .96236 | Fail |
| 512 | .0625 | .99902 | .99769 | .99017 | Pass |

The two shorter boxes also fail the shallow κLa>10 gate with κ=√(1−E₀²/4). The last two pass this gate. Both volume and wavelength change, with fixed rest energies and recalibrated contacts per box. This tests existence of a common long-wavelength response on the grid. The rows do not separate those two limits or explain the neutral binding strength.

## Thermal record

**Certified support with analytic equilibrium detailed balance.** On the same four grids set N=1+cos(4πj/L)/8 and use coordinate inverse temperature 2 for the canonical Gibbs state at fixed links and h=0. A local neutral density |φ|² connects the vacuum to two lowest-mode quanta, at coordinate frequency Ω=2√λ. For any transition at that frequency the upward detector to downward detector weight ratio is exp(−2Ω) by interchanging the initial and final thermal states. Summing all matching transitions preserves the ratio. A two-level detector with proper gap Ω/N receives this ratio and infers T=1/(2N). For N=9/8 and 7/8 the temperatures are 4/9 and 4/7. A fixed coordinate clock instead reports 1/2 at both sites. The assumed coupling of proper detector time to N is essential.

[Line check](thermal.py) reduces D to the longitudinal chain. The lowest positive eigenvector is constant transversely, even about both extrema and periodic after L/2. With Jᵢ the mean endpoint lapse divided by a², the tridiagonal entries are Nᵢ(Nᵢ+Jᵢ₋₁+Jᵢ) and −√(NᵢNᵢ₊₁)Jᵢ. Shooting from the crest to the trough gives positive vectors with residual supported only at the trough. Opposite residual signs bound λ by taking the inner product with the strictly positive lowest vector. Positivity follows by minimizing on absolute values and using the connected chain equation. Refine by 180 bisections. Both detector sites therefore see the line. Its two-ground-mode weight at crest relative to trough is (N₀/Nₘ)²(v₀/vₘ)⁴ for m=L/4. At L=512 this is below 10⁻³⁵. Equilibrium does not guarantee a usable thermometer. An identical fixed proper gap has no guarantee of support at both sites in these finite boxes. No thermalization from a nonequilibrium state has been shown.

## Audit and replay

Run `bash replay.sh`. The independent physical analysis shares the parent [interval arithmetic primitives](interval.hpp) and pitch convention. [Arb](mesh.py) bounds the grid. NumPy only proposes roots. [C++](solve.cpp) verifies sign changes within ±5×10⁻⁸ in squared energy, monotonicity by positive denominators and response intervals. [Second evaluation](independent.py) uses direct divided differences at W=16,L=64 and the bracket centers. [Arb cubic sums](curvature.py) recover the spatial shear coefficient independently. The first independent check failed on interval exponentiation through zero and now multiplies the two factors directly. The initial thermal root interval was too wide for the log intensity and was refined without changing the gates. Lean and Z3 check scalar algebra. The passage from canonical sources to the spectral and thermal expressions is given analytically here.

[Result](result.log) lists W,L then lower and upper integer endpoints scaled by 10⁹. Shear columns give ρ,C,D₀,T,A, the two analogous photon coefficients, then the two speeds. Lapse columns give the charged R and then z,R,g⁻¹ for each contact. [Curvature](curvature.log) gives W and lower ticks of B,A,the positive magnitude of the quartic lapse coefficient,B/A. [Thermal](thermal.log) gives L, a λ proposal in 10⁻¹² units verified within one tick, then lower 10⁻⁹ ticks of the ratio, two proper gaps and log₁₀ intensity ratio.

The common lapse and frame remain inputs. Frequencies and thermal transitions are records of the Hamiltonian. Lengths depend on a and bᵢ. A fundamental metric yielding the same record statistics remains possible.

### Robustness to moving the two sources across a link

[Adversarial extension](average.md) after the sign test, [certified by intervals](average.py). For S=J/bᵢ² replace the original link coefficient by a convex mixture with fraction α of (N₁S₂+N₂S₁)/2. Either source alone leaves every prior reading unchanged. Only the mixed contact changes at quadratic order, from the extra −α ΔN ΔS/2. Its spatial gradient shifts B by −α a²⟨f₃/(4X)⟩=−α a²C/16. All four rows retain B>0 even at α=1. [Ticks](average.log) of .001 give the required α for the Einstein relation and for zero mixed response. Even the smallest required α exceeds 1.055. Beyond bilinear link placements, multiplying the original positive coefficient by exp[−γ Δlog N Δlog S/2] reproduces arbitrary α=γ at this order and still preserves all separate-source readings. Fitting this extra derivative coefficient could repair this one identity at a selected pitch. The other gravitational failures would remain.
