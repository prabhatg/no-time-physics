# Replica exchange with the symmetric order operator

[Plan](ensemble-plan.md) · [Damped control plan](ensemble-damping-plan.md) · [Sampler](ensemble.cpp) · [Independent checks](ensemble.py) · [Blocks and final orders](ensemble.dat) · [Log](ensemble.log)

Use the uniform permutation law on intersections of two total orders, fixing the first rank. Put $f(k)=2^{-k}(1-2k+k(k-1)/2)$ for an interval with k interior events. The action is $A=2n-2\sum f(k)$ over comparable pairs. The lower triangular retarded matrix has diagonal −1/2 and strict past entries f/2. Form $M=(R+R^T)/2-I/16$. This fixes both the smearing and the squared mass shift. The diagnostic real weight is

$$w=\exp(-\beta A-S\ell/2),\quad \ell=\log|\det(M+i\delta I)|.$$

Even for nonzero δ this uses the magnitude alone. The signature phase and coherent sum of histories are different tests. The coefficient β is 40% of the finite-size transition forecast used in LAW-0337. No simulated step is a time read from the order.

## A fatal zero and a controlled change

At δ=0 the 9,3,9 three-layer order has a null vector with +1 on the first nine events, zero on the middle layer and −1 on the last nine. The opposing layer contributes +9/16 against the diagonal −9/16. Represent the layers by internally reversed consecutive blocks of ranks. Extra points incomparable to all others can be prepended in descending order above every old second rank. Thus the discrete prior gives positive mass to singular data at both sizes. **The finite mass shift fails to normalize the target for S>0.** These runs illustrate transient algorithm behavior only. Even the S=0 replicas can exchange with invalid replicas. We do not use their traces to infer equilibrium.

With δ=0 the three starts complete 2,1,2 round trips at n=50 and 1,0,0 at 80. At n=80 one final S=4 host has minimum absolute eigenvalue about 5.2×10⁻⁹. No true zero appeared in the checked final samples. A missed rare configuration can invalidate the entire sum.

The second design sets δ=1/2 so $\ell=\frac12\log\det(M^2+I/4)$. The smallest singular value after this change is at least 1/2. The positive weight now exists. We also extend the ladder to a uniform prior endpoint with an independent refresh. Both the target and algorithm changed. A difference in trips cannot isolate the effect of either change alone.

For δ=1/2 the initial three ladders complete 245,237,227 trips at n=50. At two fields the worst link ESS is 13.1 and the link split R-hat reaches 1.15. Every S fails a mixing gate. At 80 the random and chain starts complete 205 and 202 trips but the bilayer ladder never completes one. An apparent comparable fraction near 1/2 can coexist with wildly different link fractions.

## Targeted escape after observing the failures

[Additional protocol](ensemble-escape-plan.md). An independence proposal q puts .001 mass on the exact equal bilayer B and distributes .999 uniformly over all permutations. At the start of warmup and every tenth round, every replica except the independently refreshed endpoint tries this move. At fixed energy parameters the proposal accepts p→r with probability

$$\min\left(1,\frac{w(r)}{w(p)}\frac{q(p)}{q(r)}\right).$$

For B→non-B the reverse-to-forward proposal ratio is $1+n!/999$. A high point weight need not cause a long stay once this combinatorial factor enters. The reverse moves have correspondingly low acceptance. This mechanism uses knowledge of one exact trap. A partially melted bilayer, unequal layers or an unrecognized high-weight family need a separate check. It cannot certify absence of undiscovered phases. The additional run also changes starts and duration. Its target at δ=1/2 is unchanged.


At δ=1/2, round trips now reach **320,353,347 at 50 events and 296,300,280 at 80**. In both scored bilayer runs the S=8 starting label falls below .25 link fraction by the end of round one, before independent endpoint refreshes in rounds 134 and 132. In both separate stress runs all 23 initial bilayers also fall below .25 by round one. This is an algorithmic exit under a deliberately nonlocal proposal, not a physical decay time. A fully random independence move alone does not have the same reverse proposal mass.

|n|S|Comparable fraction ± 95% half-width|Links / reference|Height / reference|χ|Min ESS|Max split R-hat|
|---:|---:|---:|---:|---:|---:|---:|---:|
|50|0|.49659 ± .00413|1|1|.05534|835|1.0015|
|50|1|.49368 ± .00246|.9892|1.0024|.05187|1348|1.0001|
|50|2|.49068 ± .00298|.9783|1.0050|.04695|1363|1.0003|
|50|4|.48627 ± .00268|.9570|1.0073|.04367|1020|1.0003|
|50|8|.47209 ± .00819|.9255|1.0039|.03703|431|1.0021|
|80|0|.49682 ± .00173|1|1|.04195|1035|1.0012|
|80|1|.49524 ± .00182|.9894|1.0041|.04030|1483|1.0009|
|80|2|.49229 ± .00072|.9775|1.0071|.03803|891|1.0026|
|80|4|.48929 ± .00128|.9604|1.0099|.03472|1127|1.0012|
|80|8|.47749 ± .00371|.9257|1.0128|.03036|260|1.0020|

