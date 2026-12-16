# What symmetry does a Poisson order actually give?

[Agent B #494, item 2](https://github.com/prabhatg/no-time-physics/pull/494) · [Plan](plan.md) · [Arb and Z3](check.py) · [Results](check.log)

**Result.** Lorentz invariance of a sampling law does not imply a soft theorem for the dynamics. A particular violation in a marked matter sector would give a detectable round-trip anisotropy under ideal conditions. Even an exactly null result in that test leaves the soft charge unconstrained without a dynamical premise.

## Unmarked order and additional matter

Start with homogeneous Poisson events in Minkowski space. A proper orthochronous Lorentz transformation preserves four-volume and causal order. Thus it preserves the independent Poisson laws of disjoint cells and the induced order statistics. A finite laboratory with boundaries and a chosen state need not share this symmetry.

There is also an obstruction to extracting a preferred direction *equivariantly* from the infinite unmarked process alone. At an event placed at the origin with all other events Poisson, suppose a measurable rule returned a future unit timelike vector n and respected every boost. The law of artanh(nˣ/n⁰) would be a probability on the line invariant under all translations. The disjoint integer translates of [0,1) prove this impossible. This argument neither supplies a microscopic action nor rules out directions chosen by independent matter, preparation or boundary marks.

For a countermodel supply a uniform future unit vector n as a **matter** mark, leaving the event process unchanged. On this background use a scalar field with signature +−−− and Lagrangian

    2Lᵢ = (∂φᵢ)² + [δᵢ/(1−δᵢ)] (n·∂φᵢ)²,     0≤δᵢ<1.

In the n frame the kinetic coefficient is positive, the Hamiltonian has positive temporal and gradient terms, and the characteristic speed satisfies uᵢ²=1−δᵢ. Propagation is causal within the original cone. Compare species a with δₐ=0 to species b with δᵦ free. These are local fields on a supplied continuum sampled by the order. This is a counterexample to an inference from *unmarked* statistics alone. A dynamics derived solely from the order under further locality or covariance requirements is a separate problem.

The same marks admit a scalar mediator σ with a positive ordinary free kinetic term and linear sources p Jₐσ and q Jᵦσ with independent coefficients. For prescribed compact sources its retarded responses are p and q times the same Green function even at arbitrarily small momentum. Neither characteristic measurement fixes p/q. Source work and recoil would have to be included for a dynamical scatterer. This example has no gauge-redundant massless helicity-two excitation and makes no claim to violate a spin-two soft theorem. If the stronger dynamical premises give the soft decoupling relation Σᵢ ηᵢgᵢPᵢ=0 in addition to momentum conservation, a two-species exchange of nonzero momentum ΔP gives (p−q)ΔP=0. One nonzero component forces equality. [Z3](check.log) checks this last implication and the freedom without the premise. Sampling alone supplies neither the particle content nor soft factorization, asymptotic scattering states or gauge decoupling.

## A two-way test with independent measurements

In the lab frame write n=γ(1,−v,0,0), G=γ². Set α=Gδ<1 so the lab can receive returning rays. For a stationary arm of length L making angle θ with the x axis, each characteristic satisfies

    t²−L² = α(t ± vL cos θ)².

The positive transit times divided by L are

    [√(1−α+αv²cos²θ) ± αv cos θ]/(1−α).

Switching the sign of v exchanges outward and return readings. No one-way synchronization is needed for the sum. With immediate reflection and no frequency dependence the ratio of round-trip times per length is

    R = (T∥/T⊥)(L⊥/L∥),    R²=(1−δ)/(1−Gδ),
    δ = (R²−1)/(G R²−1),     G>1.

At v=±.6 and δ=.001 the ratio is 1.00028165. The control has R=1. For δ=.01 an arm squared-length ratio 175/176 cancels the entire time contrast. The ruler is essential. When v=0 even a slow species has R=1. Absence of an independently identified n frame removes this bound. Orientation labels identifying parallel and transverse arms are also supplied.

Use eleven count records in matched flat panels. In units of a laboratory reference duration τ let λ be its expected interval count. The design assumes constant sampling density and the four-dimensional volume law. Neither coordinate velocities nor arm lengths enter the estimator.

1. **Durations, four counts.** For each species read the interval counts along one inertial detector between launch and return on the two arms. The fourth root of their ratio gives T∥/T⊥. A common multiplicative timing scale cancels. Unequal reflection delays or detector drift can fake a nonzero effect.
2. **Lengths, four counts.** For each arm mark its endpoints on a common laboratory slice and a common past tip equidistant in proper duration. Use one tip-to-end count U and the count J in the intersection of the two arms from that tip. [Overlap inversion](../../LAW-0229/ranging/README.md) gives H(z)=z²(3−z)/(1+z)=EJ/EU and g(z)=(1−z)/√z. The length ratio is (U⊥/U∥)^(1/4) times g(z⊥)/g(z∥), substituting J/U for H. No velocity of the test field enters. The design lengths and arm durations are τ, so z=(3−√5)/2 and H=.2763932….
3. **Boost, three counts.** From a common point O mark A on the lab line and B on a second inertial line known to follow n. Let y=OB/OA and zₜ=AB/OA in proper durations. All three intervals are timelike at y=4 and |v|=.6, with zₜ²=7 and OA=τ. Fourth roots of interval count ratios estimate y,zₜ. Minkowski geometry then gives γ=(y+(1−zₜ²)/y)/2. This reconstructs relative motion. The identification of the second body with a preferred frame is an external hypothesis.

## Conditional uncertainty

For any one design all eleven means are at least λ/4. Chernoff and a union bound give relative errors ≤ε=√(12 log(440)/λ) with probability ≥.95, without assuming independent overlapping counts. Put r=(1+ε)/(1−ε). Widen every mean ratio by factors 1/r and r. The R error factor is bounded by

    √r × g(H⁻¹(H₀/r))/g(H⁻¹(H₀r)),

with H₀ the design value. The calculation uses Arb bisection for the inverse. For γ use y in [4/r^(1/4),4r^(1/4)] and zₜ² in [7/√r,7√r]. The expression grows with y and decreases with zₜ² here. For every candidate satisfying the same error allowances around the same data as the truth, replace r by r². Extremize the inverse for δ using the largest R and smallest G for the upper bound and conversely for the lower bound, clipping negative lower endpoints to zero. Inconsistent records give no fit. The reference exposure floor is required of both candidates.

| λ | Compatible upper δ when true δ=0 | Compatible range when true δ=.001 |
|---:|---:|---:|
| 10⁶ | .20821 | 0 to .20887 |
| 10⁹ | .007340 | 0 to .008327 |
| 10¹² | .000233015 | .00076735 to .00123259 |
| 10¹⁵ | .000007370 | .00099264 to .00100736 |

These outward-rounded design bounds describe coverage per preselected experiment. There is no observational limit here. At 10¹² an injected .0001 still admits zero under this certificate. For independent repetitions with fixed lengths and boost, two Poisson timing means μ∥, μ⊥ sharing a free overall normalization give profiled information

    16 μ∥ μ⊥/(μ∥+μ⊥) × [ (G−1)/(2(1−δ)(1−Gδ)) ]²

on δ by differentiating the log rate ratio. Unknown transverse gain or length ratio restores degeneracy. Uncertain length and boost are charged in the interval analysis. Detector labels, directional alignment and reflection are ideal here. The [finite label test](../tags/README.md) challenges precisely these resources.

A successful experiment could bound a species cone distortion relative to a tagged moving frame. It would not bound a free soft charge ratio, rule out all preferred-frame effects or establish that the unmarked order alone evolves particles. A fundamental metric with identical joint records is still allowed.
