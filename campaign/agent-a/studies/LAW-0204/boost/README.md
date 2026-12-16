# Can any nonlocal length repair the boost trace?

**Certified signs with an analytical reduction.** No length repairs this strip. At either spacing and each tested momentum, the fourth-order trace defect remains strictly negative for *every* normalized increasing concave spacelike inverse propagator in the matching class below. The Benincasa–Dowker (BD) spacetime average belongs to this class. The all-length argument was developed after the primary scores. It does not exclude additional two-photon vertices, different time orderings, matter dressing or changes of Hilbert space.

[Forecast](plan.md) · [Symbol](wave.py) · [Trace](strip.log) · [Rotation](front.log) · [First extension](extension.md) · [Second extension](extension2.md) · [Bounds](broad.log) · [Lean](Spectral.lean) · [Z3 and exact moments](algebra.py)

## A positive representation of the averaged inverse

**Analytical, with certified polynomial identities.** Start with the infinite flat four-dimensional retarded scalar symbol of [Aslanbeigi, Saravani and Sorkin, Eqs. 2.12–17](https://arxiv.org/pdf/1403.1622). Use only the spacelike side. Write Q for positive squared momentum, ℓ=ρ^(-1/4), Z=ℓ²Q, C=π/24 and D(Z)=−ℓ²g(Q). With p(u)=1−9u+8u²−4u³/3,

    D = (4/√6)(1−I)
    I = (4π/√Z) ∫₀^∞ ds s² exp(−Cs⁴) p(Cs⁴) K₁(√Z s).

Insert K₁(x)=x⁻¹∫₀^∞ dt exp(−t−x²/(4t)), put w=√C s² and a=Z/(4√C t). Then

    I = 2π/(Z√C) ∫ dt exp(−t) ∫ dw exp(−w²) p(w²) exp(−aw).
    exp(−w²) p(w²) = (d/dw)³ [w³ exp(−w²)] / 6.

All boundary terms vanish through two derivatives. Integrating by parts three times replaces the polynomial weight by a³w³ exp(−w²)/6. Set y=aw in the t integral. The result is

    I = E exp[−Z W/(4√C Y)]
    W and Y independent with densities 2w exp(−w²), y exp(−y) on (0,∞).

Thus D is strictly increasing and concave, D(0)=0 and D′(0)=1 by E W=√π/2, E(1/Y)=1. In particular F(Q)=Z/D(Z) obeys 1≤F(u)≤F(v)≤(v/u)F(u) for 0<u≤v. Define F=1 in the local limit. All subsequent trace bounds need only these inequalities. This is an infinite-volume mean operator, not the inverse averaged over finite realizations.

**Spectral obstruction, conditional.** Bounding exp(−w²) by one in the final integral gives I≤32 C E[Y²]/Z²=8π/Z². Hence 1/D=√6/4+O(Z⁻²) at large Z. Suppose 1/D admits a constant plus a positive Källén–Lehmann integral, finite for Z>0, with the required unit massless pole. Dominated convergence fixes that constant at √6/4. Then Z(1/D−√6/4)≥1 for every Z>0, contradicting its limit zero. This is a statement about a positive physical transverse propagator with those assumptions. It does not demand positivity of a gauge-fixed unphysical mode. It does obstruct interpreting the full averaged scalar inverse as an ordinary positive transverse photon without further changes. [Lean](lean.log) proves the finite common-denominator pole bound and two-cost implication. [Z3](algebra.log) checks real sign and convexity steps. The spectral assumption, integrals and continuum limit are not Lean theorems.

## Matched exchange and the primary tests

**Assumptions.** Retain the [LAW-0203 strip and light-front actions](../../LAW-0203/crossed/README.md) with the same notation, rematched isolated one-body energies, unit matter mass, charges ±√(1/8) times λ, single transverse polarization, spacing h∈{1,1/2}, and imposed Hamiltonian time and spatial momentum scale. We adapted both previous evaluators here. Their graph and contour calculations are separate checks sharing the vertices. The present reviewer independently derived the symbol reduction and constraint on the trace. There is no inference of a unique gauged nonlocal action from a retarded scalar wave.

Keep the unit massless transverse pole. At order λ² add an instantaneous residual in *every* photon sector, leaving spectator occupations unchanged. For spatial exchange k and the two free charge energy differences Δ₁,Δ₂ set v=k²−Δ₁² and w=k²−Δ₂². Multiply

    Q₁Q₂ [J₁⁰ J₂⁰/k² − J₁ᵀ J₂ᵀ (1/v+1/w)/2]

by F((v+w)/2)−1 and add it to the Hamiltonian. Here Q₁,Q₂ are the charges per λ. On the common external shell this matches an entire exchange with BD inverse, Gauss included. The static control substitutes F(k²). Neither prescription propagates the full nonlocal off-shell continuum in time. The control generally differs even on an energy-conserving shell if individual energies change. No new independent λ⁴ vertex is supplied. The spin, sea and angular restrictions of the old strip remain.

**Certified.** With a continuous external P the connection in K=iH∂P+iH′/2+A cannot affect the trace of [K,H]−iP, equal to i tr(H²−P²)′/2. The moving-minus-rest λ⁴ coefficient of tr H² must vanish in a closed band. At h=1 and P=2 the [graph and residue computations](strip.py) give the following. Required is minus the shift of the canonical Born square. Supplied includes both crossed and ladder photons, one-body matching, instantaneous insertions and normalization.

| ℓ | Required | Supplied | Residual | Static residual |
|---|---:|---:|---:|---:|
| 0 | .015209 | −.107984 | −.123193 | −.123193 |
| .5 | .022411 | −.125960 | −.148370 | −.151279 |
| 1 | .040457 | −.161319 | −.201776 | −.212884 |
| 2 | .136092 | −.279478 | −.415570 | −.480909 |
| 4 | 1.028908 | −.744399 | −1.773307 | −2.458181 |

All 48 nonzero-length settings miss both exact and 1% gates. The six local controls still fail. The equal-radius Born element stays P independent. Dropping the crossed paths still leaves negative trace shifts. The log uses lower 10⁻¹² ticks, with zero checked within 10⁻⁴⁰. Perturbative coefficients do not bound the full answer at λ=1.

**Certified separate rotation test.** In [the light-front calculation](front.py) multiply the full exchange, including the instantaneous cancellation, by F of the mean positive spacelike virtuality. Retain each of the two previous denominator rules. Kinematic longitudinal boosts P⁺=1,2,4 agree within the enclosures. Yet the shallow mass target 1.99 at unit spacing and weight, ℓ=1, gives longitudinal/transverse binding 5.696073 using the mean propagator and .983540 using the propagator at mean virtuality. Both fail 1%. At ℓ=4 the same comparison has a negative eigenvalue of squared mass in at least one orientation for each rule. With weight .01 the mean propagator gives 1.067333 at that length. Every length has a stable failure. All instabilities and weaker passes are in the log, lower 10⁻¹⁰ ticks. The contact calibrates only zero-charge rest masses.

## Why varying the length cannot restore the trace

**Exploratory, analytical with interval-certified signs.** In the three-node strip each h transfer joins a center and an endpoint on both lines, so v=w even with a spectator. Each 2h transfer swaps endpoints. Put

    u(P)=h²−[√(1+h²+P²/4)−√(1+P²/4)]²
    x_P=F(u(P))−1,   y=F(4h²)−1.

For static matching use u=h². With graph energy D₀+λ²V+λ⁴W, the coefficient of interest T(P)=tr(V²+2D₀W) has the form

    T(P)=c+d x_P+e y+a x_P²+b y².

Indeed V is affine, W is affine because two simultaneous emissions, the one instantaneous insertion and the fold use at most one residual. The quadratic cross term in tr(V²) vanishes by disjoint matrix support. A 2h transfer requires opposite endpoints with zero net pair momentum, impossible with one nonzero spectator. Its only Born entry is proportional to 1−h², so for h=1 both y terms vanish identically. For h=1/2 both e(P)−e(0) and b(P)−b(0) are strictly negative at P=1,2,3.

[Interval interpolation](broad.py) calculates the coefficients from six values and checks a seventh. It certifies a(P)>0. Let x=x₀≥0, R=u(P)/u(0). Then x≤x_P≤R(x+1)−1. Convexity puts the maximum at an endpoint. At **both** endpoints the coefficients of 1,x,x² in T(P)−T(0), after separating the nonpositive y terms, are strictly negative in all six tests. The static case uses the lower endpoint. For h=1,P=2 the lower triple is approximately (−.123193,−.102858,−.015209) and the upper (−.129527,−.106809,−.012826). The [bounds](broad.log) use absolute errors below one 10⁻⁸ tick. Strict signs use the full balls. This covers all lengths, independently of the five sample points. A new fourth-order interaction or additional states could invalidate the polynomial premise.

## Validation and limits

[Wave series](wave.py) uses 320-bit Arb. In the K₁ expansion the 1/x term integrates to zero. For j≥0 set a=(j+2)/2 and p₀(a)=−(a−1)(2a−3)(2a−1)/3. Integrating each logarithmic term against the quartic exponential gives a contribution to −D of

    (4/√6)(π/2)(Z/4)^j Γ(a)/(C^a j!(j+1)!)
    × {p₀′/4 + p₀ [log(Z/4)/2 + (ψ(a)−log C)/4 − (ψ(j+1)+ψ(j+2))/2]}.

Absolute interchange follows from quartic damping against the absolute Bessel series with at most exponential growth and integrable logarithms at zero. The j=0 term cancels the local piece and j=1 gives −Z. For 1/256<Z<65 and j≥160 the braces have magnitude below 100a⁴, using |p₀|≤4a³, |p₀′|≤8a², |ψ(t)|≤t for t≥1 and the endpoint logs. With Z replaced by 65 the resulting majorant ratio two indices apart is below 2500/(j+1)³<1/2 by the gamma recurrence. Twice the first two omitted bounds suffices. [Independent numerical quadrature](wave.log) agrees at five points within 2×10⁻¹⁰. A shorter series failed the conservative tail budget and an unnecessarily tight quadrature tolerance triggered roundoff warnings. The final check uses 160 terms and 2×10⁻¹³ quadrature tolerance. Initial exact checks used the wrong constant normalization before local cancellation and a shadowed symbol in a Z3 query. Both were fixed before the corresponding scores. A near-integer display floor in the extension was replaced by verified absolute display errors.

Run `bash replay.sh` here using the parent environment. The prior derivation link is for context only. All executable dependencies beyond the stated packages are included. No laboratory data, independently measured length, interacting positive photon completion, or proof of a microscopic boost symmetry is supplied.
