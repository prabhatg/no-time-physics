# Can the surviving volume field explain the deuteron?

[Plan](plan.md) · [Threshold extension](tail.md) · [Contact extension](contact.md) · [Lean](Pair.lean) · [Exact checks](pair.py) · [Log](pair.log) · [Tail analysis](tail-analysis.md)

**No, if only the gravity poles supply the attraction.** Even with both nucleon masses supplied, the most optimistic binding in a nonrelativistic point-pair extrapolation of the [LAW-0239 repair](../../LAW-0239/action.md) is 1.47×10⁻⁷⁴ MeV or less. This leaves the physical answer to the matter action. Its strong kernel has not been determined.

A sharp contact model with imported neutron–proton scattering length and 140 MeV cutoff gives **2.22314 MeV**, within the illustrative 1% target of 2.224575 MeV. Two other shapes with the same integrated cutoff strength, contact coefficient and threshold amplitude give **2.73493 and 3.07680 MeV**. One lucky choice cannot select the strong dynamics. The [threshold test](tail-analysis.md) shows why extrapolating a fitted effective range to a pole can also fail in the presence of a very light mediator.

## Gravity bound

Use ℏ=c=1 and M=2.435×10²¹ MeV. In the Newtonian point-pair limit the proposed binding potential is

    V(r)=−α[1+exp(−mr)/3]/r,   α=m_n m_p/(8πM²),   μ=m_n m_p/(m_n+m_p).

This is the most direct test of attributing the entire attraction to the extra field and massless gravity. The vacuum expression is extended to all separations to give it every chance. For any normalized smooth localized wave function set t=∥∇ψ∥², x=⟨1/r⟩. Integrating ∇·r̂=2/r by parts gives x=−Re∫ψ* r̂·∇ψ and therefore x²≤t. Extend by the energy norm. Since ⟨V⟩≥−4αx/3, completing the square gives

    E≥−μ(4α/3)²/2.

This bound is independent of m≥0, applies to all angular momenta, and is sharp for the comparison Coulomb potential. With [CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) masses rounded to 939.56542194 and 938.27208943 MeV and ℏc=197.32698046 MeV fm, the ceiling is 1.46044×10⁻⁷⁴ MeV, below 6.57×10⁻⁷⁵ of the target. The envelope coupling would need at least 1.23×10³⁷ times its present value. Unknown short-distance operators fall outside this bound.

The scalar **alone** admits no bound state at any benchmark. For a regular reduced radial wave u with u(0)=0, |u(r)|²≤r∫|u′|². The magnitude of the scalar attraction is bounded by (α/3m)∫|u′|². Relative to radial kinetic energy the ratio 2μα/(3m) is below 3×10⁻²⁸ even at 6.3 meV. Centrifugal energy is nonnegative. The massless tail escapes this particular argument, hence the separate Coulomb bound. Lean checks both algebraic implications and Arb checks the coefficients. The Hamiltonian, integration by parts and regularity are analytic inputs.

## What can be inferred without using the binding energy?

