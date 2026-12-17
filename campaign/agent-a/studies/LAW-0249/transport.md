# A charge capacity bound on thermal reheating

[Protocol](plan.md) · [Lean identities](Current.lean) · [Solver and interval checks](cert.py) · [Numbers](cert.log) · [Network extension](anomaly/README.md) · [Record test](records/README.md)

## Interaction and what protects it

Use the [previous canonical hilltop](../LAW-0248/dynamics.md), metric R+R²/(6m²), A=(1500 GeV)⁴, φ=2Mq and m=5 meV. Replace its rejected direct Yukawa rate with φ times a linear combination of gauge topological densities divided by f. The sign convention gives energy bias v=φ̇/f per positive winding. Covariantly this describes derivative coupling to a current when the topological density is its divergence. A constant shift changes a perturbative topological term by a boundary contribution. The hilltop potential breaks that symmetry explicitly. Its curvature, the hierarchy 2M/f, nonperturbative susceptibility, loop-induced matter couplings and thermal corrections to the potential are unprotected inputs here. A compact axion with period 2πf would need an additional construction to realize this field excursion. In particular the two-channel model below has no specified ultraviolet particle spectrum.

For the symmetric equilibrium electroweak plasma set B=L=3n, χ=cT², c=4/79, μ=n/χ, Λ=Γ_diff/(2T), with Γ_diff the unbiased winding variance per volume and time. Assume local equilibrium, linear response and a homogeneous fluid. Then J=Λ(v−μ), ṅ+3Hn=J and the inflaton loses power vJ. The first law gives

    X=a³n,    S=a³s,    d=v/T,    w=μ/T,
    Ṡ=(d−w)Ẋ = a³ΛT(d−w)².

This uses the charge contribution to the Gibbs relation and no other entropy sources. The charge relaxation rate Λ/χ is (79/8)Γ_diff/T³ in this convention. This corrects a normalization ambiguity in the earlier 39/2 proxy. The [independent equilibrium derivation](anomaly/README.md) includes hypercharge neutrality. This distinction matters even though a coefficient change alone cannot remove the bound.

## A time-dependent result without a rate ansatz

Suppose |d| and |w| are each at most .1, s≥40T³, and χ≤4T²/79 throughout the hot interval. Denote its final entropy by S_f. Monotonicity of S implies

    |X| ≤ (4/79) .1 a³T³ ≤ S_f/7900.

On any piece where X is monotone, ΔS≤.2 |ΔX|≤S_f/19750. Hence **for J_count monotone pieces, (S_f−S_i)/S_f ≤ J_count/19750**. This holds with arbitrary changes of temperature, scale factor, mobility and driving field within those bounds. In 100 pieces the maximum is .50633%. To deliver 13% requires at least 2,568 pieces. The LAW-0248 cooling requirement was 1−1/1.15532≈.1344. It is used as a comparison scale. That previous history does not establish the susceptibility and entropy hypotheses for every later temperature.

Lean proves the endpoint and finite-sum inequalities, the sign of dissipation and the count floor. Integrating a monotone absolutely continuous X and taking the thermodynamic model as given are analytical steps. The count is of monotone intervals of the macroscopic comoving charge, **not individual microscopic flips**. A high-frequency drive, fast independent charge erasure, unrestricted chemical potentials, changing degrees of freedom outside the assumptions or additional entropy can evade the comparison. A new mechanism has to pay for these resources. No count of reversals was inferred from the observed baryon asymmetry. In the unidirectional case with X_i=0 and B/s=8.7×10⁻¹¹ at the final section, the sharper endpoint budget .2 |X_f|/S_f is 5.8×10⁻¹² if no later processing occurs.

There is a complementary fixed-bath theorem. For a finite passive reaction network, assume the vector of field biases equals the change of some charge combination c in every reaction, and detailed balance yields symmetric nonnegative mobility. The [Lean harmonic comparison](anomaly/Anomaly.lean) bounds the absorptive friction by ω cᵀχ c/(2f²) at every angular frequency. This covers additional slow spectators. The optimum at generator frequency √6 H₀, f≥T gives at most .06202 H₀ with the quoted equilibrium matter. It does not bound a general nonlinear time-dependent process. Earlier work already identified axial screening and extra-sector loopholes, including [Drewes and Zell](https://arxiv.org/abs/2312.13739) and [thermodynamic restrictions on slow roll](https://arxiv.org/abs/2611.31600). The finite-excursion and record tests here do not assert priority over that literature.

## Constructive rival with equal total diffusion

Grant two reactions sharing the same n with mobility Λ±=Λ(1±ε)/2 and biases ±v. The equations give

    J±=Λ±(±v−μ),     J+ + J− = Λ(εv−μ),     J+ − J− = Λ(v−εμ),
    T Ṡ/a³=Λ[(1−ε²)v²+(μ−εv)²].

At ε=0 and n=0 the charge stays zero for arbitrary drive while energy enters at Λv². The gapped charge direction and the driven combination of currents are orthogonal in the mobility metric. The heat is unconstrained by the single-current charge budget. For unequal weights the static residual heat fraction is 1−ε² and equilibrium n=χεv. [The unlabelled equilibrium rival](records/README.md) loses exactly this distinction when one observes only the sum. This is a quantitative mechanism connecting charge screening, the thermodynamic arrow and loss of information.

The SM has no demonstrated second independent electroweak anomaly with these properties. The two channels are hypothetical and reuse the measured-theory diffusion scale as an equal-resource comparison. Coupling to only one combination of B and L cannot realize the opposite assignments. Adding a second gauge interaction must preserve gauge anomaly cancellation and must not introduce another independent screening charge. A lepton-only drain still leaves baryon screening. Detailed balance also fixes fluctuations. At equal weights the independent noise of J+−J− has two-sided power 2TΛ per physical volume even though the mean sum is zero. The cosmological test uses this same normalization for damping and stochastic forcing.
