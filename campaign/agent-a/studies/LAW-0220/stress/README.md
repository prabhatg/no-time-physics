# Does the charged propagator determine vacuum stress?

[Forecast](plan.md) · [Lean](Trace.lean) · [Arb and Z3](check.py) · [Intervals](check.log) · [Replay](replay.sh)

**Conditional result.** A calibrated scalar replica model gives a positive magnetic stress trace difference. A rival preserves the full probed two-point kernel even in the applied field, the zero-field Maxwell normalization and the leading strong-field coefficient. It changes the weak-field stress coefficient by more than half. The missing input is the relative normalization of source overlap and the number of fields contributing to closed loops.

## What is varied

**A/P.** Work in flat (+−−−) with a prescribed static uniform magnetic field, b=|qB| and c=ℏ=1. Give independent complex scalar channels the same charge. Use the [91-group measure](../../LAW-0218/spectrum/README.md), squared mass t∈[0,1], Mⱼ=∫tʲ dμ, dν=t²dμ. This is a test of interpreting spectral weights as continuous replica counts. Such counts are formal determinant weights. They are not integer particle multiplicities. The original gravitating spectrum has no assumed universal magnetic charge.

The transverse covariant oscillator has levels (2n+1)b with degeneracy b/(2π) per area. In Landau gauge the momentum along the second transverse direction labels the first-coordinate oscillator center with slope 1/b. Periodic momentum spacing 2π/L gives that density in the area limit. Integration of the two remaining Euclidean Gaussian momenta gives 1/(4πs). The geometric sum over levels leaves H(bs)/(16π²s²), H(x)=x/sinh x, H(0)=1. A complex Gaussian gives one log determinant. Its integral representation follows from differentiating −∫ exp(−sλ)ds/s with respect to λ. Subtract the zero-field vacuum energy and the order b² contribution before integrating. The resulting energy density is

    E(b) = −∫ dν(t) ∫₀^∞ e^(−ts) [H(bs)−1+(bs)²/6] ds/(16π² s³).

Taylor expansion gives convergence at zero. At infinity ∫ e^(−ts)dν≤const·M₀/s² by maximizing t²e^(−ts). This also controls the first field derivative on compact positive field ranges. The static Hamiltonian at fixed magnetic flux gives p_parallel=−E and p_transverse=−E+bE′ by varying the corresponding box lengths. Here only the scalar-induced field difference is varied. The imposed source and its work do not disappear from a physical total stress. The induced trace is

    Θ(b) = 4E−2bE′ = ∫ dν(t) ∫₀^∞ e^(−ts) g(bs) ds/(8π²s³),
    g(x) = 2−2H(x)+xH′(x).

[Trace.traceTerm and quadratic](Trace.lean) verify the integrand algebra and cancellation of arbitrary c b². A cosmological constant contributes four times its energy to the unsubtracted trace and is unconstrained by this difference. Higher local field operators, interactions and additional charged species can change Θ. This vacuum calculation selects no thermodynamic arrow, temperature or observation lapse.

## Sign and limiting powers

**A/P.** Multiply g(x) by sinh²x. The result is cosh(2x)−1−x sinh x−x²cosh x, with coefficients (4ⁿ−4n²)/(2n)! at x^(2n), n≥1. The first two vanish. All later terms are positive. Comparing with x⁴sinh²x gives 0<g(x)≤7x⁴/180 at x>0, with the leading ratio reached as x→0. At n=3 the coefficient ratio is exactly 7/180. At n≥4 it is bounded by 32/[(2n)(2n−1)(2n−2)(2n−3)]. [Trace.excess and ratio](Trace.lean) verify the integer inequalities. Hence by domination against t²s e^(−ts) ds dμ,

    lim_{b→0} Θ/b⁴ = 7 M₀/(1440π²) ≈ .000492534.

There is no atom of μ at zero. No termwise expansion to all orders in b is justified for masses extending to zero.

Write h(x)=(1−H(x))/x². Then −h′(x)=g(x)/x³>0 by [Trace.density](Trace.lean), h(0)=1/6 and h(∞)=0. Rescaling x=bs gives

    Θ/b² = ∫ F(t/b) dν(t)/(8π²),
    F(y) = ∫₀^∞ e^(−yx) (−h′(x)) dx = 1/6−y I(y),
    I(y) = ∫₀^∞ e^(−yx) h(x) dx.

[Trace.part](Trace.lean) proves the finite-interval integration by parts. Taking limits gives the displayed formula, since h is bounded at zero and O(x⁻²) at infinity. Thus Θ/b² increases to M₂/(48π²)≈.000137304. Also I(0)=ln 2. Indeed h(x)=[f(x)−f(x/2)]/x with f(x)=coth x−1/x. The two integrals over [ε,R] cancel except for the top and bottom logarithmic half-intervals, where f tends to one and zero. Hence the first subleading large-b term in Θ is −b ln(2) M₃/(8π²).

## Rival and finite-field certificate

**A/P/C.** Put r=M₃/M₂, w(t)=1+t−r. Assign replica measure w dν and squared source coupling 1/w to each such field. [Trace.probe](Trace.lean) gives exact cancellation on the entire linear response to any fixed external connection. The common source is a prescribed superposition of equally charged scalar fields. The new amplitude is an extra mass-dependent parameter. The change preserves ∫w dν=M₂, hence also the coefficient of the ultraviolet quadratic electromagnetic logarithm. The same subtraction fixes the renormalized zero-field susceptibility. Other finite-momentum vacuum polarization data could break the degeneracy.

The new weak Θ/b⁴ is 7[(1−r)M₀+M₁]/(1440π²)≈.000220057. Its strong Θ/b² limit is unchanged. For finite b and y∈[0,1/b],

    D_b = ∫ x exp(−x/b)(−h′(x)) dx ≤ −F′(y) ≤ ln 2.

The upper endpoint follows by integration by parts at y=0. Subtract F(r/b) inside ∫(t−r)F(t/b)dν. [Trace.slope and tilt](Trace.lean) implement the slope comparison and centering under the integral. Consequently Θ_base−Θ_tilt lies between

    b (M₄−r M₃)/(8π²) times D_b and the same prefactor times ln 2.

[Arb](check.log) uses cells [a,c] of width 1/32 up to 16b. Each supplies at least a exp(−c/b)[h(a)−h(c)] to D_b and b h(c)[exp(−a/b)−exp(−c/b)] to I(1/b). Discarding each positive tail preserves the lower bounds. Use I(1/b)≤I(t/b)≤ln 2 for the individual Θ bounds. The input rows and moment recurrence are shared with the main study. [Z3](check.py) checks the compensation and counterterm identities and a slope implication.

| b | Base Θ | Tilted Θ | Paired difference Θ_base−Θ_tilt |
|---:|---:|---:|---:|
| 40 | [.20368,.20574] | [.20221,.20445] | [.001156,.001478] |
| 240 | [7.81272,7.81610] | [7.80386,7.80754] | [.008330,.008867] |

The separate boxes overlap at 40, so only the paired difference proves strict ordering there. At 240 the absolute boxes separate even with ±.002 independent systematic uncertainty in each reading. Both predictions require the stated field, stress reference and tower units. No experimental readings were used. A fundamental metric remains possible. The Euclidean time coordinate and spatial flux area are supplied background inputs.

Nine Lean theorems use Mathlib v4.19.0. The physical model, oscillator count, series reductions, convergence arguments, slope integral and endpoint limits are analytical outside Lean. The initial induction needed an explicit power base to target the intended rewrite. Run bash replay.sh with the parent environment.
