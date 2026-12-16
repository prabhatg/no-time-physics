# A charged wave on one causal order

[Forecast](plan.md) · [Edge extension](edge-plan.md) · [Smooth repair](smooth-plan.md) · [Hybrid forecast](hybrid-plan.md) · [Lean transport](Cone.lean) · [Lean residual](Repair.lean)

## What is being tested

**Inputs.** Use a static uniform external magnetic field on Minkowski space (+−−−), c=ℏ=1, b=|qB| in inverse squared tower units. For each scalar of squared mass t∈[0,1] assume the action with density

    |∂ᵤφ|² − |(∇−iqA)φ|² − t |φ|².

The source is compact and boundary conditions retarded. In a symmetric gauge centered on the source, qA=b(−y,x,0)/2 up to field orientation. Write σ for squared separation, z for squared transverse spatial separation, a=b²/12. A kernel includes parallel transport U on the straight chord from its source. With the source at the origin U=1. Translations to arbitrary endpoints restore U by a gauge transformation. Its pure-gradient endpoint law follows by [Cone.gauge](Cone.lean). Take L=δ₊(σ)/(2π), θ the future timelike indicator and D the charged wave operator. On an axially symmetric amplitude the rotation generator annihilates the amplitude, leaving □+t+3az. This includes the quadratic gauge term required by the action.

**Hypotheses on gravity, particles and stress throughout.** For comparison with [LAW-0219](../LAW-0219/signal.md), average with dν=t²dμ on [0,1], the supplied 91-group positive measure μ=dS/B₀, B₀=8 ln(2)/3 and Mⱼ=∫tʲdμ. The scalar and transverse traceless linear inverse M₁−J(Q), J=∫dν/(Q+t), M_P²=B₀/(2π) and a common test charge in the scalar experiment are separate assumptions. A background-field scalar response does not assign electric charge to gravity, a universal charge to real particles, or establish the stress vertex of the order. No event rate is equated to vacuum energy.

## The missing term

**A/P.** Write a single-mass propagator as U[L−θ F(σ,z)/(8π)]. Applying D distributionally, □θ=4δ₊(σ) away from the source and the cross derivative contributes 4 X·∂F on the sheet. Thus

    F(0,z) + 2z ∂z F(0,z) = t+3az,
    F(0,z) = ∫₀¹ (t+3az v²) dv = t+az.

The continuous solution is unique by integrating d[v F(0,v²z)]/dv. [Cone.boundary](Cone.lean) proves the integral conclusion. The point-source normalization is carried by L. The averaged cone value is **M₃ + b²z M₂/12** in these interior units. The old [phase-only rules](../LAW-0219/probe/state.md) both miss the second term. A phase is necessary for gauge covariance and cannot fix the radial amplitude.

The interior equation is

    4σ Fσσ + 8 Fσ + 8z Fσz − 4(Fz+z Fzz) + (t+3az) F = 0.

An independent [heat-series calculation](aperture.md) solves this at the earlier fields. Below we construct a causal iteration which does not need those fitted field tables.

### First attempt, correct only the edge residual

Let W=U L. Then D W=I+E₀ with E₀=U(t+3az)L. The right differentiation W D gives the same result by charge conjugation and exchanging endpoints. The partial sum W Σ(−E₀)ʲ has only the last residual by [Cone.residual](Cone.lean), with no commutativity assumption. In a compact lab window of duration T the factors t+3az are bounded by 1+3aT². All absolute path terms are dominated by the massless convolution powers of [LAW-0218](../LAW-0218/response.md), with two factorials in the denominator. Thus the continuum series converges there. Each extra transmission now carries its own field and edge length.

