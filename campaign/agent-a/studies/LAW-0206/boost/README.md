# An invariant mass completion and a check it fails

**Certified on the finite projection.** In the two-vector model the directly eliminated interaction fails the fourth-order trace in all 24 comparisons. An invariant mass construction matches the calculated second-order Hamiltonian, determines a fourth-order correction and closes the external spin-zero algebra. Its source also has to move. At full coupling the rest truncation is already too attractive for the shallow calibration at unit spacing, and unstable at half spacing. **A separate internal rotation test still fails.** Kinematic closure supplies no microscopic mechanism selecting this completion.

[Forecast](plan.md) · [Strip](band.py) · [Transport](embed.py) · [Scores](embed.log) · [Formal algebra](algebra.py) · [Lean](Mass.lean) · [External commutators](commutators.py) · [Internal rotations](rotation.log)

## One projected two-vector action

**Analytical inputs.** Keep the [LAW-0205 strip](../../LAW-0205/boost/README.md), its charge-even projector, negative-band two-vector vertex, photon occupation factors, single-line pole subtractions, both emission orders, folded and simultaneous intermediate states including crossed contractions. The odd contact strength is zero. Use ℏ=c=1, opposite charges ±λe, unit matter mass, relative x momenta −h,0,h, each charge carrying z momentum P/2. External momenta and time are imposed. Resolution here changes the spacing and support together and does not establish convergence.

Use the previous soft coefficient z₀=Σ(S+4D)E₁(a/64)/3=316.018149876…, with E₁ the exponential integral and tower thresholds a=2,4,8,16,32. Thus e²=16π²/z₀=.499698104…. Couple the same current to vector masses μ and 1 with amplitudes 1 and 1/4. At spatial transfer k≠0 each mode of mass m has energy ω=√(k²+m²), one planar transverse component J_z and longitudinal coupling mρ/|k|. Multiply each linear vertex by the mode amplitude and −λQ/√(2ω), Q=±e. Use an instantaneous ρρ/k² term per squared amplitude. This is a reduced Coulomb-gauge prescription for the massive constraint. At common conserved transfer with energy difference δ,

    1/k² − (m²/k²)/(k²+m²−δ²) = (1−δ²/k²)/(k²+m²−δ²).

Together with the transverse exchange this gives the planar conserved-current contraction with propagator 1/(Q²+μ²)+(1/16)/(Q²+1) at Q²=k²−δ². We check signed-band free current conservation and the equal-radius matrix element independently. Keep the earlier γ weights at each vertex. In the two-vector contact, use all ordered pairs of the four mode types. For line momenta i→j→t with the middle Dirac band negative, multiply the two linear vertices by

    [1/(E_i+E_j−aω₁)+1/(E_t+E_j+bω₂)]/2,

where a,b=+1 for creation and −1 for annihilation. Normal order and include the scattering and pair creation blocks. This is a negative-frequency matching prescription. It omits independent sea loops, higher induced vertices, physical decay channels and the second transverse direction of a three-dimensional momentum space. Free Ward tests do not prove nonlinear gauge invariance in this projection.

## Deriving the correction

**Certified matrix steps under this projection.** The zero-, one- and two-vector blocks have sizes 3,24,180 before charge projection. Use the [previous invariant graph](../../LAW-0205/boost/README.md) over the low states. Its photon components through third order are λL+λ³L₃ and λ²M. If the graph Hamiltonian is D+sV+s²W with s=λ², orthonormalization by the positive square root of the graph Gramian gives

    A₂=L†L/2,    A₄=(L†L₃+L₃†L+M†M−A₂²)/2,
    U=V+[A₂,D],    V₄=W+A₂V−UA₂+[A₄,D].

These Hermitian lab coefficients include the normalization, recoil, two-vector states and virtual negative-frequency contributions. An independent determinant expansion sharing the vertices checks the fourth-order trace. The one-body moving poles are calibrated, with no new two-body fit.

Use d,u,v for D,U,V₄ at rest. In the charge-even pair basis (symmetric endpoints, center), the free energies are distinct. Adopt the invariant mass-squared operator through s²

    C=d²+sJ+s²L₄,    J={d,u},    L₄={d,v}+u².

Taking √(P²+C)=D+sA+s²B+… fixes {D,A}=J and {D,B}=L₄−A² by division entrywise by D_i+D_j. The diagonal of A must agree with U. Here the zero radius has no exchange diagonal after one-body matching. The endpoint exchange is on shell and its energy times the γ-normalized interaction is independent of P. The interval test checks this at every sample. Take the anti-Hermitian X with zero diagonal and

    X_ij=(U−A)_ij/(D_j−D_i),    R=exp(sX).

Then R√(P²+C)R† has the desired coefficient U and predicts the fourth-order coefficient

    T=B+[X,A]+[X,[X,D]]/2.

