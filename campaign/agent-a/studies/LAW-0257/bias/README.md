# What would remove the walls?

[Protocol](plan.md) · [Audit](audit.py) · [Intervals and solver output](audit.log) · [Lean](Tension.lean) · [Axioms](Tension.log) · [Agent B #551](https://github.com/prabhatg/no-time-physics/pull/551)

**The calibrated tree action fails the pressure test for a persistent scaling network.** It supplies exactly zero relative vacuum energy. The scalar determinant alone is far too small. A finite operator can supply the missing pressure at the cost of a new coefficient. A transient set of droplets need never enter scaling. Neither the [box tests](../wall/README.md) nor counting negative sites establishes a cosmic network.

## Tension and the odd term

Use the [central calibration](../../LAW-0256/walls/README.md) exactly as printed there, with GeV units, negative and positive roots u < 0 < v, and

    V = G⁴F²,   F = 1 − Lφ − Qφ² − Bφ⁴,    v₀ = B^(−1/4)
    P = φ − Lφ²/2 − Qφ³/3 − Bφ⁵/5
    σ = √2 G² [P(v) − P(u)] = 6.0100448094 × 10¹² GeV³.

Strict concavity of F and its negative tails ensure exactly two simple zeros. The linear term distinguishes the slopes at the minima but squaring F leaves both energies zero. Completing the gradient square gives the stated tension for the static interpolation with φ′=√2 G²F. For the even limit the tagged Riemann integral of 1−y⁴ on [−1,1] is 8/5. Lean bounds the error of **every** finite tagged sum of mesh ≤ h by 8h via the fifth-power difference quotient and takes h=ε/16. Thus σ₀=(8/5)√2 G²v₀. The relative shift −4.282×10⁻²⁸ uses v₀, whereas [LAW-0256](../../LAW-0256/walls/README.md) used the shifted v for comparison. This small algebraic correction says nothing about calibration uncertainty. Existence of the monotone solution on the whole real line follows analytically by separating variables at simple roots.

At a tree extremum m²=2G⁴F′². Arb resolves m²(u)/m²(v)−1≈3.758×10⁻⁴⁰. Use the [one-loop scalar term](https://arxiv.org/abs/1709.02397) in modified minimal subtraction, m⁴[log(m²/μ²)−3/2]/(64π²). Evaluating at the tree extrema suffices to this order because their first derivatives vanish. The difference (negative minus positive) divided by G⁴ is +1.19×10⁻⁵⁰, −3.18×10⁻⁵¹ and −3.45×10⁻⁵⁰ at μ = 1 GeV, m(v) and G. This is a diagnostic at fixed printed couplings. A physical prediction must include running, finite matching, other fields and thermal effects. A common constant cancels out. No exact reflection symmetry fixes the independent odd counterterms.

At first order a term −cₙφⁿ/Mⁿ⁻⁴ gives normalized splitting cₙ(vⁿ−uⁿ)/(Mⁿ⁻⁴G⁴). At central geometry below, the 10 MeV deadline needs c₅≈2.28×10⁻²², c₇≈969 or c₉≈4.12×10²⁷. These are separate local insertions. Arbitrary extrapolation of odd powers can destabilize the potential. For the nonnegative [h₇ deformation](../../LAW-0256/walls/README.md) on the calibrated action, ΔV/G⁴ ∈ [.99,1.01]δ through δ=10⁻¹⁸ by the negative-root and −.999 split. On y≤−.999 monotonicity gives the lower bound, on [−.999,0] the F² cost exceeds it and the old root gives an upper bound. The sufficient δ floor for 10 MeV is 5.348×10⁻²² over A=.4–1 and C=1–5. The incremental 1% Gaussian-shell slope gate at cutoff G has ceiling 6.6975×10⁻²⁰ using 52.5δ[G/(4πv)]⁶. This gate omits the original action’s own loop problem. The example δ=10⁻²¹ yields nominal T_ann=34.19–34.53 MeV at central geometry, 13.67–48.84 across the box if g stays fixed. No such coefficient is derived.

## A factor of two in network conventions

Use [Saikawa Eqs. 2.17, 2.27 and 3.9–10](https://arxiv.org/pdf/1703.02576) throughout. Take radiation domination with g=g* = g*s=10.75 unless stated, no drag and an already reheated bath. Temperatures in the equations use the same units as M.

    H = √(π²g/90) T²/M = 1/(2t)
    ρw = Aσ/t = 2AσH,    r = ρw/ρrad = 2Aσ/(3M²H)
    Hdom = 2Aσ/(3M²),   ΔV = C Aσ/t_ann = 2CAσHann
    Tann² = M ΔV / [2 C A σ √(π²g/90)].

A=.8, C=1 is the central test. Nominal equality gives 1.101 MeV, requiring ΔV/G⁴ > 1.027×10⁻²⁴ or ΔV^(1/4)>1.510 MeV for earlier disappearance. The radiation approximation becomes unreliable near equality. B's .779 MeV corresponds to A=.4 here, while the previous .870 MeV corresponds to A=.5. Both are valid alternative normalizations of the energy coefficient. B’s table is reproduced using .8σH for density, σH for bias and A=.8 in the GW fit. The latter uses σ/t. If A=.4 were used throughout, the quoted peak powers at fixed temperature would decrease fourfold. These changes are within large network uncertainties.

| T (MeV) | r | ΔV^(1/4) MeV | Peak nHz | Peak Ωh² | Ωh² at 3 nHz |
|---:|---:|---:|---:|---:|---:|
|3|.1347|2.492|.334|1.306×10⁻⁸|1.454×10⁻⁹|
|10|.01212|4.550|1.113|1.058×10⁻¹⁰|3.926×10⁻¹¹|
|30|.001347|7.882|3.340|1.306×10⁻¹²|9.465×10⁻¹³|
|100 with g=17.25|.0000957|15.27|12.05|5.63×10⁻¹⁵|8.70×10⁻¹⁷|

Legacy peak fits use efficiency .7, frequency 1.1 nHz (g/10)^(1/6)(T/10 MeV) and power 7.2×10⁻¹⁸ × .7 A²(g/10)^(−4/3)(σ/TeV³)²(T/10 MeV)⁻⁴. Join cubic and inverse-frequency branches at the peak. A sub-band peak can have an appreciable tail. [NANOGrav 15 yr](https://doi.org/10.3847/2041-8213/acdac6) gives a fiducial strain amplitude 2.4 (+.7/−.6)×10⁻¹⁵ at one inverse year for slope −2/3. Converting with 2π²f²h_c²/(3H₁₀₀²) gives central Ωh²=7.53×10⁻¹⁰ at 3 nHz. The 3 MeV example exceeds this reference. The 10 and 30 MeV examples lie factors 19 and 795 below it. A fitted background is neither a detection threshold nor a wall exclusion. [Delayed GW production](https://arxiv.org/abs/2504.03636) and [faster annihilation fits](https://arxiv.org/abs/2504.07902) illustrate major dependence on the simulations. No transfer function has been measured for this potential.

## Decay products and an observable consistency check

Take false volume fraction 1/2, available energy relative to radiation x=(1+C/2)r and ignore GW losses in the budget to leading order. The three columns are mutually exclusive limits. Prompt equilibrium gives entropy multiplier (1+x)^(3/4). Freely streaming relativistic debris gives ΔN=x (4g/7)(10.75/g)^(4/3) assuming entropy conservation to instantaneous neutrino decoupling. Cold stable debris gives H/Hrad=√(1+x T_ann/MeV) at 1 MeV for equal energy and entropy degrees of freedom.

| T (MeV) | Visible ΔS/S | Free ΔN | Cold ΔH/H |
|---:|---:|---:|---:|
|3|.148|1.241|.267|
|10|.0136|.1117|.0871|
|30|.00152|.0124|.0299|

**Eliminating Aσ/T²** at fixed g=10.75 gives Ω_peak h² = 8.478×10⁻⁹ (ΔN)² for the pure free channel and central C, false fraction and efficiency. This post-protocol relation tests both observables together. For a diagnostic ΔN<.1, peak power stays below 8.478×10⁻¹¹. At central Aσ, T must exceed 10.57 MeV. The 3 nHz value falls as T⁻³ and then T⁻⁷, giving a ceiling 3.33×10⁻¹¹ or 22.6 times below the fiducial background. [ACT DR6 combinations](https://arxiv.org/abs/2503.14454) report N_eff=2.86±.13 and 2.89±.11 including BBN. The .1 target is illustrative. A combination with other predicted radiation, delayed decays or reheating of photons relative to neutrinos requires new transport calculations.

For appreciable energetic emission the review's Eq. 2.32 uses a .01 s screen. Here that requires T>8.59 MeV or ΔV^(1/4)>4.22 MeV. At 3, 10 and 30 MeV the times are .0820, .00738 and .000820 s and available energy per pre-existing entropy is .455, .136 and .0455 MeV. The 3 MeV case fails this screen. Passing it does not establish safe element yields. Scalar lifetimes, hadronic branching, pion-induced neutron conversion, thermalization, neutrino transport and a [nuclear network](https://arxiv.org/abs/2501.09120) are needed. These inputs are unavailable from the tree potential alone.

Run bash replay.sh or bash replay.sh --skip-lean. Ten Lean proofs include the integral, conditional domination and timing algebra. Six Z3 exclusions and three witnesses check reduced relations. Arb at 256/320 bits brackets the two roots by signs and encloses the printed-input diagnostics. No confidence interval on network dynamics or empirical likelihood follows. Duration uses H and length uses the metric wall profile. A fundamental metric with the same records survives.
