# Two cusps with different causes

**The real-axis force reverses even in a gauge-compatible example without spontaneous CP breaking.** The original 45/300 TeV spectrum also has a discontinuous angular force on the negative ray. This second effect depends on the mass ratios.

[Review #568](https://github.com/prabhatg/no-time-physics/pull/568) · [Design](design.md) · [Exact, Z3 and Arb checks](test.py) · [Results](test.log). Run `bash replay.sh`. The minimization and wall arguments are analytical. The numerical enclosures apply to the chosen effective theory.

## Separate the tests

Use the leading [chiral Lagrangian, Eqs. 12–14](https://arxiv.org/pdf/2012.03331#page=3) with the anomalous singlet eliminated, positive condensate Σ and a homogeneous complex external field Φ=r exp(iθ). Assume no mass mixings or additional orientation potentials. The signed phase windings total one. Absorb the mass phases into the chiral matrix to obtain a unitary W of determinant exp(iθ). Define mᵢ as cold masses, T=∑mᵢ, S=Σ T/f. The energy minimum is −Sr g(θ) with

    g(θ) = max Re tr[diag(mᵢ) W]/T
         = max ∑ mᵢ cos φᵢ/T,    ∑φᵢ = θ modulo 2π.

Diagonalization gives a doubly stochastic matrix of squared eigenvector components. A permutation of eigenphases attains at least that weighted real trace. The positive real ray has g=1. On the negative ray a trial phase π on one lightest mass m, zero elsewhere, gives g≥1−2m/T≥5/7. Hence the real function of X has a cusp at zero, regardless of spontaneous CP violation.

The separate [Dashen question](https://arxiv.org/abs/hep-ph/9909532) concerns angular alignment at **fixed r>0**, θ=π. The following criterion uses the strict leading singlet-decoupled model. Finite anomalous stiffness, additional light quarks or higher operators can change the boundary.

## Exact classification on the entire positive mass box

Put m=m₁=min mᵢ and R=∑ᵢ₌₂⁷ 1/mᵢ. Among CP-invariant sign choices the best cost ∑mᵢ(1−cos φᵢ) is 2m. Write φ₁=π−∑ᵢ₌₂⁷ φᵢ. Subtracting this cost gives

    2∑ᵢ₌₂⁷ mᵢ sin²(φᵢ/2) − 2m sin²(∑ᵢ₌₂⁷ φᵢ/2)
    ≥ 2(1−mR) ∑ᵢ₌₂⁷ mᵢ sin²(φᵢ/2).

The sine addition bound and weighted Cauchy give the inequality. When mR=1, equality for a nontrivial configuration would require all six absolute sines nonzero by Cauchy, making the sine addition bound strict. Thus mR≤1 preserves CP, with a marginal quadratic mode at equality. When mR>1 use φᵢ=t/mᵢ for i≥2. The cost change is t² R(1−mR)/2+O(t⁴), strictly negative for small t. Every minimizing set has common mᵢ sin φᵢ≠0 by stationarity. Its conjugate has the opposite derivative, giving an angular cusp. A CP-invariant conjugacy class cannot give this nonzero CP-odd derivative.

The [solver](test.log) uses ordered inverse masses in [1/4000,1/30] TeV⁻¹, an exact linear representation of the relaxed parent box. A tied minimum or max/min below six forces CP breaking. A larger spread alone does not decide it. The original pattern with five equal lightest masses has R−1/m=11/150 TeV⁻¹. Across the parent scan in U with D and both Q fixed at 45 TeV, the criterion is always satisfied. The QCD normalization cancels for Σ>0.

**A stronger counterexample.** Keep the [DUUQQL windings](../../LAW-0264/flavors.md), L=1.10 TeV, both Q at 150 TeV and both U at 1800 TeV. Vary only D. These exploratory examples were selected using the central gauge fit. The [gauge](gauge.py) and [interval](interval.py) files are unchanged copies from LAW-0264. In every Picard box the difference x₁−x₂ decreases and the enclosed crossing is the first. The quartic cost is below .03404 in all three.

| D in TeV | R−1/m in TeV⁻¹ | θ=π | Meeting in 10¹⁶ GeV | x₃−x₁ enclosure |
|---:|---:|---|---:|---:|
| 30 | −1/180 | CP preserved | 1.2067 | .00993–.01009 |
| 36 | 0 | Critical | 1.2175 | .03715–.03731 |
| 45 | +1/180 | CP broken | 1.2308 | .07045–.07061 |

Thus a CP wall cannot follow from the gauge requirement alone. These spectra inherit the unresolved condensate magnitude and relic problems.

## Full force at the 45/300 benchmark

For |θ|≤π a trial phase θ/5 on each light entry costs ≤5m(1−cos(π/5))<m. Therefore each minimizing principal phase lies strictly within (−π/2,π/2). Convexity and symmetry reduce the minimization to equal light phases a and equal heavy phases b. For any larger absolute sum corresponding to another lift, scaling all phases down lowers the cost. For positive θ use

    5a+2b=θ,    m sin a=M sin b,   m=45 TeV, M=300 TeV.
    g=(5m cos a+2M cos b)/T,    j=−g′=m sin a/T.
    (F_X,F_Y)/S = (g cos θ+j sin θ, g sin θ−j cos θ).

At θ=π approached from above the X axis, Arb gives a=.594665, b=.084134, g=.9506101 and j=.0305581. The other side reverses F_Y. The ratio |j/g|≈.03215 limits the local angular push at that point. A possible path around the origin need not turn sharply. At the exact ridge the branch is additional information.

## A conditional CP wall cost

Fix θ=π and r. **The minimum barrier over all continuous W paths** between the two aligned vacua is Sr[g(π)−1+2m/T]=.05970103 Sr. The sum of principal eigenphases must go from π to −π, so some eigenvalue crosses −1. That eigenvector alone costs at least 2m. For achievability let t vary from −1 to 1, with phases π−(π−a)t, four copies of at, and two of bt. The total stays π. The cost decreases from the midpoint to t=1 since sin(xt)/sin x increases in x for 0<t<1 and 0<x<π, by monotonicity of x cot x. Apply this at π−a, a and b using m sin a=M sin b. Reflection gives the other half.

For kinetic density F² tr(∂W†∂W)/4 the path coefficient of (∂t)²/2 is K=F²[(π−a)²+4a²+2b²]/2. For a linear static transition across width ℓ, the tension satisfies τ_trial≤2K/ℓ+ℓ ΔV, with ΔV the barrier. Choose ℓ=√(2K/ΔV). This bounds the minimum planar tension above by 2√(2K ΔV). It is a flat-space variational comparison. Use r=.002030978105 GeV, F=1.04791×10⁻⁵ GeV and the parent H. For illustration assign one minimum-tension sheet of area H⁻² per H⁻³.

| Assumption | ΔV in GeV⁴ | Hℓ | Tension upper in GeV³ | Sheet energy fraction upper |
|---|---:|---:|---:|---:|
| Σ=F³ | 7.62×10⁻²³ | 1.94 | 5.15×10⁻¹⁶ | 5.05×10⁻⁴⁷ |
| S=3H²r | 2.43×10⁻¹⁹ | .0343 | 2.91×10⁻¹⁴ | 2.85×10⁻⁴⁵ |

The first width exceeds a Hubble length. The second assumes an enhanced source and requires a separate EFT check. Neither number bounds a moving network or predicts its formation. Allowing r or θ to evolve removes the fixed-determinant path constraint. The two branches need not persist. A sign record could label a local orientation but carries no unique elapsed expansion, even if a domain is found. An area count needs supplied geometry and a survival law. A metric with matching record statistics remains possible.
