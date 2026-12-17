# A cost of occupying both vacua

[Design](plan.md) · [Bounds](check.py) · [Results](check.log) · [Lean](Wall.lean) · [Axioms](Wall.log)

**The calibrated tree potential already violates reflection symmetry, yet it gives no pressure difference between its vacua.** A surviving network of walls can spoil an otherwise successful cold-relic solution. This is an independent conditional challenge. A sign map on microscopic scales cannot establish cosmic wall survival.

## Recover what the late approximation dropped

Use the [LAW-0252 central fit](../../LAW-0252/primordial/model.log) as printed, M=2.435×10¹⁸ GeV, G=1500 GeV, a=1.88772118613×10⁻⁹ GeV, b=.0174897780892, C=8.70407796426×10⁻⁵. Write

    V/G⁴ = F(φ)²,   F = 1 − Lφ − Qφ² − Bφ⁴,
    L=a/(2M²),  Q=b/(4M²),  B=C/(8a²M²).

Here B is local notation for the quartic coefficient. Strict concavity gives exactly two roots −u and v bracketing zero. Both minima have zero energy. The nonzero linear term prevents identifying the two signs by a gauge transformation in this calibrated single-field theory. Indeed an exact reflection-invariant smooth potential would have zero slope at the specified origin. The late even action alone could be replaced by a different theory on a sign quotient with appropriate link variables and a prescription for crossing the fixed point. This would remove the disconnected physical minima. Retaining the measured pivot slope would then require more structure. An odd charged reference field could restore an invariant relative sign, in which case one must classify the full vacuum manifold again.

For a static planar interface the energy per area is the integral of (∂φ/∂x−√2 G²F)²/2 + √2 G²F ∂φ/∂x. The first-order interpolating solution exists because F is positive between simple roots, with infinite travel distance to each endpoint. Hence

    σ=√2 G² [φ−Lφ²/2−Qφ³/3−Bφ⁵/5] from −u to v
      =6.01004×10¹² GeV³.

The relative correction to (8/5)√2 G²v is about −1.71×10⁻²⁸ at this central calibration. This tiny comparison is algebraic and does not measure parameter accuracy. The zero-bias static wall has Θ=ρ−3P=3ρ. For a boosted planar wall the integrated energy grows by γ and integrated trace falls by 1/γ, so P/ρ=v_wall²−2/3 after averaging pressure over directions. A velocity-squared of 2/3 can imitate pressureless matter in one reading. Test the negative tangential stress, spatial extent and survival separately.

## Survival test

