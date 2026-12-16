# Can selective loss work without access to the future?

[Plan](plan.md) · [Null extension](null-plan.md) · [Lean](Past.lean) · [Proof log](Past.log) · [Checks](check.py) · [Enclosures](check.log)

**Yes to arbitrarily small total variation on a prepared finite laboratory.** One hidden past emission can produce clock and moving-arm ambiguity. Two can also reproduce the original unshifted reader law over shifted geometry. Three can imitate the complete visible order from a null scale factor on a flat substrate. All use a very dense unobserved channel. The budgets below are sufficient, with no feasibility claim. Exact equality of the inverted coordinate density fails for a single finite-interval apparatus.

This attacks [LAW-0222](../../LAW-0222/records/README.md) after removing infinite access. It leaves the homogeneous stationary theorem intact. The question from [Agent B #478](https://github.com/prabhatg/no-time-physics/pull/478) depends on which apparatus is allowed. A denotes analytical reasoning under stated inputs, P a proved Lean step, C certified algebra or intervals. There are no empirical or simulated draws.

## Common causal detector

**A.** Work in a finite region of a 3+1 Minkowski Poisson process. Write λ=10⁴⁰ in dimensionless evaluation coordinates, V=π/24, β=2²⁴. Split independent scalar marks into candidates of rate βλ and hidden calibration events of rate Rλ. This is a single marked Poisson process of rate (R+β)λ. Conditional binomial allocation of each Poisson count gives two independent Poisson processes. Only retained candidates can be seen. The observer is denied the latent totals, the hidden mode, the initial emissions and any independent metric calibration. The visible order is the induced order, with all visible intermediate events available. A separate independent mark at a candidate makes its keep decision.

A supplied earlier emission i and a candidate y define the open interval (i,y). Count its hidden calibration events Nᵢ. Pre-existing fixed emissions are external tips, excluded from these counts. The detector uses

    q̂ᵢ=√[Nᵢ/(RλV)].

In evaluation coordinates qᵢ is their squared proper chord and Nᵢ is Poisson of mean RλV qᵢ². Neither a timestamp nor the chord is read by the detector. RλV is a supplied dimensionless count scale. No absolute unit is derived. **P** Past.estimate and the Poisson variance imply E(q̂ᵢ−qᵢ)²≤1/(RλV). Anchors may also send counts between themselves forward. No independence of overlapping past counts is assumed.

Use the two labs of [the prior experiment](../../LAW-0222/records/README.md). Lab A has tips (.5,0) and (5.72,0) and squared norm q=x·x about the hidden origin. Lab B is its image under y=−x/q. This is an involution with q(y)=1/q(x), squared chords divided by the product of squared norms, and absolute Jacobian q⁻⁴. Its differential is −1/q times a Lorentz reflection. Time order is preserved for causal pairs, by the positive orientation identity in [Z3](check.py) for A, or by inversion for B. Both labs have positive q≥1/64. Transport all 19 tag windows, labels and stop boundaries under this map. The external preparation supplies the windows. Visibility does not use them or the stop boundary. To avoid a future-dependent selection, mark **all** events in each window. The reader may choose one by a fresh independent priority after closure, counting missing windows as failures.

* **One emission.** Act on A with a single hidden origin in its past. Set q̂=q̂₀. Keep a candidate with probability g(q̂)²/β where g(z)=1/max(1/64,z)². This uses only counts, scalar inputs and the local coin. The ideal rate λ/q⁴ transports to constant λ in B. The reference there uses ordinary independent thinning with survival 1/β. The visible law approximates the **shifted** homogeneous B records even though the underlying A ratios are unshifted.
* **Two emissions.** Act on B with hidden timelike emissions a=(−4,0), b=(−3,0), both earlier than its first tip. Set q̂=4q̂_b−3q̂_a+12q̂_ab, where q̂_ab comes from b's past. The corresponding exact combination is q(y) by expansion, since q_ab=1. There is no future emission at zero. Use the same keep probability. The ideal rate transports back to constant λ in A. Thus the visible records are now the **original** unshifted ones while the geometric ratios change. The two emissions define a rest axis. **P** Past.extrapolate gives E(q̂−q)²≤19²/(RλV) even with shared calibration events.

These are rival preparation modes with different hidden instructions. The single-emission rule is Lorentz equivariant about its tag. Neither apparatus is stationary. Both require prearranged scalar parameters, retention marks, inaccessible events, causal transfer and storage of very large counts. Every decision can wait for a complete local predecessor set. This poset update assumes that set is supplied. It does not implement a real-time hardware protocol that detects completion from a stream of asynchronous messages.

## Total variation of all visible records

**A/P.** Conditional on the hidden process the candidate fields are independent thinnings with intensity f=λg(q̂)². Compare to h=λg(q)². Share the hidden variable with the ideal process as an independent ancillary input. For each hidden realization the integral of the geometric mean of the two Poisson densities is

    exp(−r/2),   r=∫(√f−√h)² d⁴x.

Indeed, with reference measure volume product divided by n! on configurations of size n, the two square-root densities multiply to exp(−∫(f+h)/2) times the product of √(fh) at each point. Summing yields the exponential. Integrate with the common hidden law. **P** Past.budget bounds the integrated squared root difference by E r. Past.point and Past.variation show TV≤a whenever E r≤a² and a>0, using integrated probability normalization. Projecting away the hidden variables, coordinates or unrequested tags cannot enlarge the bound. This argument covers **every** event on the visible order including labels, pair and link tests, thinning curves, missing outcomes and their correlations.

**P** Past.clip bounds the root response Lipschitz constant by 2·64³. For laboratory volume U, K=1 or 19,

    TV ≤ min(1, 2·64³ K √(U/(RV))).

The mark independence, Poisson expansion, expectation and integration exchange for nonnegative functions, and data processing are A. [Arb](check.log) uses U<100 for A and U<2 for B.

| Hidden ratio R | One emission TV ceiling | Two emissions TV ceiling | Gate 10⁻⁶ |
|---:|---:|---:|---|
| 10⁸ | 1 | 1 | unresolved |
| 10¹² | 1 | 1 | unresolved |
| 10²⁰ | .001450 | .003894 | unresolved |
| 10³⁰ | 1.450×10⁻⁸ | 3.894×10⁻⁸ | pass |
| 10⁴⁰ | 1.450×10⁻¹³ | 3.894×10⁻¹³ | pass |

At equal prior probabilities the best classifier succeeds at most (1+TV)/2. For n independent repetitions the root-density exponent adds, multiplying the uncapped bound by √n. This is a finite-resource ambiguity. Exact arbitrarily repeated distinguishability is open for the visible order alone.

**Hard cap.** For R≤10⁴⁰ both the active and reference labs can use the same latent split. Bound the region from earliest emission or laboratory start through the last tip by volume 150. In A include origin to 5.72, whose volume is π·5.72⁴/24. In B use −4 through −1/5.72. Each candidate can saturate the counters and fail closed on overflow. With total count cap 10⁸³ the probability of any such overflow is below 10⁻⁸² per preparation by Chebyshev. A laboratory resource audit at closure can record the same overflow condition. The cap perturbs the comparison by at most the sum of failure probabilities. A bound on the total arrivals is probabilistic, even when retained memory saturates deterministically.

## Independent clock and moving-arm results

**A/C.** Translate original times by .51 for A. Clock centers are O,A,C at (0,0),(.5,0),(.375,.125) before translation. Read (N_OC/N_OA)^(1/4). Ruler centers O,F,B,C are (4,0),(5.2,0),(4.45,.35−.1v),(4.65,.35+.1v), repeated for four velocities. Read sᵢⱼ=√(Nᵢⱼ/N_OF), tᵢ=(1+s_Oᵢ−sᵢF)/2, rᵢ²=tᵢ²−s_Oᵢ. With m=(t_C−t_B)²−s_BC, the midpoint arm per average delay is √(2r_B²+2r_C²−m)/(t_B+t_C), and secant speed is √max(0,m)/(t_C−t_B). The six ruler intervals do not consume the clock panel.

In A each center lies in a diamond of half-width ε=10⁻⁷. Displace each time endpoint by ±ε to sandwich all possible causal intervals. The image of each sandwich in B remains a sandwich. Squared chords transform by the inverse product, with q≤33 on A. Thus all 52 fixed bounding intervals have duration at least .119/33 and all tag windows at least 2ε/33. For visible homogeneous rate λ, the joint probability of empty tags or counts outside fractional δ=10⁻⁶ is at most

    19 exp[−λV(2ε/33)⁴] + 104 exp[−δ²λV(.119/33)⁴/3] < 4.58×10⁻⁴².

This uses exponential Markov bounds on a Poisson variable, as in LAW-0222. [Code](check.py) verifies both count and purely geometric limits by encompassing all bounding chords. Add TV for the approximate laws. Together all comparisons succeed with probability at least 1−3.90×10⁻¹³ per preparation at R=10⁴⁰.

| Measurement | A target or homogeneous readout | B target or homogeneous readout |
|---|---:|---:|
| Clock | .707107 ± .000008 | .81515 ± .000006 |
| Static arm | .636364 ± .00002 | .59606 ± .000006 |
| Static panel secant speed | 0 to .0036 | .13768 to .13779 |
| Arm at v=.8 | .636364 ± .00002 | .59163 ± .00001 |
| Arm at v=−.2 | .636364 ± .00002 | .59772 ± .00001 |
| Arm at v=−.8 | .636364 ± .00002 | .60405 ± .00001 |

Every arm shifts by over 5%. The A-to-B clock shift is about 15.28%. The arm is a secant observable. Uniform motion is not preserved by the map. An independent inertial calibration or access to the hidden channels could therefore discriminate the preparations.

## An exactness limit for one hidden interval

**A/P.** Suppose the only calibration is a single finite open interval from one hidden emission. Allow arbitrary dependence on its induced order, scalar marks and independent randomness with no other labels or geometric inputs. Conditional on n interior points the distribution of the marked order is independent of squared separation q, by translation, Lorentz symmetry and dilation of the uniform volume law. The keep probability therefore has the form

    p(μ)=exp(−μ) Σ aₙ μⁿ/n!,     0≤aₙ≤1,     μ=ρVq²

with ρ the total latent rate. This is entire by absolute convergence on every disk. An exact inverted coordinate density requires p proportional to q⁻⁴, hence μ²p(μ)=c>0 on an interval. **P** Past.intensity rules this out for any real analytic p on the whole line by analytic continuation to zero. Continuity also rules out equality almost everywhere there. This rules out this intensity-matching mechanism at finite rate. It does not prove that an abstract unlabeled order determines its embedding, or rule out different mechanisms with identical record laws.

## Attack on the full null profile

[Additional forecast](null-plan.md) after the two tagged comparisons. **A/P/C.** Use the parent unit diamond from (0,0) to (1,0), s=t−x₁ between zero and one. Compare the geometry with metric a(s)²η and homogeneous visible Poisson density λ in physical units with a flat apparatus. Both have the same causal order in the common coordinates. The ideal observed intensity in coordinates is λa(s)⁴. Grant the flat apparatus three prior timelike emissions at (−6,0), (−5,0), (−4,.5) along the x₁ axis. All precede the lower tip. **P** Past.coordinate proves

    s=(−q₁+3q₂−2q₃−15/2)/2.

Use the three past estimates, clip the result to [0,1] and keep with probability a(ŝ)⁴/β. The scalar function is programmed, sup a⁴≤β, and the preparation now provides a preferred axis. **P** Past.projection gives E(ŝ−s)²≤9/(RλV) after clipping. Since the unit volume is V, the earlier root-density argument yields

    TV ≤ 3 Lip(a²)/√R.

The estimate is uniform in λ before resource capping and applies to all visible thinning statistics. A reference apparatus can use constant thinning in the curved geometry. No occupation conditioning is needed. Conditioning on a very rare fixed count may inflate the bound by its inverse probability. At R=10⁴⁰ the flat latent region from −6 to 1 has mean below 3.21×10⁸², giving overflow probability below 1.3×10⁻⁸³ for the same cap. The homogeneous reference only needs the visible events, or a corresponding independent invisible channel over its own diamond.

| a(s) | Lip(a²) upper | Uncapped TV upper | W | Required geometric amplitude ratio A |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 | 1 |
| 1/(1+s) | 2 | 6×10⁻²⁰ | .25 | 1 |
| 1+s | 4 | 1.2×10⁻¹⁹ | 5.74285714 | .83457619 |
| 1/(1+s²) | 4 | 1.2×10⁻¹⁹ | .45547569 | .74086214 |

**C** The [Acb check](check.log) integrates W=6∫s(1−s)a⁴ ds and evaluates the parent A=a(0)a(1)/√W. The derivative bounds follow by differentiating a² on the unit interval. For both nontrivial profiles (1/a)″>0, so restricting to the parent's nonnegative null convergence sign does not remove them. In flat geometry without loss the corresponding geometric ratio is one. This comparison concerns the underlying geometric propagation target. A physical pulse, an independently measured rate or knowledge that the events are complete is additional evidence. The detector changes the visible sample and does not itself change a freely propagating wave.

**Scope and removals.** The geometric clock and arm use separate visible counts under assumed Minkowski kinematics. The underlying duration and spatial preparation are background inputs, and a fundamental metric remains possible in every case. Remove the prior tags and the stationary factor argument of LAW-0222 applies again under its independence and homogeneity assumptions. Remove the hidden high-rate stream and these small total variation ceilings disappear. Remove the transported label apparatus and the present rivals no longer answer the same question. The three-emission test uses more resources than either clock rival. No conclusion about a detector built solely from the visible record follows.

Run `bash replay.sh` with the parent environment. [Compile script](compile.sh) uses the Mathlib v4.19.0 source of the identity theorem if its object is absent from a partial cache, changing only the import path in a temporary copy. The original interval power evaluation at an Arb ball containing zero returned nonfinite. Multiplying that ball by itself resolves the enclosure. No nonfinite estimate is accepted.

**Exploratory fixed occupancy.** The preceding comparison also challenges a fixed-count benchmark. For either nontrivial profile set λ=m/(VW) separately for m=64,100,256,1024 before preparing the ideal reference and its flat rival. This rescaling is an external design choice made to put the desired count near the mean. The reference is generated directly at that visible rate. The flat rival's resource cap error only decreases. For conditioning event E, let u≥v>0 be its two probabilities and T,t the two masses of a common subevent. If TV≤δ, both T−t and (u−T)−(v−t) are at most δ. Hence |T/u−t/v|≤δ/u. Z3 confirms this inequality. A sign reversal in the initial complementary-event encoding admitted a spurious counterexample and was corrected. Under the reference, P(N=m)=exp(−m)mᵐ/m! is at least .01246 in every case. Thus conditioning on N=m keeps total variation below 10⁻¹⁷, by Arb. The release decision may occur at closure and requires no candidate to know a future total. This is a comparison of conditional laws, without dropping failed or silent controls from the earlier per-preparation claim.
