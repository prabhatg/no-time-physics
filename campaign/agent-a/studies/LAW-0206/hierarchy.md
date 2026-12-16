# Can light charged matter pay the missing electromagnetic cost?

[Agent B #447](https://github.com/prabhatg/no-time-physics/pull/447) · [Forecast](hierarchy-plan.md) · [Lean](Hierarchy.lean) · [Arb and Z3](hierarchy.py) · [Root brackets](hierarchy.log) · [Matched gravity](matched.log) · [Independent spectral tests](light/README.md)

## Question and answer

**Certified for the one-loop model.** Agent B reproduced the earlier 6.60245% cap and proposed using much lighter charged matter to escape it. I confirm the example. The slope 4K is the limiting slope for K unit-charge multiplets. At any finite positive mass the actual derivative is strictly smaller. A single family with the charged lepton and quark charges, color multiplicities and extra scalar partners requires a mass of **2.07805 × 10⁻⁷⁰ M_P** when all seven charged multiplets have equal mass. It increases the magnetic logarithm to 77⅔ and changes the shear. This is a severe hierarchy requirement in an illustrative completion. It is not a mass prediction for any observed particle.

## The allocation

Take the [old five-row spectrum](../LAW-0205/action.md), B=8 log 2/3 and M_P=√(B/2π), no extra Maxwell term in this single-current test. Keep one fraction between zero and one at each t per row for both cuts. Use z=16π²/e². The old z₀=316.018149876 is an externally held model reference. The separate physical target 4π × 137.036=1722.045164 uses Agent B's rounded input, consistent with [CODATA 2022](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv). The displayed precision in the mass brackets is computational at that fixed input. The actual particle spectrum, electroweak thresholds, confinement and radiative corrections have not been fitted. The present calculation refers to a massless Abelian kinetic channel. In particular, the two massive-vector action in the other experiment has no unscreened Coulomb pole.

For each light multiplet take S=2 complex scalars at ξ=1/4, D=1 Dirac at common mass m, all with charge squared r. The heat coefficients c=S−2D and d=(1−6ξ)S+D vanish separately. [Lean](hierarchy-lean.log) proves both scaled cancellations and their products with arbitrary moment weights. Thus the four flat weights 1,m²,m⁴,m⁴ log m² and the three curvature weights 1,m²,m² log m² are unchanged. This free determinant argument needs exact degeneracy and a common regulator, not supersymmetry. Magnetic coefficients add r per multiplet. No such cancellation protects that logarithm.

With a=4m² and β=√(1−a/t), the new cuts are T=β³/6 and J=2rβ. Their ratio J/(tT)=12r/(t−a) sets the optimal endpoint U=a+12r/g for the positive budget multiplier g. All five inherited endpoints are recomputed at this g. Fill to ∫fT=B. The cut disappears at threshold and at positive masses the budget decreases strictly with g. Apply the pointwise bound fJ/t ≤ gfT+max(0,J/t−gT). Equality holds at the selected endpoints. With b=β(U), L=atanh b−b the increments are

    ΔB = (U b³−3a L)/6,     Δz = 4r L.

Writing x=t−a gives a surplus integrand 2r√x (1−x/h)/(x+a)^(3/2), h=12r/g. Differentiate along the optimum with respect to −log m. The multiplier terms vanish by budget saturation and the endpoint integrand is zero. Substitution y=√[x/(x+a)] gives

    d z_opt / d(−log m) = Σ 12r ∫₀ᵇ y²[1−a y²/(h(1−y²))]dy
                         = Σ (4r b−a g L).

This is positive, strictly below 4Σr, tending to it as m→0. Finite positive endpoint limits follow by bounding the stress cost by its massless value and including the original tower. The integral argument is analytical, with the primitive, slope inequalities and allocation checked by SymPy and Z3. At m=.1, K=8 the slope is 26.7219 rather than 32. Hence a long logarithm can control a hierarchy but does not set its multiplicity.

| m in tower units | K=1 fraction of z₀ | K=8 fraction of z₀ | K=8 derivative |
|---:|---:|---:|---:|
| .1 | 8.0924% | 17.5091% | 26.7219 |
| .01 | 10.9110% | 39.7127% | 31.8589 |
| .0001 | 16.7380% | 86.3194% | 31.99997 |
| 10⁻⁸ | 28.3960% | 179.5833% | ≈32 |

An optimum above the target denotes capacity. It cannot be used with a negative bare kinetic term. At a hierarchy root the optimum meets the target without such a term. We use Arb bisection with explicit opposite signs at the final mass endpoints. The asymptotic slope only proposes a center. Independent complex-ball integration uses t=a exp(s²), omitting s<10⁻¹⁰. The omitted charge is bounded by 4r·10⁻³⁰/3 since β≤s and the stress is smaller for these masses. [Outputs](hierarchy.log) give ball enclosures and bracketing signs.

| Charged sector added | Σr | m/M_P at target | Magnetic log | Flat and Newton moments |
|---|---:|---:|---:|---|
| Eight unit multiplets | 8 | 3.95150 × 10⁻²⁴ | 83 | Preserved |
| One completed family | 8/3 | 2.07805 × 10⁻⁷⁰ | 77⅔ | Preserved |
| Same family with one shared cutoff for its seven states | 8/3 | 1.80209 × 10⁻⁷⁰ | 77⅔ | Preserved |
| Three completed families, equal masses | 8 | 2.81240 × 10⁻²⁴ | 83 | Preserved |
| Charged Dirac content of one family only | 8/3 | 6.14659 × 10⁻¹⁰⁵ | 76 7/9 | Lost |

Here 1+3(2/3)²+3(1/3)²=8/3. The neutral lepton is omitted. The Dirac-only row holds B fixed by hand to diagnose the failure. Its slope tends to (8/3)Σr. None of the additions keeps the magnetic log at 75 for the full unfiltered fields. Different masses enter through weighted logarithms in the light limit. Neither the family count nor the scale is selected by this calculation. Rescaling the probe charge changes the electric convention. The [earlier bound](../LAW-0205/action.md) still holds on the original five rows with their old charges.

## Gravity and positivity at the very same thresholds

**Additional certified transfer.** Use each hierarchy root, its own multiplier and all corresponding end points in [matched.py](matched.py) under [the additional plan](matched-plan.md). Compute z(Q)=∫fJ/(t+Q) and X(Q)=1−Q∫fT/(B(t+Q)). Both are positive for Q≥0. Each Q times an inverse coefficient is a positive sum of positive multiples of Q/(Q+t), increasing between negative-axis poles. Finite positive mixtures have a reciprocal with interlacing poles and positive residues, plus a contact for a saturated finite first moment. This transverse positivity statement extends by positive spectral limits. It provides neither an interacting ultraviolet completion nor a second gauge kinetic direction.

With p=X(4Q)−4X(Q)+3 the 1% paired minimax gate is p=.05. The fixed inverse gate is X=.99. The pair uses one adjustable linear slope and therefore differs from the fixed gate. For each retained light row use the massless primitive up to U with absolute error bounded by the kernel at zero times a[1+2 log(U/a)], since 1−β³≤2a/t. The heavy terms use direct quadrature. The multiplier decreases with mass at fixed budget. The mass brackets and inverse monotonicity enclose both endpoints throughout each root interval.

| Optimized hierarchy | z(Q=.25) | Paired k*/M_P | Fixed k*/M_P | Paired with all unfiltered cuts |
|---|---:|---:|---:|---:|
| Eight unit charges | 35.209 | .208834 | .087087 | .203736 |
| One completed family | 23.048 | .231258 | .102448 | .217061 |

The low-energy normalization z(0)=1722.045 falls rapidly on the tower momentum scale. This substantial running requires an independent test. The unfiltered paired diagnostic counts all spin-two states independently of electric charge. The [reviewer](light/README.md) also tests an alternative low-only step cutoff and shows that restoring all higher cuts to its one-loop photon while holding the same soft calibration produces a spacelike zero. Keep the old free five-mass prediction .526011501 and the separately compensated two-vector .496710. They have different particle content. The hierarchy solution supplies no evidence that the extra matter can be hidden from finite-wave gravity.
