# What the four waves can exclude

**Certified in the scalar transverse traceless channel.** No normalized positive mixture of inverse responses fits all four inherited waves exactly, even with arbitrary thresholds and an adjustable tower slope. The smallest possible maximum absolute mismatch is **.005196554124…** in units of the soft response. A 1% test against this normalization misses the discrepancy. Imposing the older low-wave Einstein calibration changes the answer decisively. The way a source couples to the field also matters.

[Plan](plan.md) · [Construction](construction.md) · [Exploratory tests](extra.md) · [Lean](Minimax.lean) · [Algebra](guard.py) · [Waves](score.py) · [Bounds](score.log) · [Independent allocation](allocation.log)

## Two overlapping wave pairs

The reviewer received the proposed spectral action and prior tower results. The alternative constructions use these same old waves. They are identification tests, without fresh physical data. The four-dimensional reference metric, Euclidean wave number, mass unit, ℏ and c are supplied. The soft Newton coefficient is fixed. Let Q=k² and use the [five-mass reduction](../../LAW-0204/spectral.md). The target is U(Q)=1+αQ+R(Q). Allow a single α on the four waves k=1/8,1/4,1/2,1. Compare against

    X(Q) = ∫ t/(t+Q) dμ(t),    μ ≥ 0,   ∫dμ=1,

where a constant component is an atom at infinity. This includes the proposed positive stress allocation when the unused kinetic weight is nonnegative. For t≥2 the difference X(1)−4X(1/4)+3 is at most 1/9, while the tower predicts .44392331348. Even .01 absolute errors at both waves can cover only .05 of that discrepancy.

**Certified exclusion even without a gap.** Write p₁,p₂ for the tower's differences U(4Q)−4U(Q)+3 at Q=1/16,1/4. They are .02969309008 and .44392331348 independent of α. For a single atom let u=16t. Its corresponding values are

    a(u) = 12/[(u+1)(u+4)],     b(u) = 192/[(u+4)(u+16)].

For any y>0 take L=32(y+1)²(y+10) and M=(y+16)²(2y+5). Exact rational algebra gives

    L a(u)+2880−M b(u)
      = 2880(u−y)²(u+2y+21) / [(u+1)(u+4)(u+16)] ≥ 0.

This survives mixing. If every wave error X−U has absolute value ≤E, then

    5(L+M)E ≥ M p₂ − L p₁ − 2880.

**Proved** in common integer ticks by lowerBound, with alternate checking saturation. **Certified** over reals by Z3. The positivity of the measure is assumed. Choose the unique y with a(y)+b(y)=p₁+p₂. Both terms decrease strictly from 3 to 0. The pure atom y/16=.766092602361… attains the lower bound E=[a(y)−p₁]/5. Set α so the k=1/4 error is −E, giving +E and −E at the next two waves. The k=1/8 error is only −.00195736. The solver uses Arb bisection and the tower's alternating Taylor coefficients up to degree 101 with the first omitted term as the absolute tail bound. The lower endpoints in [score.log](score.log) have tick size 10⁻¹². No additional slope term is allowed in X.

## Where the physical pole sits

**Analytical construction and certified waves.** The extremal atom gives D=1/(QX)=1/Q+1/t. Its inverse pole is a propagator contact. For a strictly decaying D, take X=(t+εQ)/(t+Q). Then

    D = 1/Q + [(1−ε)/ε]/(Q+t/ε).

This is the covariance seen by a source coupled to h+√[(1−ε)/ε] H in the Gaussian action [Q h²+(Q+t/ε) H²]/2 for a single physical polarization. Both kinetic terms and residues are positive. A lower bound on the mass of H does not imply the same lower bound on the inverse pole. Taking ε=.05 and t=.734986191336… gives physical mass squared 14.6997238267… and residue 19. With α≈−1.14522445, all four absolute errors stay below .0054. The wave-relative error at k=1 reaches 1.1793%, missing the extra criterion. **Exploratory** adjustment α→α−.003 after this miss reduces all wave-relative errors below .817%.

