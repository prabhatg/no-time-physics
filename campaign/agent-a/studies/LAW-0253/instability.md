# The condensate used for the prediction is unstable

[Scan](bands.py) · [Numerical bands](bands.log) · [Validated integration](certificate.py) · [Enclosures](certificate.log) · [Drift bounds](drift.py) · [Log](drift.log) · [Algebra](Trace.lean)

This is an exploratory adversarial test after scoring. A small perturbative width makes a rigid, periodically returning condensate especially dangerous. Self-resonance in small-field models has [precedents](https://arxiv.org/abs/2501.13811). Here we can bound the response for the **particular calibrated late potential**, including departures from exact periodicity in a defined linear equation.

## One period

Set z=mI t_J and y=φ/v₀. Ignore expansion and losses for one reference cycle. Write p=dy/dz, e=16p²+(1−y⁴)². For 0<e<1 take y>0. With κ=k_phys/mI, the scalar and two circular polarizations obey

    y''=y³(1−y⁴)/4
    D''+[κ²+(7y⁶−3y²)/4]D=0
    U±''+[κ² ± κ c y³p]U±=0.

These hard modes lie outside the parent soft bound. Gauge propagation here is in vacuum. A hot plasma can alter it completely. Write 1−y⁴=√e cos θ, 4p=√e sin θ. Then θ'=y³ and

    P=2π Σ_{j≥0} (3/4)_(2j) e^j / [4^j (j!)²].

Expand (1−√e cos θ)^(−3/4) and integrate even powers. The rising-factorial series terms have consecutive ratio below e. At e=.5 the tail after n terms is at most 2^(1−n) inside the sum. The preliminary scan starts at the small turning point. It used two step caps, six energies and thirteen momenta. The columns are e, κ, cap, P, largest determinant error, three traces and three positive log multipliers per z. It selected κ=.4 (4.313 GeV) for the interval test. Traces are invariant under change of initial phase by conjugacy.

Start instead at y=1,p=√2/8 rising. Integrate the polynomial equations for y,p and two columns (value, derivative) of each map. For every step h=P/L use an interval box W and verify Y₀+[−h,h]F(W) lies strictly inside W. This prevents escape and bounds the Taylor remainder by the order-N coefficient evaluated over W times h^N. Generate coefficients recursively by Cauchy products and integration. Repeat at (160 bits,28,320) and (224 bits,32,400). Enclose the return, unit determinants and the following traces. Wronskian conservation also implies determinant one analytically. The exponent is acosh(|trace|/2)/P.

| Equation | Trace | Growth per z |
|---|---:|---:|
| Scalar | 2.9568773012 | >.1199 |
| Gauge + | −2.0634459466 | >.03194 |
| Gauge − | −2.0634459466 | >.03194 |

Equal gauge exponents in this periodic example do not select a helicity for baryogenesis. The exact result concerns this cycle. A band width or an integrated spectrum cannot be inferred from one momentum.

## A bound for 24 successive scalar returns

Allow y''=y³(1−y⁴)/4−g p. Assume 0≤g≤2×10⁻¹² and |g_y p|≤10⁻¹¹. Allow external expansion in g, with its perturbation neglected. Include in the scalar equation both gD' and g_y p D and allow |κ−.4|≤10⁻⁹. The nominal 3H_J/mI plus Γ₀ y⁶/mI satisfies these bounds for H_J≤G²/(√3 M), c=1. Redshift alone there changes κ by <10⁻⁹ in the entire interval. The bounds themselves are the hypotheses, independent of whether this is a suitable medium.

Start at e=.5 on the same rising section. Then e'=−32g p² and θ'=y³−g sin θ cos θ. For e in [.499999999,.5], .735<y<1.144, θ'>.39. Hence a return takes <17 in z. The loss of e over 24 returns is at most 24×17×2×10⁻¹² since 32p²≤1. This closes the assumed interval by continuity.

Compare the coefficient matrices of (D,D') per θ at equal phase with their frozen values. The bounds |∂y/∂e|<1 and |∂[(7y⁶−3y²)/4]/∂y|<24 imply differences below 5×10⁻⁹ in θ' and 26×10⁻⁹ in the restoring entry before division. The frozen matrix before division has operator norm <6. Thus the change in Euclidean operator norm per θ is at most

    δ = 26e−9/.39 + 6×5e−9/.39² + 2e−12/.39.

The largest eigenvalue of the symmetric part of the frozen matrix per θ is |.84−(7y⁶−3y²)/4|/(2y³). Bound its full integral L<3.52 by 2048 Arb intervals. The norm derivative inequality applied on each segment bounds the propagator by the exponential of the segment integral. Variation of constants for the difference of the maps uses complementary segments of one period. Their exponents sum to ≤L+2πδ. Thus every entry of the change is below 2πδ exp(L+2πδ)<.05. This step avoids multiplying two whole-period worst cases.

In coordinates (D,−D') the frozen matrix has rows (1.85330,.74132), (1.40998,1.10357). Even after that allowance all entries are positive and the row sums exceed 2.4. With both components initially ≥r>0 they are ≥2.4^24 r > 1.33×10⁹ r at the last return. The opposite cone follows by linearity. Lean checks the cone implication and iteration. Z3 checks the threshold. Arb controls the frozen map and drift constants. The differential comparison is a paper argument.

This exposes a failure of the background approximation well within a perturbative decay time. For example a seed in this cone of size 10⁻⁸ in field units would formally exceed unity. The estimate applies to a linear mode with a specified seed and no feedback. It does **not** prove that a vacuum ensemble arrives at this phase or remains linear, that the condensate reaches e=.5 intact, or that the resulting nonlinear stress reheats a bath. If earlier feedback intervenes, the homogeneous yield already needs replacement. Metric mixing, inhomogeneous noise, rescattering, thermal masses, fragmentation and subsequent depletion remain open. They motivate the [next study](next.md).