The empirical comparison is [Reinert, Krebs and Epelbaum, Table VII](https://arxiv.org/pdf/1711.08821#page=38), B=2.224575(9) MeV. Those authors use B itself as a fit constraint at high chiral orders. We use the empirical value as a retrospective check. It is absent from the following scattering calibration. We import the free-proton cross section σ and coherent length f in the convention of [Babenko and Petrov, Eqs. (2)–(3), (7)–(9), (23), Tables 1 and 2](https://arxiv.org/pdf/0704.1024). These are published experimental reductions. The controls do not include raw molecular, magnetic or covariance corrections.

| Calibration | σ, barn | f, fm | Positive a_t, fm | Zero-range B, MeV |
|---|---:|---:|---:|---:|
| [Houk](https://doi.org/10.1103/PhysRevC.3.1886) and [Houk–Wilson](https://doi.org/10.1103/RevModPhys.40.672) | 20.436(23) | −3.756(9) | 5.40434 | 1.41990 |
| [Dilg](https://doi.org/10.1103/PhysRevC.11.103) and interferometry per Eq. (9) above | 20.491(14) | −3.7384(20) | 5.42391 | 1.40968 |

In fm² use 100σ=π(3a_t²+a_s²), 2f=3a_t+a_s. Then a_t=f/2±√[(100σ/π−f²)/12]. The minus solutions near −9.16 fm are equally consistent with the two records. We select the known positive-triplet, negative-singlet branch as a further assignment. Ignoring tensor mixing and finite range, the pole condition for 1/(−1/a_t−ik) gives B=(ℏc)²/(2μa_t²). Arb propagates each pair of quoted error bars as an input rectangle, giving 1.4151–1.4247 and 1.4077–1.4116 MeV, respectively. These are sensitivity checks, not confidence intervals. Both fall far short. The energy target would imply effective ranges of 1.73635 or 1.76123 fm if all higher shape terms were set to zero. That step fits B. [Bethe's effective-range theory](https://doi.org/10.1103/PhysRev.76.38) motivates this comparison.

## Two local interactions

Use the first triplet value a. For spherical square wells with R=a/4 or a/2, set x=R√(2μV₀)/(ℏc). Matching the zero-energy radial solution gives a=R(1−tan x/x), x∈(π/2,π). The ground state satisfies y=x sin y, π/2<y<x, with binding B=(ℏc)²(x²−y²)/(2μR²). The bracketed functions have opposite signs at their endpoints and strictly positive derivatives. Arb bisection gives 1.8680068 and 2.6157938 MeV. Keep exactly the same singlet potential in both worlds. They share the two threshold records and every gravitational input in the zero-gravity nuclear reduction. Finite-energy phase shifts would distinguish them. These are illustrative potentials without tensor forces.

## Matched contacts after review #518

The [contact design](contact.md) fixes a cutoff scan before evaluation. Use a rank-one potential C₀F(p)F(p′), F(0)=1. Let L=∫₀^∞F(p)²dp in MeV. The free Green function in the Lippmann–Schwinger equation gives

    I(−B)=−μ/π² ∫₀^∞ p² F(p)²/(p²+γ²) dp,     γ=√(2μB),
    C₀⁻¹ = μℏc/(2πa)−μL/π²,      C₀⁻¹=I(−B) at a pole,
    ℏc/a=(2/π) ∫₀^∞ γ² F(p)²/(p²+γ²) dp.

The first condition fixes the threshold amplitude. The pole integral increases strictly with γ. For a sharp cutoff its right side is 2γ arctan(L/γ)/π. At L=100,120,140,500 MeV the energies are 2.9803, 2.4806, 2.2231, 1.5693 MeV. Fitting L to the target gives 139.8530 MeV. The last scan point probes regulator dependence beyond a low-energy pionless treatment.

After observing the near agreement at 140 MeV, keep C₀ and L fixed. For F=exp(−p²/(2s²)), choose s=2L/√π to obtain the pole function γ exp(γ²/s²) erfc(γ/s). For the [Yamaguchi form](https://doi.org/10.1103/PhysRev.95.1628), F=1/(1+p²/s²), choose s=4L/π to obtain (s/2)[1−(1+γ/s)⁻²]. These integrals follow by Gaussian integration and partial fractions. Arb evaluates both controls.

| L, MeV | Sharp B | Gaussian B | Yamaguchi B |
|---:|---:|---:|---:|
| 140 | 2.22314 | 2.73493 | 3.07680 |
| 139.57039 | 2.22735 | 2.74204 | 3.08625 |

The second row imports the [charged pion mass](https://pdg.lbl.gov/2025/download/db2024.pdf#page=30) as an exploratory reference. No equation here sets a cutoff equal to the pion mass. For Λ→∞ the zero-range result returns. In an effective theory higher operators absorb regulator dependence once matched. Therefore the single fitted contact carries insufficient information. These controls neither test QCD directly nor supply confinement.

## Audit

The independent reviewer received the parent action, benchmarks and known experimental target. The threshold sensitivity and shape comparisons are exploratory. [Replay](replay.sh) uses the parent environment, six Lean checks and seven Z3 outcomes (four UNSAT and three SAT). The SAT controls can be checked from the alternate threshold branch, a=5 and r=1 with and without range, and the same a,r with positive k⁴ coefficient h=.5. The pole residual 2ak−2−ark²+2ahk⁴ changes sign between .20 and .23 in both h=0 and .5 cases. Lean checks reduced implications. Arb controls the displayed arithmetic and brackets, with analytic assumptions described above. No empirical odds ratio is assigned.

Under simultaneous scaling of all energies by l and lengths by 1/l, the quantities μB a²/(ℏc)², B/μ, σ/a² and f/a remain fixed. An additive constant multiplying the identity cancels between continuum threshold and level. For likelihoods depending only on those ratios and differences in common units, both directions have zero Fisher information. Changing F at fixed a,L and masses changes a dimensionless prediction and cannot be a choice of units. Measured frequencies require an energy calibration, cross sections and concentrations rely on spatial metrology, and the pole uses supplied metric dynamics. Neither durations nor lengths come from order counts. A same-record fundamental metric remains allowed.