The first two legs use the uniform split of X into null increments Y,X−Y and a product of phases. The split has mean X/2 and fluctuation covariance (XᵢXⱼ+σδᵢⱼ)/12 for spatial components by boosting a sphere of radius √σ/2. Thus E z(Y)=z/3+σ/6 by [Cone.split](Cone.lean). Its phase relative to the direct reference tends to one at the cone. This gives the correct boundary. At rest, σ=1, the two-leg contribution alone predicts D(40)≈105.37 in the [aperture convention](aperture.md). It fails even in sign. For z≤σ≤s the laboratory duration squared is σ plus the entire spatial square. Require explicitly that it be ≤2s, as holds in the rest experiment. Bounding later terms with V=1+6as gives error in the interior in 8π units at most M₂ V²s/[8(1−Vs/24)] when Vs<24. [Arb](magnet.log) verifies error below .01 M₃ at s=2⁻⁵, 2⁻⁹ and 2⁻¹² for b=1,40 and 240 respectively. The [two-step chart](labels/README.md) implements that conditional mean inside its calibrated band if the field phases and z are given. It does not implement all repeated null steps. Also, compact convergence does not justify integrating term by term over unbounded time. The [mode test](modes.md) gives explicit divergence.

## A smooth remainder from the cone equation

**A/P.** Use a field-dependent starting kernel P, chosen before evaluating the new iteration. Denote by Φ(m,σ) the free interior solution with squared mass m,

    Φ = Σ_{j≥0} (−1)ʲ m^(j+1) σʲ/[4ʲ j! (j+1)!].
    P = U [L − θ Φ(t+az,σ)/(8π)].

The substitution agrees with the full zero-field solution and the required boundary. It depends only on data of the two endpoints and field. It imports a known free continuum kernel. It does not import the solution of the magnetic problem.

The two factorials allow differentiation on compacts. For m held fixed, 4σ Φσσ+8Φσ+mΦ=0. Also 4Φσm=−Φ by an index shift, [Repair.bessel](Repair.lean). Substitute m=t+az in the interior equation. The two terms 2az Φ and 8az Φσm cancel identically. [Repair.residual](Repair.lean) checks the cancellation. Therefore

    E = D P−I = P D−I = θ U a/(2π) [Φm + az Φmm],
    G = Σ_{j≥0} (−E)^{*j} * P.

Here products integrate over spacetime, ordered from right to left. Right differentiation uses the source covariant derivative with opposite charge and yields the same radial formula. Crucially E has **no massless sheet and no derivative of a sheet**. On taking a timelike limit to σ=0, its regular amplitude tends to a/(2π). A nonzero field can have a smooth correction arbitrarily close to the cone.

The derivative Φm equals the circle average of cos(√(mσ) cos θ′), by integrating the powers of the cosine. Hence |Φm|≤1, |Φmm|≤σ/4 by |sin v|≤|v| and the angular second moment. Also |Φ|≤m. On any finite time window u≤T the interior amplitudes of P and E are bounded by

    p=(1+aT²)/(8π),    e=a(1+aT⁴/4)/(2π).

After each correction the convolution error has one more timelike integral. In an ordered spacetime box the volume of j ordered integrations is bounded by the box volume to power j divided by j!, proving convergence, vanishing residual and the inverse identity on compact tests. Equivalently L*L=θ/(8π) gives the sharper absolute j≥1 term bound in 8π units

    (8πe)ʲ [ (σ/4)^(2j−1)/((2j−1)!(2j)!) + 8πp (σ/4)^(2j)/((2j)!(2j+1)!) ].

These controls imply uniqueness within the retarded construction. For T≤1.02, σ≤1.0201, [Arb](magnet.log) bounds the integrated spectral error below .00001 in those units by keeping j=0 through 1, 10 and 50 for b=1,40 and 240. The omitted first term times M₂ is divided by one minus the largest remaining ratio. The [ten-update result](modes.md) concerns a different norm and a damped iteration.

## How to transmit it on the same configuration

**A with independent [hybrid audit](hybrid/README.md).** Superpose a stationary mixing chart of launch sites and independent homogeneous Poisson sites of intensity ρ>0. Supply the combined causal order, site roles and the geometry and field used in P,E. The two processes have diffuse intensities, no accidental cross-null edges and finite total density. Independent mixing gives mixing of their product. One may use the [hard chart](../LAW-0217/chart.md) with saturated arrows of weight .21029822… or the [64-octave chart](../LAW-0219/order.md) of the record panels with low-low calibrated arrows .26637775… . Both use the appropriate exact 1/(2πc₁) rather than the rounded value. The latter is calibrated per typical chart launch counting all chart launches, including silent ones. Nearest null covers with [their own coefficient](labels/README.md) are an alternative. Compact degree is bounded at fixed maximum height by angular packing. The proof uses the Palm law of the chart, independent of the Poisson sites.

