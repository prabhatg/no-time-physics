# After the cubic test · a fourth-order obstruction

This exploratory follow-up to the [frozen study](../protocol.md) changes the next target. The [rank-seven point](../witness.log) passes the cubic test, but **no choice of second-order bundle tangent extends it through fourth order at fixed complex structure**. The result excludes a dense open subset of both rank-seven components. Exceptional subsets remain possible. It does not affect the exact directed family.

## Full freedom in the second coefficient

Write $a=\sum u_i a_i$ at the witness. All operations below are in the same invariant endomorphism complex. [fourth.py](fourth.py) uses the verified primitive routine from [cubic.py](../cubic.py). Solve
$$dz=a^2,\qquad dw=az+za.$$
Both equations are checked before projection. Their solutions contain 56,696 and 412,478 sparse entries. The unadjusted series $ta-t^2z+t^3w$ has fourth-order residual $aw+wa+z^2$. Its pairing vector R against the 26 invariant dual tests is in [fourth.log](fourth.log). The trace routine for the repeated product divides by two because the polarized expression adds both orders.

Now replace $-z$ by $-z+b$ with b any degree-one cycle. Modulo exact gauge terms its class has 26 coordinates. Change w to $w-z'(u)[b]$ because $dz'(u)[b]=ab+ba$. The new projected residual is
$$R-\operatorname{Hess}P(u)\, b.$$
Indeed the variation is minus the derivative of the cubic $az+za$, with the additional term $b^2$ vanishing in cohomology by quadratic flatness. Changing w by an arbitrary cycle also only adds a polarized quadratic class. Exact terms can be removed by a formal gauge transformation. Thus the test includes arbitrary second and third order choices.

The Hessian has rank 11 and adjoining R gives rank 12. More directly, **coordinate 8 is absent from P**, so row 8 vanishes identically. But $R_8=6$ in the stated conventions. The separate left-associated contraction uses explicit multiplication followed by matching the complementary masks and Laurent monomial of the top trace. This checks the decisive coefficient without the optimized three-factor evaluator. Both methods share the monad, cochains, signs and primitive solver. Independent confirmation is invited.

## From one point to two generic obstructions

The witness has nonzero support among the six chart bits precisely at 16,17,24, hence is on chart 21-1. On the cubic zero set, right inverses of fixed linear differentials can be chosen linearly on their images. Consequently z, w and R restrict to polynomial functions of degrees two, three and four there. The eighth projected obstruction is independent of the adjustable tangent and is nonzero at this point. Its zero set is therefore proper in this irreducible component of dimension 15.

At 0111 the two Fermat surfaces can be exchanged, preserving the mixed equation and inverting the deck generator. This maps invariant deformations to invariant deformations, with Q and Qc exchanged. [exchange.py](exchange.py) lifts every basis vector, exchanges the two Čech factors and exterior generators with their graded signs, checks closedness and reduces modulo boundaries. The induced involution preserves P and swaps 16 with 23, 17 with 22 and 24 with 25. [Output](exchange.log). It exchanges the dense charts 21 and 42. Pullback preserves existence of a formal solution. Hence the exchanged component also has a proper fourth-order surviving locus. Every candidate direction with seven linear lifts that passes this test is confined to a subset of dimension **at most 14**. This concerns tangent vectors admitting a regular arc with that nonzero first derivative. Higher-order masses, ramified curves, moving geometry and charged VEVs require separate work.

**Next discriminator.** Restrict the full cokernel residual to chart 21-1 and its boundary 17-1, saturate against the rank-seven minors, and use the exchange for chart 42. Do not infer absence of all seven-lift directions from generic failure. This advances the first step of the [original next-work proposal](../next.md).

## Observer checks and replay

[First.lean](First.lean) adds five [checked implications](First.log) for the first-event map, including the abstract fixed-point criterion, the real and imaginary coherences of the specified two-state return operator, four spanning preparations and a mixed-probe counterexample. These formalize consequences of the instrument assumptions. They do not construct an apparatus. The [figure](forecast.png) plots exact conditional probabilities and two distinct ambiguity tests from [observer.log](../observer.log).

Run **bash verify.sh** here beside the original study. It checks both manifests, uses a new directory, and compares all four outputs. Add matplotlib 3.10.8 with DejaVu Sans to the [main environment](../environment.txt). The fourth-order calculation requires several minutes and several GB of RAM. The main archive remains a self-contained replay of the frozen study and the cubic search. This directory supplies the subsequent tests.
