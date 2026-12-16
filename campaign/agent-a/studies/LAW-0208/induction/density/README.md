# Event density is unstable even with a whole curve of readings

**Analytical result with a certified witness in response to [review #451](https://github.com/prabhatg/no-time-physics/pull/451).** A finite number of exact low-energy readings, area entropy and curvature contact can stay fixed while the proposed four-volume event rate grows without bound. Even knowing the full inverse response curves to arbitrarily small but nonzero uniform **absolute** error does not cure this instability. The stronger statement for exact values throughout an open interval is false under the same assumptions.

[Forecast](plan.md) · [Lean](Small.lean) · [Z3](verify.py) · [Numerical enclosure code](uniform.py) · [Arb certificate](uniform.log) · [Finite detector](heat.log)

## Exact constraints and arbitrarily accurate response curves

Use the [LAW-0207 nine-column calibration](../../../LAW-0207/density/README.md). No retuning of the area bridge or the subthreshold extension. The physical hypothesis being challenged is ρ=∫ t f T dt with efficiency one and supplied metric units. The common filter f retains both shear density T and current density J. The elementary column at cutoff u>2 is B/b(u) times the indicator of t≤u, with b(u)=∫₂ᵘ T dt and B=8 log(2)/3. Only the mixture must stay within the unit cap. Let μᵤ be the resulting probability measure fᵤ T dt/B.

Use the old strictly positive base shares .01 on 3,4.25,5,6,9,12,20,36 and .92 on 80. Keep the stress fraction, induced z(0), 1−X and z at Q=.25,1, raw entropy E, signed curvature contact C and maximum filter height. The last row fixes the complete filter below threshold. The entropy prescription weights each species by ∫ f(t) exp(−m²/t)dt. The tower fields, curvature couplings and all normalization constants remain as in the prior calculation.

Write M for the first nine measurement columns, c(u) for a remote one. On appending u=n², change the shares by d/n with d=(−M⁻¹c(u),1). This keeps all nine readings exactly. Every component of c(u) is bounded for large u. In fact b(u) grows as (25/2)u, the unnormalized entropy integrands are bounded, and the unnormalized electric integral grows only logarithmically. Therefore d is bounded. For sufficiently large n every share remains positive, the sum remains one and the common filter is monotone with unchanged cap. The remote rate grows as Bu/2. Its added contribution grows as Bn/2, the corrections on the original support vanish as 1/n, and the total rate diverges.

The column X(Q)=∫t/(t+Q)dμᵤ lies in [0,1] for **every** Q≥0. The electric coefficient z(Q)=∫ f J/(t+Q) dt is between zero and z(0). Since the signed changes sum to zero for both normalizations, the two suprema of the absolute changes are bounded by

    sup |ΔX| ≤ Σ |dᵢ|/(2n),
    sup |Δz| ≤ Σ |dᵢ| zᵢ(0)/(2n).

The bounds follow by separating the positive and negative shares, each carrying half the absolute weight. Both vanish. The original finite constraint argument extends to other bounded normalized readings by choosing a basis of their columns and positive interior shares with cap slack. No uniform statement for boundary calibrations, fixed maximum support, exact direct event counts or absolute-error control of the unbounded kernel QX follows.

**Certified case.** n=10¹⁰, u=10²⁰. The original nine-column determinant excludes zero. The positive linear solution has the following properties.

| Quantity | Base | Modified |
|---|---:|---:|
| Area entropy and contact | 2.40804481, −2.40227940 | Identical |
| Maximum filter height | .4520719153 | Identical |
| Proposed rate | 80.88668994 | 9,241,962,488.35 |

The rate ratio is **114,258,136.85**. For every spacelike wave the absolute X error is below 1.137×10⁻⁹ and the absolute z/Z₀ error below 1.693×10⁻¹¹ using Z₀=316.018149876. This uses the same base as the prior factor 11,666,522 test. The old [witness](witness.py) and [log](witness.log) are retained. The new calculation uses 440-bit Arb arithmetic and the prior fine quadrature. Lean checks finite cleared cancellation and growth implications, Z3 checks associated inequalities. The function-space argument uses ordinary analysis outside the kernel.

**Adversarial exception.** Exact X on any open positive interval determines it on Q>0 by analytic continuation. The integrand t/(t+Q) is holomorphic and bounded for Re Q>0 against the finite measure. Since all columns saturate the stress budget, B Q X(Q) increases to ∫ t f T dt by monotone convergence. Hence that exact curve fixes even an infinite rate. The theorem concerns identifiability from finite constraints and stability with imperfect data. It does not rule out a density measurement with different ultraviolet sensitivity or establish the physical conversion efficiency.

## A finite detector for the divergent heat example

Take a calibrated absorption probability exp(−t/Λ²). Its response to the proposed intensity is ∫ t exp(−t/Λ²) f T dt. For the preceding matched columns the change is at most B Λ² Σ|dᵢ|/(2ne), since the kernel peaks at t=Λ². Thus any fixed finite collection of these detectors can also become arbitrarily close. The postulated absorption law requires an extra energy scale and detector dynamics.

Apply the same response to [LAW-0207's common heat profile](../../../LAW-0207/induction/README.md), Y=1/16. Its unweighted first stress moment diverges. For one light multiplet of squared mass x, put s=t/4. Substituting the earlier heat cut and interchanging positive integrals gives

    RΛ(x) = 4 ∫₀^∞ √u exp(−u/Y) ∫_{u+x}^∞ s⁻¹ᐟ² exp(−4s/Λ²) ds du.

The mass correction is between 0 and 4xY in RΛ(0)−RΛ(x), by bounding √(u/s) by one on the omitted strip. At x=0 put v=u/s. With b=4Y/Λ²,

    RΛ(0) = 4Y² ∫₀¹ √v/(b+v)² dv
          = 4Y² [atan(1/√b)/√b − 1/(1+b)].

The leading term is πY^(3/2) Λ. [Arb](heat.py) uses the earlier mass upper bounds 1.27×10⁻⁵ and 2.55×10⁻¹³ including family splitting.

| Λ | Eight multiplets | Seven family multiplets |
|---:|---:|---:|
| 1 | .17678718 | .15468878 |
| 4 | 1.32336441 | 1.15794386 |
| 16 | 6.03334793 | 5.27917943 |

These are expected filtered counts per supplied four-volume. Neither a finite detector rate nor the formal unsuppressed intensity supplies an absolute clock or ruler. A fundamental metric with matched records remains possible. Replay with the parent script.