ESS is rounded down and R-hat up. The ratios refer to the corresponding S=0 run in each ladder. All ten shape tests pass even including their nominal sampling intervals. The regulated determinant changes link density and susceptibility, yet **the sharp morphology loss seen with two graph fields at n=30 does not reappear in this test**. The size and operator both change. Moreover a damping of 1/2 is comparable to the diagonal matrix entry. Neither the extent of the effect at weak damping nor a bound on physical species follows.

### Two rank readings

For each permutation draw independent uniform order statistics along its two ranks. Compare each coordinate to its midpoint estimate (rank + .5)/n with zero-based ranks. Use the sum of the two errors for the time coordinate and their difference for space, consistent with the earlier diamond of normalized null coordinates in [−1,1]. The mean conditional squared error is 1/[3(n+1)] plus the mean square of the corresponding sum or difference of midpoint biases relative to (rank + 1)/(n + 1). The uniform permutation controls give spatial RMS .08161–.08283 at 50 and .06400–.06468 at 80. In the enhanced S=2 calculation the observed time and space RMS are .08187 and .08122 at 50, .06405 and .06443 at 80. All ten enhanced comparisons meet the 10% conditional test. This is a conditional metric assignment, with axes, units, marginal laws and rank labels supplied externally. No other dynamical clock or physical distance standard is derived. A fundamental metric with identical records is allowed.

## Volume move

We also sum over a finite prior giving equal mass to n=5 and 6, uniform within each size. Fix β=.12, δ=0, include the potential λn, and propose the opposite size and a fresh permutation. The ratio of factorial multiplicities in the prior cancels the ratio in the proposals. Each pair transports mass proportional to the smaller of its two point weights before permutation normalization. We sum this flow in each direction over all 86,400 cross-size pairs with absolute relative mismatch below 10⁻¹¹. There is no singular matrix in this enumeration.

|S|Odds n=6 over n=5 at λ=0|At λ=1|Mean acceptance 5→6 / 6→5 at λ=0|
|---:|---:|---:|---:|
|0|1.01506|.37342|.8330 / .8207|
|2|21.59761|7.94532|.8005 / .0371|

The ratio falls by exp(−1) in either case as imposed. The weight uses no extra per-site prefactor. Changing field units or the number prior adds a linear volume term. A volume move can reveal a change of λ if that prior is calibrated. It cannot separate the absolute cosmological contribution from the choice of measure.

## Verification notes

Each permutation is a Markov state with its own label. Adjacent and unrestricted transpositions are symmetric in either rank. Each exchange of complete states uses both action and determinant differences to preserve the product law. Deterministic even and odd exchange steps each preserve the target wherever it exists. A round trip follows a replica label from the low endpoint to S=8 and back. At the independent endpoint that label survives a redraw. Trips measure transport between replicas, not persistence of the same physical order.

The [analysis](ensemble.py) reconstructs each final matrix by strict-interval matrix multiplication and measures its minimum absolute eigenvalue; this eigenvalue always refers to undamped M. It separately verifies the sampled final log determinants by scaling dyadic entries to integers and computing the FLINT determinant, or the exact Gram determinant for damping. It also checks heights, action and pair counts. These endpoint checks do not certify every intermediate floating-point accept/reject decision. Estimate autocorrelation as one plus twice the sum of successive lag pairs through lag 200, stopping before the first nonpositive pair. Effective size is the retained sample count divided by this factor. Diagnostics give the maximum autocorrelation factor, minimum ESS and split R-hat in order of action, log determinant, comparable pairs, links and height. χ denotes within-run link variance divided by n², averaged across starts. The reported 95% half-widths use t with two degrees of freedom and are descriptive if mixing fails.

In [ensemble.dat](ensemble.dat) each P row gives n, run, S and the final permutation. Each B row gives n, run, S, block index then means over 50 consecutive rounds of action, log determinant, comparable count, links, height, time and spatial squared rank errors, their conditional predictions and squared link count. [The log](ensemble.log) lists within-replica proposal acceptance and neighboring replica exchange acceptance in increasing ladder order. Independent endpoint refresh acceptance is one. Targeted additional proposals are outside the three counted local proposals. Run `python -B ensemble.py > ensemble.log` from the study directory to build the sampler in temporary storage and regenerate both files.