Assume a scaling area per volume encoded by ρ_wall=A σ H, A=.5–2 including velocity factors. Compare a constant gap ΔV with C_ann σ H for C_ann=1–10, allowing for geometry and dynamical delay. These are sensitivity bands, not derived coefficients. The usual scaling and bias mechanisms are reviewed by [Saikawa](https://arxiv.org/abs/1703.02576). For radiation H=√(π²g*/90) T²/M. Nominal equality with the critical density is H=Aσ/(3M²), corresponding to T≈.8705 MeV at A=1 if g*=10.75 stays fixed. Backreaction matters near this comparison.

| Cooling temperature | Fraction at A=1 | ΔV/G⁴ for C_ann=10 |
|---|---:|---:|
|155 MeV with g*=17–62 endpoints|1.31–2.51×10⁻⁵|1.60–3.05×10⁻¹⁹|
|10 MeV|.00758|5.29×10⁻²²|
|5 MeV|.0303|1.32×10⁻²²|

These fractions apply *before* annihilation. A wall-free cosmology and a long-lived network are both consistent with local crossings. Droplets can contract even without bias. The estimates assume the high-scale plateau has already reheated to a radiation era, no severe plasma drag and negligible modification of gravity at the comparison epoch. A network with zero bias would be dangerous **if** it survives in the scaling regime. No BBN solution or measurement of the network is claimed.

## One-coefficient challenge

Set y=φ/v and add δ G⁴ hₙ(y), with odd n=1,3,5,7 and

    hₙ = [1−(n+1)yⁿ+n yⁿ⁺¹]/[2(n+1)],   hₙ′=n yⁿ⁻¹(y−1)/2.

It is nonnegative, with hₙ(1)=hₙ′(1)=0 and hₙ(−1)=1. The exact positive minimum stays at zero energy. For y≤−.999, hₙ≥hₙ(−.999)>.99. From −.999 to zero, concavity gives F>.0039. At −u/v the bias is <1.01. Thus the minimum on the negative half-line is interior and the gap lies within one percent of δ G⁴ for δ=10⁻²¹. It clears the 10 MeV benchmark with nominal minimum release temperature 13.68 MeV. The bias energy itself and its eventual decay affect the expansion. Earlier removal at QCD would require a larger coefficient.

At n=7 the correction is δ(1−8y⁷+7y⁸)/16. Derivatives through sixth order are unchanged at the pivot, and the normalized plateau height shifts by δ/16. The extra dimensionless acceleration |δ hₙ′/32| is <7.19×10⁻²² through |y|≤1.2. This checks the frozen force gate only. A tiny local perturbation can shift a separatrix crossing. Neither a new run of the complete inflationary mode equations nor an error bound on return times is implied.

**Radiative audit.** For a free massless Gaussian shell estimate take t=Λ²/(16π²v²) as the dimensionless variance from integrating Euclidean momentum to a sharp cutoff. Averaging the added polynomial at first order in δ gives absolute slope δ n (n−2)!! t^((n−1)/2)/2 at zero and curvature n times that slope. Compare with 2Lv and (4Q−2L²)v² respectively. For Λ=G the slope ratios for increasing n are 1.33×10¹⁸, 4.08×10¹⁰, 2086, .000149. Only the last passes both 1% gates. For n=7 the 1% slope ceiling on δ is 6.70×10⁻²⁰, below both QCD pressure targets. At δ=10⁻²¹ the cutoff ceiling is ~3.02 TeV. Λ=v fails badly. This tests only the incremental deformation. The [original quartic sensitivity](../../LAW-0252/primordial/README.md) already fails at a much lower scale without protection. Even the exact degeneracy of the calibrated tree action has no exact reflection symmetry protecting it. A common adjustable vacuum constant can tune today's cosmological constant but cannot remove a relative energy difference.

## Exploratory interfacial energy test

For interpreting the periodic simulation this additional check was developed after the original wall protocol. Use the even late approximation and dimensionless spacing h. Let A=max|y| and D=max|Δy| along links of one axis. In every periodic row count transitions N between y≥b and y≤−b, skipping intermediate sites and including the wrap. Sum over rows. Here 0<b≤1 and V₂ is total dimensionless area. For scalar energy per area E in plateau units,

    E (1+A² h D/2) ≥ 16 (b−b⁵/5) N h / V₂.

To see this, clip W(y)=y−y⁵/5 to its values at ±b outside that interval. Across a link of absolute difference d, let u,v be endpoint values of |1−y⁴|. Along its linear interpolation the chord error of 1−y⁴ is ≤6 A² t(1−t)d². Integrating in t bounds the absolute change of clipped W by d[(u+v)/2+A²d²]. The assigned row energy of the link is e=16d²/h+h(u²+v²)/2. Square completion gives 8|ΔW|≤e(1+A²hD/2). Each transition contributes at least 2(b−b⁵/5) to total variation. The fourth-order periodic Laplacian energy dominates the nearest-neighbor one by the nonnegative squared second difference term. Only count one axis at a time. This lower bound also holds for propagating waves and does not label a topological defect.

Run bash replay.sh or bash replay.sh --skip-lean with the parent environment. Fifteen Lean results cover local identities and inequalities including the chord and bond bounds. Five Z3 exclusions and three witnesses check reduced algebraic conditions. Arb at 128 and 192 bits brackets polynomial roots by signs and encloses the printed-input comparisons. The continuum interface, scaling hypotheses, origin of the bias, quantum stress and network survival remain analytical or conditional. Durations through H and lengths through metric gradients are supplied. A metric twin survives. There is no likelihood or fit to observed dark matter.