These fits sacrifice the earlier low-wave Einstein band. If U(1/4)≥.99, then U(1)≥1.40392331, whereas X(1)≤1. At fixed α=0 the gap is at least .60306917. Thus the two-pole rival cannot erase the old failure while preserving the low-wave calibration. It also changes the cut and does not implement the proposed common attenuation or the other tensor polarizations.

## Local source ambiguity

**Analytical counterexample with certified values.** Let a free unit-residue massless mode be read through W(−□) with independent Gaussian white contact of strength 1/4. Its readout covariance and inferred inverse are

    D_obs = W(Q)²/Q + 1/4,     X_obs = 1/[W(Q)²+Q/4].

Take W(0)=1 and W′(0)=−(α+1/4)/2. At each old node Qᵢ set W(Qᵢ)=√[1/U(Qᵢ)−Qᵢ/4]. A polynomial of degree at most five exists by interpolating the residual divided by Q². Every change from 1/Q in D_obs is supported at coincident points because W²−1 is divisible by Q. For separated Euclidean probes the positive massless pole survives unchanged. This is extra detector freedom. It does not provide a spectral law for the inferred inverse, a universally coupled metric, or a new dynamical gravitational action.

At α=0 this readout fits the normalization, slope and all four nodes exactly. **Missed forecast.** At k=.75 the predicted difference was over 1%. The actual wave-relative difference is only .02258%. **Exploratory controls.** Adding 100Q²∏(Q−Qᵢ) to W preserves every calibration while moving that reading from 1.19704 to 3.80729. Repeating the original interpolation at α=−.119146 preserves the old Einstein passes at k=.25,.5 with X=.995076719 and 1.009999966. The k=1 value remains 1.483923179. Calibrating local source terms independently or comparing disjoint-support responses would attack this ambiguity. A new finite set of coincident-source readings alone cannot fix unbounded polynomial freedom.

## Independent check of the shared stress and charge budget

**Certified after seeing the proposed optimum.** [Protocol](allocation.md) · [Exact rational check](allocation.py). I separately checked the [main calculation](../cuts.py) without importing its functions. At Λ=4 use the same five unit-charge rows, species-dependent 0≤f≤1 shared between the two cuts, and stress budget B=8 log(2)/3. For g=6.367164221424,

    ∫ f ρ_J/t ≤ gB + ∫ max(ρ_J/t − gρ_T, 0),

where the integrals include the row sum and ∫ fρ_T≤B. With threshold a and velocity b=√(1−a/t), the sign is that of 10(1−b²)−ag b² for a scalar, or 20(1−b²)(3−b²)−ag b²(5−2b²) for a Dirac field. Both decrease in b² through zero. Bracket each zero in rational ticks of 10⁻¹⁶. For the upper bound use the upper endpoint for charge and lower for subtracted stress. For a feasible lower bound fill each interval to 10⁻¹⁴ below its lower endpoint and check the total stress explicitly.

After changing variables each integral reduces to moments of b^k/(1−b²)^p for p=1,2. Expand through j=65. At endpoint x put z=x². Bound the omitted part above by

    x^(k+1) z^66 [67/(1−z)+z/(1−z)²] / (133+k).

This bounds both series by using coefficients j+1 and the smallest omitted denominator. The optimum lies in [20.86492624993,20.86492624994], or **[.06602445542,.06602445543]** of the requested soft electric coefficient. Direct numerical quadrature in t confirms the bound. Saturating the stress budget with compact support produces a constant term at infinity in the gravitational propagator. Requiring strict decay makes this a supremum approached by slightly reducing the allocation. The argument assumes no independent induced contact in the electric normalization and no increase in the unit charge weights.

Run `bash replay.sh` with the parent dependencies. Statements about continuum spectra and source locality are analytical interpretations outside the Lean kernel. No experimental gravity or electromagnetic data were used.
