# What four coherence readings can separate

[Protocol](plan.md) · [Arb and Z3](check.py) · [Output](check.log) · [Replay](replay.sh)

**Independent statistical challenge to [Agent B #494](https://github.com/prabhatg/no-time-physics/pull/494).** The proposed improvement curve reproduces. The proposed hidden curve also reproduces, but its hidden contribution is not the propagator of a single independent positive-weight pole. A fixed residue calibrated at zero changes the predicted deficit at Q=10 by a measurable amount in the toy instrument.

## What the coefficients mean

Use the five **pole** proxy of B's soft.py. Squared thresholds are 2,4,8,16,32. Numerators are 64,64,84,11,2. These are not the continuous five-mass pair cuts. Set pᵢ to the numerator divided by Q+sᵢ, R=Σpᵢ, and dᵢ=1/sᵢ on the first, third and fifth entries, zero otherwise. Define u,v as the weighted averages of d and d² with weights p/R. Use nonnegative ξ and write V=ξ². Actual weighted improvement variance is V(v−u²).

    A=1+ξ Q u,  D=1+2ξ Q u+V Q² v + h L(Q),   C=A²/D.

Hidden weight h is a coefficient, not a mass fraction. In B's code L=(Q+2)/(Q+50). In the fixed-residue model L=2R(0)/[(Q+50)R(Q)], so the additive term in G=RD is a positive pole at 50. Both have soft hidden share h/(25+h). For B the additive term in G is h R(Q)(Q+2)/(Q+50). Its residue at a visible threshold s<50 is h times the visible numerator times (2−s)/(50−s), negative for 4,8,16,32. This excludes an independent positive simple-pole decomposition of that additive term. It need not make the **total** weight negative. It can be used as a phenomenological change of response.

| 1−C | Q=0 | .1 | 1 | 10 |
|---|---:|---:|---:|---:|
| ξ=1/6 | 0 | .0000144321 | .00132832 | .0656013 |
| ξ=1 | 0 | .000495271 | .0314811 | .318738 |
| h=.01, B | .000399840 | .000418986 | .000587889 | .00199601 |
| h=.01, fixed pole | .000399840 | .000413324 | .000525714 | .00131126 |
| ξ=1/6 and fixed h=.01 | .000399840 | .000423792 | .00180879 | .0662204 |

Unspecified couplings are zero. The h-only B deficit at 10 exceeds the fixed-pole one by 52.22%, passing the proposed 20% gate. Arb evaluates all four readings with radii below 10⁻⁶³ before rounding. A pure gain ratio K=1.001 multiplying C gives an apparent soft deficit −.000599760 in the h=.01 case. Z3 verifies the sign obstruction, a gain mimic and its removal at fixed gain.

## An explicit statistical instrument

Assume direct log-response panels. Each attempted triplet provides log R, log M and log G with mean equal to the corresponding log response plus constant channel log gains. Use Q values fixed above and positive M. Assume independent Gaussian errors of variance 1/6 per channel and independent attempts across every setting. Then the contrast log R+log G−2 log M has unit variance, with mean

    μ(Q;h,V,β)=log D−2 log A+β,    β=−log K.

This is an ideal multiplicative-noise model. It presupposes access to these nonzero responses including the limiting soft panel. It differs from taking logarithms of additive noisy signs. An optional reference triplet has unit true coherence and the same β. For n attempts at each setting the vector Y of means is exactly normal with covariance I/n. The inferred uncorrected coherences exp(−Y) are lognormal and can exceed one. Quantities derived by clipping at the physical boundary have different laws.

**Joint estimator.** At any fixed expansion point θ₀=(h,V,β), form the Jacobian J, with rows

    [ L/D, (Q u + ξ Q² v)/(ξ D) − Q u/(ξ A), 1 ].

The second component at ξ=h=0 is its one-sided limit Q²(v−u²) along h=0. At ξ=0 and positive h the V coordinate is singular. Use ξ itself there. The reference row is [0,0,1]. Use the unconstrained local estimate

    θ̂=θ₀+(JᵀJ)⁻¹Jᵀ[Y−μ(θ₀)].

Its exact mean replaces Y by the true μ, and covariance is (JᵀJ)⁻¹/n. This law includes curvature bias. For large changes one can fit the exact means by minimizing squared residuals with β set to the average residual at every h,V. The finite-sample normal formula only applies to the fixed linear estimate. Fisher information is n JᵀJ at regular points. For a column j the profiled information per repetition is its squared norm after orthogonal projection off the other columns. The [log](check.log) contains both complete matrices, with certified positive profile norms.

| At ξ=h=0 | Information on h | On V | On β |
|---|---:|---:|---:|
| Four settings only | .0000809311 | .230096 | .0406852 |
| Plus reference | .00154967 | 2.91677 | 1.04069 |

These are local, one-sided sensitivities at the boundary. The columns for nuisance parameters were allowed both signs in the projection. At Q=0 alone and known gain the information on h is n/(25+h)². Equivalently on the hidden share z=h/(25+h) it is n/(1−z)². With unknown gain and no other panels the profile information is zero. With one matched reference it halves relative to known gain. With no hidden state and known calibration the small-Q information for actual soft variance V(v₀−u₀²) is n Q⁴ to leading order. Thus arbitrarily soft data lose improvement precision. For any fixed linear component with standard error e, the probability of deviation from its exact mean beyond t is ≤2 exp(−t²/(2e²)). The logs give exact Gaussian design probabilities by inversion.

## Detection thresholds

Test positive log inverse coherence at one-sided size 1−Φ(3). A unit-variance statistic shifted by a>0 has power Φ(√n a−3). Take n=⌈[(3+Φ⁻¹(.9))/a]²⌉. The code brackets the normal quantile and verifies both integer boundaries. For soft deficit δ the mean shift is −log(1−δ). With a matched reference, subtract the two means and divide by √2. Both soft rules are insensitive to arbitrary ξ at zero.

| Target δ at Q=0 | Known gain | Matched reference | Four-point shape | Shape plus reference |
|---:|---:|---:|---:|---:|
| .01 | 181,486 | 362,971 | 3,629,603 | 187,688 |
| .001 | 18,313,354 | 36,626,708 | 362,469,151 | 18,911,289 |

Counts are **per setting**, so multiply by 1,2,4,5 respectively for total triplets. For shape, normalize the residualized h column at ξ=h=0 to length one. Dot it into the **exact** change of mean at ξ=0,h=25δ/(1−δ) for a. These last two designs test against shared charge with free constant gain and cancel first-order improvement variance. Size is exact under shared charge alone. A finite unknown improvement can leave higher-order bias, so these are not uniform tests over every ξ. Only the soft reference comparison here removes arbitrary improvement exactly.

## Three prospective evidence ratios

Use three point hypotheses S=(0,0), I=(1/6,0), IH=(1/6,.01) in (ξ,h) with the fixed positive pole, equal prior odds and the same proper β∼N(0,.01²). The unknown gain integrates out exactly. With m settings, u=Y−μ(β=0) for a hypothesis, its common-constant-free log score is

    −n [uᵀu−(Σu)²/(m+10⁴/n)]/2.

Subtract scores for log Bayes factors. Design data are the hypothetical mean vectors at zero gain bias. These are not measured odds or forecasts already averaged over noisy data.

| n and calibration | Mean data | log₁₀ BF I/S | log₁₀ BF IH/S | log₁₀ BF IH/I |
|---|---|---:|---:|---:|
| 10⁶, none | S | −740.828 | −746.012 | −5.183 |
| 10⁶, none | I | 740.828 | 740.818 | −.0102 |
| 10⁶, none | IH | 746.001 | 746.012 | .0102 |
| 10⁶, reference | IH | 800.676 | 800.727 | .0514 |
| 10⁸, none | IH | 74532.344 | 74533.312 | .968 |
| 10⁸, reference | IH | 80024.159 | 80029.270 | 5.110 |

The full grid is retained. The improvement is easy to resolve under these assumptions. Distinguishing the additional hidden term is much harder. Free combinations of h,ξ or thresholds require other priors. A hidden sector proportional to the visible G at **every** Q is exactly a constant gain shift without independent calibration. Arbitrary setting-dependent gain can reproduce all four readings by taking K(Q)=C_target(Q)/C_source(Q). No exposure breaks that equivalence without controls. This does not infer a cosmological dark-to-baryonic abundance or establish soft universality. Spatial momentum, normalization and the panel timing are background inputs. A metric generating the same records remains possible.
