# LAW-0084 · Does a returned controller preserve a clock comparison?

[Issue #242](https://github.com/prabhatg/no-time-physics/issues/242) · [Previous study](../LAW-0083/README.md) · [Replay](../../archives/LAW-0084-replay.zip) · [Checksum](../../archives/LAW-0084-replay.sha256) · [Next falsifier](next.md)

**A controller can return all its energy and still change the clock reading.** With unit return fidelity, opposite excursions of the controller gave different signed double-gap fringes. A measurement comparing the two controller histories was sensitive to their relative phase. Another ambiguity remained when a bath stored part of the history.

A new test used one extra encounter with the bath. For a repeatable two-state interaction, all 96 synthetic readings passed the 0.01 acceptance threshold and the largest error was 0.000761. For a fresh independent bath record on the second pass, all 96 were refused. Omitting the independent error check would have accepted every one of those 96 wrong predictions.

![Conditional forecast error against the measured recurrence bound](comparison.svg)

Each dot represents a writer outcome for one device and sign. Positions overlap. The 0.01 lines separate small from large errors and bounds. The sampled events are simulated via aggregate binomial counts. The target is an exact ensemble calculation. No laboratory observations, independent custodian or external review enter this study.

## What the third comparison measures

[Registration](https://github.com/prabhatg/no-time-physics/commit/4ccd0876081b89f543e255ae791230dc643931bf) · [Protocol](recurrence.md) · [Forecasts](locked3.json) · [Direct readings](echo-targets.json) · [Score](echo-score.json)

The two sharp energy ladders from LAW-0082 start at 6 and 3. Each of two unit exchanges reports a ground or excited probe, with respective signs −1 and +1. For signs t,u the three source-loss amplitudes are proportional to (1,t+u,tu). Retaining source parity lets the alternatives differing by two losses interfere. The signed conditional factor q is 1/6 for equal signs and −1/2 otherwise. Each equal-sign outcome occurs with probability 3/8 and each opposite-sign outcome with probability 1/8. The unweighted signal cancels. Multiplication by the recorded sign product before averaging retains one quarter of the overlap. The experiment uses no elapsed time, speed, global tick or scheduler label. It assumes a received probe can enable a later contact.

In the final test the visible directions are aligned. Call the writer output w, the one- and two-encounter comparison states r₁ and r₂, and the double output d. Each includes the inaccessible record. The target is F=q⟨w|d⟩. In calibration, separate conversion comparisons measure c₁=⟨r₁|d⟩ and c₂=⟨r₂|d⟩. They use a double carrier and coherent conversion. They do not read the held-out free double fringe.

A unit-probe pilot selects the real coefficient L near twice Re⟨w|r₁⟩. The prediction and its independent check are

~~~
prediction = q (L c₁ − c₂)
residual   = w − L r₁ + r₂
Pdark      = ||residual||² / (2+|L|)² .
~~~

A three-path combiner measures this probability using only unit paths. The three amplitudes are weighted in proportion to (1,−L,1) after splitting and recombination. This requires setting the weights accurately. For an arbitrary normalized d, Cauchy–Schwarz bounds the prediction error by |q|(2+|L|)√Pdark before measurement noise. The pilot chooses the setting actually tested, so this identity works even when the pilot estimate is imperfect.

For one real two-state rotation M with angle η, M²−2 cos(η) M+I=0. The residual vanishes at the ideal pilot setting. On a fresh second bath, the overlap with the initial state after two passages becomes cos²(η) rather than cos(2η). The residual norm squared at the ideal setting becomes 2 sin²(η). The two signs of an extra angle ν on the double arm have the same one-pass comparison and, with a new record, the same second comparison. Their target amplitudes involve cos(η+ν) and cos(η−ν). That sign information is lost from the allowed comparisons. The extra port detects that the forecast is unsafe. It does not recover the missing sign.

| Second encounter | Accepted | Absolute error range | Bound range |
| --- | ---: | ---: | ---: |
| Same marker | 96/96 | 0.000033–0.000761 | 0.00166–0.00610 |
| Fresh marker | 0/96 | 0.01996–0.22823 | 0.08943–0.57110 |

The test compared 12 angle sets, two signs, two bath policies and four writer outcomes. All 12 replacement pairs agreed on the calibration ports within 2.23 × 10⁻¹⁶ while their smallest conditional split was 0.04006. A dark port does not prove that the same material was used. It tests a specific linear relation between path states. A changed apparatus could obey that relation too.

### Counting precision and resources

Each real or imaginary comparison and dark-port trial used 2²³ successful simulated events. Assume independent signs conditional on the preset successes, independent heralding, a common path convention and no apparatus drift. With the family budget of 4096, the complex port error allowance is ε=√(4 log(2·4096/0.01)/N). Invert the lower-tail binomial Chernoff inequality to get an upper limit P⁺ for the dark probability. The accepted bound is

~~~
|q| [(2+|L|) √P⁺ + (|L|+1) ε] ≤ 0.01 .
~~~

The union bound gives at least 99% simultaneous coverage under the sampling assumptions. This is not a confidence statement about physical validity. The simulated cost is high. Even sharing identical calibration draws across matched alternatives, the third test used 1,409,286,144 successes and 15,099,354,625 failed attempts. It models neither detector dead time nor a time per attempt. The three-path readout and quadrature axes are assumed controls.

## How the first two tests led here

### 1. Why state return fidelity is insufficient

[Registration](https://github.com/prabhatg/no-time-physics/commit/f1fba9e5be6340fc54f309c3900b7ba5b7ce3913) · [Protocol](protocol.md) · [Original forecast](locked.json) · [First score](raw-score.json) · [Corrections](corrections.md) · [Diagnostic score](score.json)

A finite controller loans one excitation to a store and takes it back with amplitude √p exp(iφ). The store may leave a neutral record. The controller selects one of four relative recoil rotations when charged and idles when empty. A full loan and repayment leaves the sharp controller state unchanged as a density matrix. Its phase is measurable only relative to an alternative history. A common initial phase added to all paths canceled. With α=χ=0 the two opposite loan phases split the conditional complex readings by 0.17988–0.53964 at identical fidelity, charge and endpoint comparisons. The same-program bridge can also miss a rotation. Eight of 32 matched opposite-rotation pairs split by more than 0.1 while diagonal comparisons agreed. Cross-program comparisons supply the missing orientation.

LAW-0083 used a common comparison vector. With reuse there are two vectors. For a=⟨w|r⟩, b=⟨r|r′⟩ and c=⟨r′|d⟩ the chained forecast is qabc. Project first through r′. This puts ⟨r|d⟩ within e=√[(1−|b|²)(1−|c|²)] of bc. Its magnitude is at least m=max(0,|bc|−e). Project through r again. A valid radius before shot noise is |q|[|a|e+√((1−|a|²)(1−m²))]. [The estimator](infer.py) includes a conservative finite-sample enlargement.

| Rule | Accepted | Accepted with error above 0.01 |
| --- | ---: | ---: |
| Reuse the old single-vector rule | 200/288 | 152 |
| Chain with measured bridge | 80/288 | 0 |
| Four-program matrix, in model | 224/256 | 0 |
| Same matrix when the double bath differs | 32/32 | 32 |

The first implementation omitted one splitter normalization in the unit bridge. All 72 success-rate checks failed. The original score also applied one split criterion to a wider set than registered. Both failures are preserved. Restoring the splitter changed the simulated cost from 1.319 to 1.628 trillion trials including charge measurements. The table's counts agreed before and after correction. The retrospective sample is not a new holdout.

### 2. A bound for the missing bath component

[Registration](https://github.com/prabhatg/no-time-physics/commit/67cbacdd2c17905c1e831b2c77395e549f324faa) · [Protocol and derivation](projection.md) · [Forecasts](locked2.json) · [Direct outputs](targets.json) · [Score](results.json)

Opposite programs cancel the common spent output. The remaining two orthogonal columns U have squared norm p. Write x=⟨w|U⟩ and z=⟨U|d⟩. For measured charged probability d₀ of the double path, the projected center is q x z / p. A missing component can move it by as much as

~~~
|q| sqrt[(1−||x||²/p)(d₀−||z||²/p)] .
~~~

This requires the writer to be entirely charged and the two columns to be orthogonal with known charge weights. Their implementation is checked directly. Those assumptions are not inferred solely from port counts. The paired bath signs attain opposite edges of the ideal disk. No estimator restricted to those identical observations can guarantee a smaller maximum error for that pair.

| Successes per measured coordinate | Accepted out of 320 | Largest accepted error | Unsafe accepts ignoring the residual |
| --- | ---: | ---: | ---: |
| 2¹⁹ | 0 | — | 16 |
| 2²⁴ | 72 | 0.000650 | 80 |
| 2²⁸ | 120 | 0.001780 | 96 |

The largest sample used 3.629 trillion simulated trials. Increasing precision cannot resolve the exact ambiguity. The first two tests used a separate 99% family budget of 65,536 coordinates per registration. All finite-sample disks covered the exact targets. The ideal sharpness check failed its 10⁻¹⁰ tolerance in 12 rows, four outcomes at three budgets on one zero-displacement fixture. Subtracting nearly equal squared norms and then taking a square root gave a spurious radius up to 5.23 × 10⁻⁹. A [retrospective amplitude check](residual_check.py) agreed within 1.32 × 10⁻¹⁶. The original failures remain in the score.

## Physical limits and verification

The first two apparatuses retain LAW-0083's chosen energy spectrum. At each site two masses of 5 carry momenta P/2±1. Kinetic energy P²/20+1/5 is offset in the internal spectrum. A g-unit carrier takes energy 8g and momentum ±g. A separate excitation resides in the controller or store. The [audit](audit.log) checks 68 shell transitions and mean writer energy deposited of 8. Depletion moves energy to the store. A spare keeps discarded records. No heat law or physical reset cost is derived. The last test restricts propagation to the resonant sector. No velocity, duration, scheduler or common elapsed-time input appears. The orientation, local interaction maps, ordered channels, phase actuator in radians and energy scale are supplied. Interference follows ordinary quantum amplitudes. No universal clock law or value of ℏ is extracted.

The independent distance control recovered squared endpoint span from three supplied unit directions and pairwise cosines in 12 lattice fixtures. Mirror paths had the same Gram matrix and opposite signed areas where nonzero. The metric and unit link are inputs. The observation does not establish emergent distance.

Extract the public replay, enter LAW-0084 and run `bash verify.sh`. Reference versions are Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. Exact byte hashes can be platform sensitive. [Lean](Return.lean) checks 26 finite and scaled integer identities including writer weights, two rational recurrences and the explicit indistinguishable pair. [Z3](return.smt2) checks 12 real-algebra exclusions and three ambiguity controls including the general planar recurrence, fresh-marker residual and denominator error. These checks do not certify the sampling library, the full simulation or any law of nature.

The benchmark and estimators were separately implemented by one author. Complex readings are [real,imaginary]. In the first score the count arrays give rows, accepted, unsafe accepted and outside stated bound. Initial and corrected direct targets are identical. The second test reuses each paired target across budgets. The last test's rows are ordered by angle set, policy, sign and writer bits. The public replay regenerates all settings and samples. No private data or manuscript material enters this study.