The required change is T−V₄. This rule sets the extra order-s² rotation to zero. A generator at that order could still change its off-diagonal elements by a commutator. **The diagonal cannot be changed by such a rotation.** All entries of H²−P² through s² are checked against RCR†, which is stronger than checking the trace. The completion introduces a dynamical assumption relating the rest representation to the lab and a new effective interaction. It is not a pure basis change of the failed lab spectrum.

| h | μ | P | Raw fourth-order trace shift | Correction 00 | Correction 01 | Correction 11 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | .5 | 2 | .309532 | .000551 | .151282 | −.055393 |
| 1 | .5 | 5 | −2.994335 | .303518 | .157507 | −.045758 |
| 1 | .5 | 6 | −5.400842 | .443078 | .163300 | −.037730 |
| .5 | .5 | 5 | −105.710651 | 10.017887 | 2.523158 | −.374158 |
| 1 | .25 | 5 | −3.172805 | .319384 | .186518 | −.046111 |
| 1 | 0 | 5 | −3.219391 | .323452 | .199535 | −.046126 |

All raw changes fail both exact zero and 1% of the corresponding Born-square trace change. Decreasing μ at fixed h excludes zero spatial transfer throughout. The massless control leaves the second mode intact. No infrared extrapolation or large-coupling remainder bound follows.

## External algebra and a separate rotation challenge

**Certified algebra, conditional on a positive C and spin-zero internal channels.** In a mass eigenchannel write E=√(p²+m²), K_i=i(E∂ᵢ+pᵢ/(2E)), J=−i p×∂ on smooth packets. [SymPy](commutators.log) checks 51 differential-operator identities including multiplication terms for [K,H]=iP, [K_i,P_j]=iδᵢⱼH, [K_i,K_j]=−iεᵢⱼₖJ_k, ordinary rotations and [J,H]=0. The momenta and Hamiltonian mutually commute. Conjugate all operators by R(|p|), treating the strip label as an internal scalar. Unitary conjugation preserves these commutators and includes the derivative of R in the boost. This argument uses a smooth radial extension in the external momentum variable and does not realize rotations of physical internal momenta. An initial symbolic sign error from stripping the factors of i in the boost bracket was corrected. [Lean](lean.log) proves cleared integer uniqueness and shell implications. [Z3](algebra.log) checks real constraints. The functional calculus and the representation assumption are analytical.

**Exploratory, certified.** [Separate plan](extension.md) · [Light front](rotation.py). In the earlier light-front projection, let v,w be the two negative invariant transfers. For each vector replace the denominators by v−m²,w−m², adding the longitudinal product m²j⁺l⁺/(q⁺)² in the propagating numerator before combining it with the instantaneous piece. Check the conserved-current simplification directly for nonzero q⁺ and use its continuous extension at zero. Sum with the same amplitudes squared. As in the prior control use both the mean propagator and the propagator at mean virtuality. At h=1 and target 1.99 the corresponding slopes of the longitudinal/transverse gap ratio are +.869607 and −.020714. The finite ratios are 3.471610 and .983120. All eight derivatives are nonzero despite agreement at P⁺=1,2,4,5,6. Five finite cases are unstable. This independent reduction challenges a physical interpretation of the external rotation assumption. It is not a fourth-order light-front calculation.

## Testing the source and the price of the construction

**Certified conditional tests.** Add a rank-one interaction −ff†/c to C with f=(√2,1), choosing c=f†(C−m²)⁻¹f only if m² is below its lowest eigenvalue. The recorded residue is the inverse derivative of f†(C−σ)⁻¹f at the pole in invariant σ. The moving source Rf preserves both gap and residue exactly by construction. The same unrotated f in RCR† gives an adversarial comparison with exactly the same rest inputs.

At h=1, μ=.5, s=1 the lowest rest eigenvalue 3.071677 permits m=1.50. The unrotated source at P=5 gives gap and residue ratios .958195 and .924039. At P=6 they are .956206 and .920038. The shallow calibration 1.99² is above the lowest eigenvalue and cannot be the ground pole of this attractive contact. At h=.5 the rest eigenvalue is −2.129706 and the truncation is unstable. At s=.01 both calibrations work and the unrotated comparator is within 1% in all tests. These finite evaluations treat the polynomial C as a candidate operator, not a controlled expansion at s=1.

Run `bash replay.sh` here. [Trace and pole log](embed.log) uses 240-bit Arb/Acb and absolute display errors of at most one 10⁻¹⁰ tick. Matrix identities are checked for consistency within 10⁻⁵⁰. [Rotation log](rotation.log) uses lower 10⁻¹⁰ ticks. The supplied metric, charge normalization, spectral line and apparatus remain inputs. No local stress tensor, angular completion, physical bound-state decay width or microscopic derivation of the required fourth-order interaction is established.
