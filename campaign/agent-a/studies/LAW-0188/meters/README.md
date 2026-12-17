# Can the same orders time and range two probes?

**A volume clock works for the longer interval. The single-scale chain clock fails. A smallest enclosing diamond can overestimate distance even with infinitely many events.** Counts identify a dimension well in this preparation, yet a good dimension estimate does little for the enclosing ruler.

[Design](design.md) · [Shared scores](scores.log) · [Finite-count follow-up](follow.md) · [Population calculations](theory.log) · [Readers](meters.py) · [Scoring](score.py)

## What the reader sees

Use all 72 fixed-count orders from [shared.py](../shared.py). The outer tips are separated by T=2. Center coordinates at t=0 for the geometry below. The scorer uses the embedding for preparing and judging the marks. The reader sees shuffled incidence, the two reference tips and the marked vertices or their incidence to all events. The main gauge field is unused. No drive, field speed or proper duration for the test probes enters the reader. Identifying and pooling the entire interval is a substantial operational assumption. No material device or signal collection time is derived.

Train one scalar clock factor per dimension and size on histories 0–3 and test on 4–11. Test both kinds of intervals at rapidities 0 and log 2. Each boost changes the marked interval **inside the same cloud**, keeping the reference tips fixed. In units of T the two time marks are ±x(cosh η,sinh η)/2 and the space marks are ±x(sinh η,cosh η)/2. We use x=.45 and .25. The moving time test at fixed lab span .45 also uses x=.36. The held-out primary requirement is 90% returns and at most 10% relative RMS. Always retain zero readings and exterior fallbacks. Pairs in one history are dependent. With eight held-out histories, these are descriptive results.

## Time

H is the largest number of interior events on a chain. In a topological sort, propagate h=1+max h(predecessor) starting at one. Report the maximum or zero on an empty region. Divide by the mean full-interval H in training. Also test H+1 divided by the corresponding link-count mean, and H divided by the same history's full H. The volume comparator reads V=(K/n)^(1/d) from the K interior events and n total events. All report a fraction of T. No physical conversion to seconds has been determined.

| Dimension and n | H RMS rest / moving | V RMS rest / moving |
|---|---|---|
| 2, 128 | 14.61 / 15.48% | 8.67 / 8.23% |
| 2, 256 | 13.79 / 12.62% | 5.57 / 4.45% |
| 2, 512 | 15.72 / 13.70% | 4.28 / 4.00% |
| 4, 128 | 38.16 / 42.92% | 15.70 / 9.33% |
| 4, 256 | 34.18 / 46.10% | 6.70 / 8.25% |
| 4, 512 | 30.98 / 30.98% | 3.43 / 4.30% |

These are relative errors at x=.45. In four dimensions at 512, mean H readings are .32857 at both rapidities. The paired difference is 0 ± .02160 in T units. At fixed lab span, the moving-minus-rest difference is −.08571 ± .02857 against −.09. Standard errors use paired test histories with calibration fixed. The H+1 variant improves to 17.98% RMS at both rapidities, still missing the target. Using the same full-history H gives 29.68 / 27.81%. Agreement between frames is consistent with a large common error.

### Why a boost check can succeed with a poor clock

The prepared time diamonds fit inside the outer one. By uniformity and Lorentz invariance of the volume element, K is binomial with parameters n and p=x^d. Conditional on K, the induced interior order has the same law after a translation, boost and dilation to the reference diamond. Any statistic of this interior order has the same population distribution at the two rapidities. These are marginal laws. The two intervals overlap in the paired experiment. Conditioning further on the whole outer order or dividing by its realized height need not preserve this argument.

For a statistic of the induced interior alone, K contains all the x information under that preparation. In particular the conditional law of H given K cannot supply another independent observation of x. The relative standard deviation bound for an estimator locally unbiased in value **and derivative** at x is √[(1−p)/(np)]/d from the binomial score. This is the CR column. Global unbiasedness is impossible at finite n for this observation alone when d>1, since the expectation of any finite-valued statistic is a polynomial in p while x=p^(1/d). The V estimator has a concavity bias. Its [population RMS](theory.py) uses the full binomial sum of ((k/n)^(1/d)/x−1)².

At n=512 and x=.45, population V RMS is 4.39% in d=2 and 5.48% in d=4. At .25 the four-dimensional empty probability is 13.48% and RMS is 38.88%. Thus a successful longer-interval clock cannot be extended unchanged to the shorter probes. H, H+1 and V do not select a frequency standard independent of density and preparation.

## Dimension before distance