1. From a chart launch transmit the direct part of P to chart null neighbors with the calibrated weight times U. Transmit its regular part to each timelike Poisson successor with weight P_regular/ρ.
2. At each arrival retain the received amplitude as a contribution to the detector. Send −E/ρ times the amplitude to every timelike Poisson successor. Iterate only inside the causal preparation and readout window. The order is acyclic. At fixed t, sums at the same event can be combined before transmission. A chart site used as a first arrival must distinguish this role from a fresh launch.
3. Include all attempted launches and all phases. There is no refresh between hops. The 91-group integral is a parameter average outside the dynamics unless a continuum of modes or a quadrature approximation is implemented.

For j ordered Poisson arrivals the expectation of the sum over distinct tuples is ρʲ times ordinary integration. To see it directly, condition on the number in a box. The points are independent uniforms, and the expected falling factorial is the jth power of the mean by the Poisson series. Chronological tuples have distinct vertices. Each inverse intensity cancels one factor. In paths beginning on the sheet, apply the calibrated chart mean once, independently of the interior sites. This gives the stated continuum terms on every bounded detector test. The same equality holds with bounded insertions on those particular transitions.

For example, if N bulk points are in the box and B is one plus the total absolute direct chart weight, the absolute path sum against a unit-bounded detector is at most B(1+max(p,e)/ρ)^N by ordering subsets. [Repair.poisson](Repair.lean) sums its square, giving conditional bound B² exp(ρ volume [(1+max(p,e)/ρ)²−1]). The [shared-arrival audit](hybrid/README.md) obtains a sharper conditional estimate and a direct variance discriminator. Thus the exact retarded **mean** and a finite local absolute second moment coexist on a mixing order. For one typical infinite realization, translation averages of integrable scores over expanding boxes recover that mean. No finite measurement rate follows from ergodicity. Increasing field, window size or decreasing density can make the variance impractical.

**What this changes.** The construction replaces repeated actual lightlike paths by at most one lightlike step followed by timelike propagation. A gate asking for two consecutive null steps has zero weight here and strictly positive mass in the older resolved rule. This escapes none of the [resolved path exclusions](marks/README.md). Even at b=0 the timelike mass tail is already supplied in P. A rival that loads the final exact magnetic answer on its first link needs no subsequent updates and matches all endpoint means. It lacks the predicted internal corrections. At b>0 an insertion selecting one correction from an initial null arrival isolates −E*UL, nonzero near the cone by the positive limiting amplitude of E in the reference gauge. This intervention needs access to the internal update, not merely the endpoint.

Bulk sources cannot relaunch the direct term with the same local law. Neither reciprocity for arbitrary marked sources, per-realization quantum unitarity, a dynamical Maxwell stress, nor order-derived measurement of z has been established. The gauged action fixes the continuum target. The random order gives a causal weighted estimator and a proposed linear dynamics with extra inputs. The two should be distinguished in interpreting the evidence.

## Paired reversal control

**A.** Keep both populations, reverse time orientation and use the conjugate phase on every reversed edge. In a finite window the transfer matrix from chart launches to readings has the form R (I+E_d)⁻¹ P_d, where P_d injects the first arrivals, E_d sends subsequent corrections, and R restricts the readout. Nilpotence makes the inverse a polynomial. The paired adjoint is exactly P_d† (I+E_d†)⁻¹ R† by reversing every path, including its real inverse-intensity factors. This is an identity of finite counting inner products. It requires the chart projection at the end of the reversed path. The null edge, if present, comes last in this adjoint. A probe that relaunches the forward rule at an arbitrary receiving event would instead need an initial null edge there. At a bulk event it almost surely cannot supply one. Thus paired matrix elements can agree exactly while a local exchange of source and receiver fails. This check does not prove reciprocity under identical physical preparations.
