# How much charge can the stress spectrum support?

[Massless branch](photon.md) · [Inputs](sources.md) · [Final mass bounds](ceiling.log) · [Two gravitational criteria](joint.log)

**Conditional result, certified algebra and intervals.** At fixed positive shear budget and zero independent kinetic coefficient, the five extra unit groups defined below require at least one mass ≤53.970 GeV, even if all five masses and all allowed filters can vary. Allow 1% independent kinetic normalization and the ceiling rises to 127.669 GeV. The assumptions about charge assignments, visible thresholds, cancellations, photon cutoff and absence of other sectors are essential. These are falsifiable bounds on a model family. A particle mass has not been measured or uniquely selected.

## Cost of the current

Use tower units and the soft target Z in [photon.md](photon.md). For each threshold a=4m² write β=√(1−a/t) above threshold and take zero weight below it. A scalar count refers to complex fields. The [original table](tower.py) has (a,s,d)=(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0) with Dirac count d. For unit charge

    T=[(s−2d)β⁵+5dβ³]/30,     J=[(s−2d)β³+6dβ]/3.

Each added group has a Dirac field and two equal-mass complex scalar partners with curvature coupling 1/4. This preserves the earlier free flat and Newton cancellations. Its shear is β³/6. Squared Dirac charge r gives J=2rβ(1−β²/3) for neutral partners, 2rβ for equally charged partners. Each row has one filter 0≤φ(t)≤1 acting on both T and J. No independent adjustment of the two responses within a row is allowed.

For any g>0 the stress budget ∑∫φT≤B′ implies

    z(0)=∑∫φJ/t ≤ gB′+∑∫[J/t−gT]₊.

The positive part selects exactly the interval from a to U=a+12r/g for an all-charged group, or to the positive root of gU(U−a)=r(8U+4a) for neutral partners. For old rows see top in [tower.py](tower.py). Choose g so the cuts saturate the budget, which makes the bound sharp. Cost decreases continuously with g. The β substitution gives the primitives in [atom.py](atom.py), with opposite-sign brackets checked in Arb. For x=t−a the all-charged surplus density equals

    √x [12r−gx]₊ / [6(x+a)^(3/2)].

It decreases with a for every x. Therefore at fixed lower mass M the optimal common-mass dual bounds **every** split spectrum from above. Equality is accessible by placing all added groups at M with the optimizing filters. This proves the lightest-mass ceiling for this charge table. See [Z3 and Arb](ceiling.py). Further neutralization of charged fields can only reduce the available current.

## Magnetic moment filter

Use one additional vacuum polarization insertion with the [spacelike kernel](sources.md). Only the new rows are charged against the tolerances. Set E=mℓ² and C=ξ²/(1−ξ) for 0<ξ<1.

    Δaℓ = α/(πZ) ∫ φJ/t dt ∫₀¹ x² dx/[t/E+x²/(1−x)].
    ξ³/[3(t/E+C)] ≤ inner integral ≤ E/(3t).

The lower bound keeps x≤ξ. For a fully charged group ∫ₐᵁJ/t²=4rβ(U)³/(3a). Use ε_e=10⁻¹¹ and ε_μ=2×10⁻⁹ as diagnostic allowances. No cancellation against independent dipole operators is permitted. These tests omit higher orders and the full Standard Model error budget.

**Uniform bound.** Subtract ΛΔaμ before applying the dual with g=12, H=4000, ξ=.98 and Λ=3(H+C)Zπ/(αξ³). The new effective current fraction is at most [1−HE/t]₊. Below V=4r/g use J≤2r and drop shear. Above V maximize 2rβ/t−gβ³/6 over β≥0 to give 4r√(4r/(gt))/(3t). Its integral is 8r/3. Thus for HE<V each extra row contributes at most

    2r[log(V/(HE))−1+HE/V]+8r/3.

Add gB′, known-row surplus and Λε_μ. Negative lower bounds on Δa are vacuous. [Solver and intervals](mu.py) cap z/Z with two extra unit groups at .982134 for one known lepton and .921565 for three. Both fail 99%. The simpler [electron check](budget.py) splits at 80000 m_e² and keeps x≤1/2. With t≥4m_e² the low contribution is at most 27×80000 ε_e Zπ/α, the high bound per row is 2r log(V/(80000 m_e²))+8r/3. One extra unit group reaches at most .962650 of target in the one-lepton case.