Let q be the number of comparable unordered pairs divided by k(k−1)/2 in an interval of k events. In a homogeneous flat diamond, radial null coordinates u=(t−r)/T and v=(t+r)/T measured from its bottom have joint density proportional to (v−u)^(d−2) on 0≤u≤v≤1. A point's past fraction is (uv)^(d/2). Double its expectation and substitute u=vz to get the Myrheim–Meyer formula

$$
E[q]=(d-1)B(1+d/2,d-1)=\frac d2 B(d/2,d)=\int_0^1 (1-z^{2/d})^{d-1}\,dz .
$$

The last integral decreases strictly for d≥1, giving 1/2 in dimension 2 and 1/10 in dimension 4. Use the unique inverse on [1,64], a sufficient range for positive observed q here. Report unknown for k<2 or q=0. The population relation applies to unselected homogeneous diamonds. A minimum selected on the observed order can have a different conditional law.

| n | d=2 mean / relative RMS | d=4 mean / relative RMS |
|---|---|---|
| 128 | 1.9774 / 3.28% | 4.0359 / 7.70% |
| 256 | 1.9762 / 2.69% | 3.9691 / 2.90% |
| 512 | 1.9894 / 2.02% | 3.9943 / 3.36% |

These are whole-order results. MM estimates dimension, with no independent length scale. For a length test use its reciprocal as the exponent in V. At .45 and n=512 the four-dimensional clock then gives 3.99 / 4.90% RMS. The same change barely affects the moving enclosing ruler.

## Distance

For incomparable X,Y, take all ordered pairs of endpoints P,Q with P preceding both marks and Q following both. Permit the two reference tips and report how often both endpoints could be internal. Among these candidates choose the smallest open count K, breaking ties by the lexicographically first unordered endpoint labels. Test V with supplied d, Vmm with whole-order MM, and Vloc with selected-interior MM when available. For exterior probe marks count only the original cloud. For two random existing marks both are interior events. A separate chain ruler minimizes H over the candidates. That ruler borrows the clock calibration. The count ruler uses the assumed interval-volume law and the outer count.

Two embedding oracles separate errors. The first minimizes actual proper duration over the available candidates. The second reads the duration of the minimum-count candidate. Both durations are at least L, the true spacelike separation, since a diamond of duration τ has spacelike diameter τ. The sampled V can be smaller than either. These oracles never feed the reader.

| d=2 or 4 at n=512, L/T=.45 | Internal availability | V RMS | Whole MM RMS | Chain RMS | Best duration RMS |
|---|---|---|---|---|---|
| 2 rest | 8/8 | 12.96% | 12.56% | 10.38% | 11.43% |
| 2 moving | 8/8 | 32.73% | 32.89% | 21.49% | 33.11% |
| 4 rest | 8/8 | 23.14% | 23.24% | 26.03% | 23.67% |
| 4 moving | 1/8 | 105.57% | 105.55% | 98.99% | 106.20% |

### The boundary penalty at finite count

For the symmetric preparations the two common regions, past and future, are disjoint and have equal volume fraction C. The [previous lens calculation](../../LAW-0185/meters/README.md) gives C. For squared past-tip durations a,b in T units take z as the smaller root of (a−z)(b−z)=x²z. In d=2 use C=z. In d=4 use

$$
C=z^2\frac{z^2-2z(a+b)+3ab}{ab-z^2}.
$$

[The follow-up](theory.py) checks the four-dimensional lens by directly integrating transverse area. The probability of an entirely internal candidate is 1−2(1−C)^n+(1−2C)^n. With probability (1−2C)^n there is no internal endpoint on either side. That forces V=1, giving the population relative RMS floor (1/x−1)(1−2C)^(n/2) for the count rule with this fallback.

In 3+1 at n=512 and x=.45, moving the marks drops C from .010866 to .00064567. The internal probability falls from 99.26% to **7.92%**. With probability 51.60% the entire outer diamond is compulsory, so the moving-case RMS is at least **87.80%**. The environment has a preferred frame through its finite boundary. This discrepancy does not establish frame-dependent local laws.

### Even dense sampling cannot repair this example

In centered raw units |t|+‖x‖≤1 take two marks at t=0, x=(±a,b,0), a=b=2/3. For a common source P=(−u,p) we have

$$
1-p_y\ge u,\qquad u^2\ge a^2+(b-p_y)^2+p_x^2+p_z^2 .
$$

The second inequality follows by using the farther of the two marks. Combining gives p_y≤1/6. Similarly Q=(v,q) in the common future has q_y≤1/6. Put c=b−p_y and e=b−q_y, each at least 1/2. Apply the Euclidean triangle inequality to (a,c,p_x,p_z) and (a,e,−q_x,−q_z). Then

