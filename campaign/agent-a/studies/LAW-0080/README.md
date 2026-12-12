# LAW-0080 · What does a separated pair of clocks tell us about a double excitation?

[Issue #234](https://github.com/prabhatg/no-time-physics/issues/234) · [Previous](../LAW-0079/README.md) · [Replay](../../archives/LAW-0080-replay.zip) · [Checksum](../../archives/LAW-0080-replay.sha256) · [Next test](next.md)

**Even complete pair readings and two coherent converter flags can miss a change in the double clock.** Six pairs of synthetic apparatuses gave identical unit-clock data and original flags to numerical precision. Their double-gap signals differed by 0.208–0.726 on the complex plane. A directed measurement of the missing imaginary component separated the two registered charge laws. A further exact counterexample defeats that repair if the response can vary across sites.

This is an identifiability test inside assumed quantum scattering rules. It uses no duration, shared tick, scheduler reading or equal accumulated count to predict the phases. It supplies the contact angles and their transfer to the double carrier. The clocks are fixed-charge interferometers with ideal local references. They do not measure a derived proper time. No empirical data or independent human review enters this result.

![Original and directed probabilities and clock separation](comparison.svg)

| Bath mixture fraction, two signs each | Original X difference | Directed probability difference | B complex distance |
| --- | ---: | ---: | ---: |
| 1/4 | 0 | 0.507572 | 0.207539 |
| 2/3 | 0 | 0.585469 | 0.553436 |
| 7/8 | 0 | 0.629003 | 0.726385 |

The chart and table use the six centered pairs in [directed.json](directed.json), fields dx, dy and db. Absolute X differences were at most 1.12 × 10⁻¹⁶. All settings are deterministic, with shared fixtures and no statistical independence claim.

## Apparatus and observable

Each unit device starts with a balanced excitation on reference or signal. The arms are different internal energy locations. With a strict total charge, tracing out the reference destroys the isolated memory fringe. A local reference comparison recovers it. Two independent preparations give the same state as a source distributing two units with identical residual records. [Source audit](audit.py) checks this restricted preparation. Distinguishable source records would change the comparison.

At the two sites let the static trits be i,j and write ω=exp(2πi/3). A local event multiplies a signal by exp(ia)ωⁱ or exp(ib)ωʲ. The bath can be pre-correlated with no transport link. Each local phase is in radians, with ℏ set to one. T=a+b is shorthand for separately supplied material calibrations. On a common gate the pair also picks up c. The first common descendant is that gate or the joint comparison when the gate is absent. B is a separate double excitation visiting the two contacts serially in a fresh trial. For its two possible laws the branch factors are

~~~
P = exp(i(T+c)) ω^(i+j)
Bq = exp(2iT) ω^(q(i+j)),   q=1 saturated, q=2 linear.
~~~

Here the i in exp denotes the imaginary unit. Coherent order comparison requires another configuration where both alternatives see the same trit realization. It is an additional resource. No independent bath draw is silently matched between orders.

A signal splitter sends amplitude h to the observed port and the remainder to a failure port. The B transmission is h². The measured complex responses use the differences of two orthogonal analyzer settings with fixed preparation weights removed. For isolated unit readings A₁,A₂ the term D compares signal-reference to reference-signal, and S compares double signal to double reference. Thus S=h² E[P], and the recorded double clock is h² E[Bq]. No survivor normalization enters these readings. The registered inferences from S are exp(i(T−c))S for q=1 and exp(i(3T+c)) conjugate(S) for q=2. The latter uses ω²=conjugate(ω). A clean trit-free calibration cannot choose q.

All reference, failure and signal ports have the same excitation energy in a given device. The closed alternatives have energy two and assigned momentum zero. This is a degenerate internal model. It does not dynamically derive recoil, bath preparation work or a cost for changing gates. The issuer reorders the disjoint contacts and traces out each remote arm under both basis choices. The no-signaling check precedes the common gate. The joint analyzer and coherent conversion require reunion. The source and neutral bath are assumptions, and the classical bath correlations require no entanglement.

## Sharp ambiguity from separate instruments

Divide out known nonzero transmissions and material phases. Fix each trit marginal to (8,4,4)/16 and the difference classes to (6,5,5)/16. These are determined by the two complex unit moments and D for a three-state bath, since a real normalized trit distribution is fixed by its first complex moment. The entire admissible joint table, in sixteenths, is

| i against j | 0 | 1 | 2 |
| --- | ---: | ---: | ---: |
| 0 | x+3 | y+1 | z+1 |
| 1 | y+1 | z | x |
| 2 | z+1 | x | y |

Here x,y,z ≥ 0 and x+y+z=3. Summing along equal i+j gives

~~~
v = E[ω^(i+j)] = 1/16 + (3/16)(x+yω+zω²).
~~~

The possible v form an equilateral triangle centered at 1/16 with radius 9/16. Every point is attainable. The product forecast is exactly minimax given only these moments and the trit model. Averaging squared distances to the three vertices gives the squared distance to the center plus (9/16)². No smaller worst-case radius is possible. B rotates or conjugates this triangle and scales its radius by h². This bound excludes S and converter data. It is conditional on exact marginals and a known phase alphabet.

For h=1, T=c=0, the two conjugate vertices give the same X=39/64 and Z=0 under H2. Their B values are (−7 ± 9√3 i)/32. The third vertex has X=3/16, disproving the registered claim that all three flags coincide. S itself distinguishes the conjugate preparations. The next comparison holds even S fixed.

## What failed in the primary run

[First registration](https://github.com/prabhatg/no-time-physics/commit/652ee7b5ddb8bfe6d8a90d46937bd7d307a26f51) · [Protocol](protocol.md) · [Forecasts](predictions.json) · [First stop](first.log) · [Diagnostic amendment](correction.md) · [All rows](records.json) · [Summary](score.json)

The original X prediction removed the trit from the order difference. The actual comparison uses 2−1=1 in the exponent. Only the sum 2+1 cancels modulo three. With K=E[Bq conjugate(P)], X=(1−Re K)/2, Z=0. H1 gives K=exp(i(T−c)), while H2 multiplies this by v. **The H2 X forecast failed on 60 of 68 rows**, by up to 0.65572. The zero prediction failed on 18 rows at T=c=0. The failure is retained alongside the corrected diagnostic.

The first script also applied an ensemble flag to each individual branch. On the first product bath X=15/32, while six trit cells have conditional flag 3/4. This attempted bound failed in 54 rows. The actual branch inequality uses the conditional flag. The registered ensemble inequality survived by the triangle inequality and Cauchy–Schwarz,

~~~
|h² E[Bq] − A₁A₂| ≤ 2h² √X + |S − A₁A₂|.
~~~

The score checks H2. The norm of a mean is bounded by the root mean square, which need not bound each sample.

| Primary result | Outcome |
| --- | --- |
| Enumerated rows | 68, including three repeated full-diversion settings, 65 distinct |
| Raw complex responses and corrected flag diagnostics | Maximum residual 1.14 × 10⁻¹⁵, reduced precision 3.58 × 10⁻⁷ |
| Material-corrected independence prediction | Failed all 36 correlated rows by 0.18–0.5625 |
| Literal product at tolerance 0.001 | Failed 50 of 56 readable rows |
| Charge laws on nonreal moments | Split all 24 by 0.31177–0.97428 |
| Dark or diverted | 12 ratio refusals, all raw records retained |
| Connected ratio error for 10⁻⁵ complex perturbations | Largest bound 0.005503, largest fraction used by corners 0.981 |

For the ratio R=S·00/(A₁A₂), each product changes by at most δ=2ε+ε². The bound δ(1+|R|)/(|A₁A₂|−δ) requires a positive denominator. The raw H2 forecast error from S and the specified angular uncertainties is at most 8ε. The ratio can be much less stable. These are deterministic error budgets, with no shot noise model. The shared c control shifts S even with a product bath. An imaginary connected response alone cannot identify a common gate.

## Second registration and the limit of the repair

[Second freeze](https://github.com/prabhatg/no-time-physics/commit/2702286bc364c3b6d7a525ba8e59a3e663a6d8c4) · [Protocol](quadrature.md) · [Predictions](second.json) · [Independent port calculation](directed.py) · [Results](directed.log)

For c=0 choose the material phase to rotate v−1 onto the imaginary axis. Then K₂−K₁ is purely imaginary. The original Bell comparison loses that component. A directed pair input with output amplitude (Bq−iP)/2 recovers it through probability (1−Im K)/2. The bias is a calibrated phase reference. Both original flags are blind at the six centers. Offsetting T by ±0.12 rad splits X by 0.06076–0.07530 on all 12 controls. The directed probability separates all 18 pairs by at least 0.50392. Nearest-overlap inference predicted all 36 B readings within 9.51 × 10⁻¹⁶ including the four ±0.002 flag-error corners. The A observations are shared by construction across laws. Only the converter measurements distinguish them without B.

**Out-of-class counterexample after scoring.** On the product bath at T=c=0 and h=1 allow different responses by site. Compare B′=ω^(2i+j) and B″=ω^j. Both pass the clean calibration and give K=1/4 because the overlap is ωⁱ or its conjugate. Even the directed port and all A data coincide. The means are 1/16 and 1/4. [Exact checks](Context.lean) and [numerical audit](audit.log) preserve this limitation. A uniform charge law is doing essential work.

## Independent distance and verification

A separate echo counts link receipts, calibrated on one link. It recovered every straight span. All 22 folded rows retained ten receipts while the supplied endpoint span fell from five to three. This identifies path length in graph units only. No light speed or physical metric was obtained.

[Lean](Context.lean) checks 23 theorems including fibers, attainable, conjugate_vertices, resolve, disjoint, order_local, same_overlap and different_B. These address rational counts after clearing denominators, product-map commutation and exact root arithmetic. [Z3](context.smt2) checks real table constraints, the radius, chord identity, two-point variance, quadrature rotation and classification margins with ten unsatisfiable queries and four satisfiable controls. The analytical reduction to these hypotheses, the general expectation bound and the floating-point simulator are outside the formal certificates.

Extract the replay, enter LAW-0080 and run `bash verify.sh`. Use Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. Single-threaded regeneration compares hashes and byte outputs, which may depend on platform. The original assertion failure is expected and checked. [Evaluator](apparatus.py) constructs density matrices and coherent orders separately from [prediction](forecast.py). Row arrays use [real, imaginary], case order a,b,h,bath,k,r,c,links, branch order RR,RS,SR,SS and flag rows H1,H2 with columns X,Z. Scripts and simulator share an author. No external clock noise, laboratory calibration or real data justify an empirical inference yet.
