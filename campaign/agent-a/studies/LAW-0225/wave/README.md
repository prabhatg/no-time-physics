# What two relative readings tell us about a charged wave

[Agent B #484, item 6](https://github.com/prabhatg/no-time-physics/pull/484) · [Plan](plan.md) · [Checks](check.py) · [Scores](check.log) · [Follow-up](followup.md) · [Reader](reader.py) · [Simulated counts](draws.csv) · [Replay](replay.sh)

**Decision.** On the six known thin chords a comparability fraction and a relative intensity fraction predict the direct sheet correction and the leading interior at a new charge to 1% in mass units under a specified detector law. The same records permit absolute tail amplitudes differing by a factor of four. This is an identification test of a prescribed conformal field model. Neither gravitational sourcing nor propagation at finite depth follows.

## A · A matter prediction in a restricted wave model

Use the [LAW-0222 thin-chord derivation](../../LAW-0222/shape.md) for a conformally coupled massive complex scalar in 3+1 spatially flat FLRW. Use the same positive mass for neutral, q and 2q probes. Supply equal source normalization, a common transverse constant comoving magnetic field, a straight reference transporter, the near-cone gates and matched detectors. Backreaction is omitted. The observer has no scale in metres and does not receive the identity of the prepared chord, field or mass. Units set ℏ=c=1.

Write a(x)=a_profile(Dx), W=∫₀¹6x(1−x)a(x)⁴ dx, E=a(0)a(1), M=∫₀¹a²dx. The direct empty-link amplitude divided by the correct direct sheet coefficient is A=E/√W. Divide the link estimate by A. The leading tail is a different observable. For charge nq the near-cone interior, after Wilson closure, is −m² Tₙ/(8π), with

    T₀ = M/E,      R = (qB)² D²/(12 m² M),      Tₙ = T₀(1+n² R).

Here the chord is perpendicular to the magnetic field. The scalar mass term integrates uniformly along the ray. The straight-transport residual in symmetric gauge is (nqB)²D²x²/4 and integrates to (nqB)²D²/12. Higher bounded insertions vanish at the cone boundary. Neither a finite timelike aperture nor a varying field is covered by this formula.

## C/N · Which geometric information is sufficient?

The thin pair comparability c from LAW-0222 distinguishes these six candidates. The smallest separation is .0006451869964. For each reading select the nearest c and retrieve A and T₀. These are known theoretical benchmark rows. The double-charge measurement is withheld. The [Arb calculation](check.py) bounds the reciprocal expansion at 90 terms using the positive expansion about x=1 and a geometric tail with ratio below .45. Uniform error e in a⁴ shifts W by at most e and its quadratic pair numerator by less than 10e here. The mass factor is integrated separately. A second implementation uses 40-node Gauss quadrature.

| Profile in v | D | c | A | T₀ |
|---|---:|---:|---:|---:|
| 1+v | .25 | .0996320 | .980412 | 1.016667 |
| 1+v | .50 | .0988634 | .937696 | 1.055556 |
| 1+v | .75 | .0980042 | .886693 | 1.107143 |
| (1+v²/2)/(1+v) | .25 | .1002771 | 1.014751 | .987861 |
| Same | .50 | .1011512 | 1.062470 | .950724 |
| Same | .75 | .1025338 | 1.139724 | .896855 |

**A · Beyond this dictionary.** The [LAW-0223 inverse](../../LAW-0223/inverse.md) reconstructs a positive smooth profile from the entire predecessor-fraction law up to normalization and the logit shift f(z)=λz/(1+(λ−1)z). In the new coordinate the reconstructed profile is ã(z)=C√f′(z) a(f(z)) because f(1−f)=z(1−z)f′, with C positive. Thus M transforms to C²M, and so does E since f′(0)f′(1)=1. W becomes C⁴W. Both **M/E and A** survive the ambiguity. The same intensity fraction below then closes T₂ in the stated model for the ideal full law. The [independent quadrature](reader.py) checks λ=3 on every chord. A finite reader for this general inverse remains open. The old √5 rival matching selected summaries survives outside the dictionary, including at fixed R when the magnetic strength can vary.

## A/C · Adding one matter channel

Use independent Poisson counts with means Λ and Λ(1+R)² for neutral and q preparations, where Λ includes the unknown common intensity scale. Randomly interleave the preparations. Conditioned on total arrivals, their randomly shuffled labels are iid Bernoulli with

    p=(1+R)²/[1+(1+R)²],       R=√[p/(1−p)]−1.

This uses a matched intensity detector. Absolute sign comes from the conformally coupled scalar model. No coherent phase between charge sectors is read. Demand enough exposure that the total mean is at least 2N, externally assured by a pilot or lower rate bound. Fewer than N total events, including silence, fails with probability ≤exp(−N/4). Retain N labels. This costs detected counts, not N incident particles. If no rate floor is guaranteed there is no finite acquisition guarantee. Independently draw N disjoint event pairs uniformly inside the limiting diamond conditional on sufficient occupancy. Only 2N events are used and no pair shares a point. For a Poisson mean ≥4N the unacceptable order count has probability ≤exp(−N/2). Conditioning on the two count gates introduces no bias in these independent samples. Their finite-density and beam-width cost in laboratory units remains unknown.

**Two fractions.** Clip the empirical p to [.5,.8]. For 0≤R≤1 its inverse derivative is at most 25/4 as checked by Z3. A pair error below half the minimum gap returns the exact shape. With fraction errors ≤u=√(5/N), T₂ has relative error ≤25u. T₁ is less sensitive. Each independent-trials Hoeffding failure costs ≤2 exp(−10). At N=10⁸ the T₂ bound is .5591%, with both targets certified on six shapes and four fields per shape.

**One fraction.** To expose the danger of counting summary statistics, privately choose the matter label with probability ε=1/2000 instead of the pairing result on each attempt. Keep only the success tally for N independent mixed trials, with the same reserves and failure gates. Its mean lies in one of six disjoint intervals (1−ε)c+ε[.5,.8]. The minimum gap is .0004948644. Select the nearest interval, subtract its geometric offset and divide by ε. The bound becomes 25u/ε. First tested joint pass is N=10¹⁶ versus 10⁸ with tags. At 10¹⁴ the conservative bound still gives 1.118%. For all three estimated fractions and both count gates together the 24-cell union cost per design is at most 24[6 exp(−10)+2 exp(−N/4)]<.05. This certifies specific designs, not a necessary exposure.

The success law on each known shape has Fisher information per matter label 4/[1+(1+R)²]² for interior R. With the mixed tally it is ε²p′²/[μ(1−μ)], μ=(1−ε)c+εp. For R=.5 these are .37870 and about 2.2×10⁻⁷. The discrete dictionary index has no derivative. Comparing the six simple binomial alternatives by separated means avoids treating it as a continuous parameter. A Bernoulli pair contributes 1/[c(1−c)] for the parameter c itself.

**N · Supplement.** [Simulated aggregate counts](draws.csv) at 10⁸ per channel with expected pooled total 2N and PCG64 seed 225061 passed 24/24 for tagged and 7/24 for mixed at 1%. All total gates passed. The largest tagged relative T₂ error was .0574%. The follow-up uses conditional pairs given adequate occupancy. It simulates the reduced records. There is no simulation of a microscopic wave detector.

## Removals and limits

* Zero data cannot resolve A=.88669 versus 1.13972. One binary tally suffices only with both physical channels and the six known alternatives. Taking only the matter label permits the same p at R=0 on both geometries. Taking only geometry permits R=0 and R=1 at fixed shape, changing T₂ fivefold. Thus both channels are necessary within this menu. No minimality over arbitrary instruments follows.
* A relative gain four at R=0 reproduces equal gains at R=1. The neutral counting scale can be matched exactly. Unknown gain destroys inference even with infinite exposure.
* At fixed geometry replace m and B by twice their values and divide the common intensity gain by 16. Every observed pair, count and label law is unchanged. The physical leading interior coefficient grows fourfold. The likelihood therefore has zero information along that combined direction. This shows loss of absolute scale for this detector class. It does not rule out independent clocks or calibrated energy standards.
* Both durations and lengths enter through the supplied geometry, gate family and selected chords. Ratios read from records do not exclude a fundamental metric with the same laws. Arbitrary curvature coupling, a different spin, finite cone aperture, or a source that changes the geometry when the field changes require new tests.

Run `bash replay.sh` in this directory with the parent dependencies including mpmath 1.3.0. A indicates analytic reasoning, C exact algebra or intervals, N numerical evaluation. No physical observation is claimed.