$$
(u+v)^2\ge4a^2+(c+e)^2+(p_x-q_x)^2+(p_z-q_z)^2,
\qquad
\tau_{PQ}^2\ge4a^2+4ce\ge25/9 .
$$

Equality on the closure occurs at p=q=(0,1/6,0) and u=v=5/6. Decreasing the common y coordinate slightly leaves room for strict inequalities. Thus the infimum is 5/3 for true length 4/3, an irreducible 25% excess for the smallest-duration rule. Center the same pair at b=0 and the infimum becomes 4/3. At n=512 all eight offset histories returned V=1, a 50% excess. The exact finite-count RMS floor is 49.83%. This argument concerns the enclosing-diamond rule. Other uses of global incidence remain open.

### Uniform incomparable marks

Draw 64 pairs with replacement per history. At n=512, 512 test pairs per dimension give internal availability 91.80% in d=2 and 26.95% in d=4. Median absolute relative errors of V are 24.73% and 64.63%. Absolute RMS in T units is .0942 and .3295. The finite relative RMS values, 173% and 623%, are unstable.

Indeed K≥2 for any such pair, so V≥(2/n)^(1/d). Near a nonzero null separation in an interior patch, the density of s=(L/T)² is bounded below by a positive constant. Uniform choice within a finite history preserves such a lower bound since there are at most n(n−1)/2 choices. Squared relative loss then dominates a constant times 1/s. The population RMS diverges. This strengthens the [earlier tail caution](../../LAW-0186/meters/README.md) for this rule. The [LAW-0187 global embedding](../../LAW-0187/meters/README.md) used larger samples, a different shape estimator and abstentions. Its numerical result cannot be transferred here.

## Hidden calibration and the arrow

Apply the [LAW-0187 conformal foil](../../LAW-0187/meters/README.md) to each cloud. In tip units with s running from 0 to 1, let D=(1+s)²−‖x‖². Transform s to 2−2(1+s)/D and x to 2x/D. Both tips are fixed. Squared intervals scale by 4/(DᵢDⱼ), retaining sign and order. All 72 shuffled incidence matrices agree exactly in the numerical check. The alt columns give changed targets. For example the original .45 time interval becomes .40921 at rest and .42050 in motion. The distance targets for the matching centered spacelike pair change by the same factors.

There is no general 10% reconstruction without density information. On the central axis choose times 11/16 and 5/6. Their duration scales by 64/99. The two acceptable bands are disjoint, since 1.1×64/99<.9. The pushforward is inhomogeneous and the marks are no longer the original prescribed symmetric preparations. This distinguishes the assumptions of the positive clock result from what the bare incidence can identify. An absolute global scaling remains invisible as well. A fundamental metric and the original uniform preparation are compatible with every result.

Reversing the order preserves chain heights, the MM fraction and the minimum counts, with a symmetric tie rule for the chosen endpoints. [The reader](meters.py) checks these identities, including the swapped endpoints in the distance test. For the complete unmarked order time reflection preserves the sampling law, so a hidden fair orientation cannot be recovered with success above 1/2. The signs of minima-minus-maxima give a diagnostic. At n=512 the test means are −.875 ±1.246 and −15.875 ±8.782 in dimensions 2 and 4. Directed incidence explicitly tells which endpoint is earlier. The retarded choice in the field sector uses that orientation. Neither fact explains a prepared low-entropy end.

As a control, give each exclusively minimal event a bit with probability 3/4 of one, and each exclusively maximal event a bit with probability 1/4. Take independent bits conditioned on the order. With k such labels the optimal equal-prior decision counts ones on proposed sources and zeros on proposed sinks. Under the true orientation this count is binomial(k,3/4). Choose the majority and split ties. Conditional expected accuracy averaged over held-out histories is .97248 at d=2, n=512 and rounds to one at d=4. The asymmetry was placed in the preparation. No mechanism creates, drives or resets those bits here.

## Verification

Run `bash meters/replay.sh` from LAW-0188 with Python and the parent packages, Lean 4.19 and standard shell tools. It regenerates 5,400 clock, ruler and reference rows including calibration records, checks their digest and compares scores. Keep a local copy if desired with `PYTHONPATH=. python -B meters/meters.py rows.jsonl` from LAW-0188. The finite-count calculations are a documented follow-up. Hashes record file contents without providing an independent timestamp.

[Lean](Bounds.lean) checks ten reductions including the endpoint strip bound, the interval inequality given the triangle bound, and the equality witness at sixfold scale. [Z3](guard.py) checks twelve implications or witnesses including the Cauchy minor identity, boost, interval distortion and incompatible accuracy bands. The complete geometric, probabilistic, sampling and physical interpretations remain outside the proofs.
