# Which common causes can a crossing distinguish?

Suppose each reader has conditional mean $a$ or $b$ according to a fair binary switch. The outcomes must be independent conditional on the switches. Separate switches give all four products equal weight. Sharing one gives only $a^2$ and $b^2$, each with weight one half. The marginal means stay fixed, so the increase in the joint moment is also the increase in covariance,

$$K = (a-b)^2/4.$$

For signed scores these are moments **given both admissions**. The conditioning must preserve the stated switch law. The same calculation applies separately to control singlets and to successful sector returns, using their own conditional means.

Allow a mixture with probabilities $s$ for a source switch, $d$ for a detector bank switch and $1-s-d$ for independent switches. Distinct groups use independent bits. Straight pairs give excess $(s+d)K$. Crossing the right carriers between groups leaves excess $sK$ for pairs grouped by source and $dK$ for pairs grouped by bank. This identifies both fractions when the conditional means are known and distinct. A bank with a shared table of bits indexed by the incoming source tag can reproduce the source moments in either routing. Inferring a physical location therefore requires isolation from that information.

## Checks

[Lean](Crossing.lean) uses integers to represent common denominators. For response numerators with denominator $m$ and mixture counts with denominator $n$, the moment denominator is $4m^2n$. Theorems in namespace `Crossing` cover the covariance difference (`gap`), score and control arithmetic (`signed`, `singlets`), mixture decomposition and cancellation (`decompose`, `informative`), identification (`straight_iff`, `crossed_iff`), zero contrast (`flat`) and the competing bank mechanism (`source_tag`).

[Z3](support.smt2) checks real arithmetic, including the gap identity for irrational means. Queries 1–3 rule out counterexamples to the gap, supplied score and control arithmetic, and straight-pair rule. Query 4 exhibits distinct causes with identical straight readings. Query 5 excludes distinct mixtures with identical crossed moments at nonzero contrast. Query 6 exhibits ambiguity at zero contrast. Query 7 rules out a moment difference when the bank can use the source tag.

Lean 4.14.0 with Std checked all theorems. Z3 4.13.3 matched [all seven expected responses](support.expected). Run `lean Crossing.lean` and `z3 support.smt2 | diff -u support.expected -`. These results are conditional on the supplied response laws. The proofs do not establish the spin amplitudes, isolation, finite-sample precision or the existence of a common physical interval.