## Failed spectra before adding photon stress

Here B′=B, η=0 and k counts extra all-charged unit groups. Each line changes specified input assumptions. The historical common hierarchy and the weak massive benchmark remain separate controls.

1. **One visible electron**, neutral partners. Other rows are 2+k unit groups and nine each at r=4/9,1/9. With k=0 and M≥m_e the [maximum](atom.log) is .91055Z or less. The k=1 solution at 4.56 m_e fails the electron test. At k=2 the muon test fails despite passing the electron gate. At k=3 both pass.
2. **Three known lepton masses**, neutral partners. Keep the two ninefold rows and k new unit groups at one M. The [k=2 solution](mu.log) is 8.862 MeV and fails. At k=3, M=3.46515 GeV gives Δa_e<2.61×10⁻¹⁴ and Δa_μ between 1.0376 and 1.1148 ×10⁻⁹. But the free colored production ratio 3J_color/4=7.5β gives .737 and 5.650 at 6.964 and 10.538 GeV against 3.597 and 3.591. At k=4, M=358.34 GeV gives zero for both. [Z3](production.py) excludes any common mass at 10% in this proxy.
3. **Split visible thresholds.** Use effective u,d,s,c,b,t masses (.35,.35,.35,1.5,4.8,173) GeV, each threefold with neutral scalar partners. The visible Dirac ratio ∑3rβ(1+2m²/s) passes 10% at [all seven energies](split.log), maximum error below 7.85%. This retrospective choice followed inspection of both endpoints. Precision data, confinement and hadronization remain unaccounted for. Even with this change k=4 requires Δaμ>1.043×10⁻⁸ for arbitrary new masses and filters at exact normalization. At k=5,6 the common solutions before photon stress are 69.03 GeV and 44.01 TeV.

## Charge and gravity after including the photon

Keep the split visible proxy. [Lean](Vacuum.lean) checks the signed integer balances. For the Maxwell pair of coefficients (1,−2) add two neutral minimally coupled real scalars and one neutral Dirac field. Their combined massless shear is (12+2+6)/60=1/3 including the photon. Impose a shared sharp cut 0<t<1 for these massless states. Thus B′=B−1/3. The signed cancellations are free-field constraints. They do not cancel the positive shear or compute the cosmological constant.

In units where a fully charged unit group adds one to the magnetic coefficient, the unfiltered logarithm is 75+2×8/3+k. Neutralizing 32+6k of the 84 complex scalars at a=8 restores 75 at unchanged stress. For this construction keep the original cuts there and solve again for the common M. This retains a particular asymptotic coefficient, with no guarantee for a finite-cut response. [Results](joint.log) and [stability variations](stability.log) follow.

| k | Exact soft ceiling, GeV | Ceiling at 99% induced, GeV | Common mass with matched log, exact, GeV |
|---:|---:|---:|---:|
| 4 | .003191 | .009361 | See failed light case in joint.log |
| 5 | 53.96918 | 127.66833 | 53.93618 |
| 6 | 35361.25 | 72467.30 | 35344.39 |

At 100 GeV the k=5 cap is .99283693Z or less. Exact induction with every new group at least this heavy needs k≥6. At M=53.96918 GeV, 207 GeV pointlike photon exchange gives 1.965 pb per Dirac and .315 pb per complex scalar. This is in strong tension with [OPAL's stable-charge benchmark](sources.md) under its applicability assumptions. The ceiling alone permits lighter masses outside that search, different lifetimes or interactions. No blanket experimental exclusion follows.

For k=6 matched, three groups at 3.53444 TeV and three at 353.444 TeV also meet the normalization. Both split and common cases give the paired crossover in [.11144850,.11144855] M_P. This is limited resolution. The gravitational diagnostic uses

    X(Q)=1−∑∫φT Q/(t+Q) dt / B,   Q=p²,
    X(4Q)−4X(Q)+3=.05.

The paired expression is increasing because each positive t contributes the increasing kernel 12Q²/[(t+Q)(t+4Q)]. It implements the earlier two-momentum test with a local slope floated. The alternative relative gate (X(Q)−X(4Q))/(X(Q)+X(4Q))=.01 gives a different crossing, .04699751 M_P versus .11342335 for k=5 at exact normalization. The two conventions and the independently chosen causal nonlocality scale remain distinct. The [stability test](photon.md) is essential before treating any exact-induction example as a Hamiltonian.
