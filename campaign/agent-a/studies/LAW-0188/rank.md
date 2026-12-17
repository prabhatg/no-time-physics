# How many commutator modes does strict causal support cost?

[Study](README.md) · [Test design](join.md) · [Lean proof](Minor.lean) · [Integer-coordinate checks](verify.log) · [Charged entropy](charged.dat) · [Neutral equilibrium](gravity/README.md)

## A lower bound independent of the choice of spectral basis

Take a finite partial order and a Hermitian commutator matrix C. Assume zero same-event contact, zero entries between incomparable events, and **nonzero** entries on covers. The mass series need not be known. For a cover no intermediate stop exists, so our massive charged scalar inherits the nonzero direct link. Gauge transformations rotate the entries without changing these properties.

Choose an antichain of r events $a_i$ and r other distinct events $b_i$. Require each $(a_i,b_i)$ to be a cover in either orientation. Require $a_i$ incomparable to $b_j$ whenever $i>j$. No condition on pairs of b events is necessary. In this order the selected principal block has the form

$$
\begin{pmatrix}0&B\\B^\dagger&D\end{pmatrix},
\qquad B\ \text{upper triangular},\quad B_{ii}\ne0 .
$$

The first equation of its homogeneous system forces the b vector to vanish. The second then forces the a vector to vanish. Hence **rank C ≥ 2r**. In fact, after an invertible change of basis replacing B by I, translating the a vector by half the transformed D times the b vector makes the form hyperbolic. Each sign has at least r modes. If only h of those r pivots are extinguished, delete the corresponding pairs to obtain rank at least $2(r-h)$. A nonzero diagonal or spacelike term can evade the proof. Changing timelike tails, changing link phases, weakening all links without setting them exactly to zero or choosing a better global basis cannot.

[Minor.lean](Minor.lean) proves finite dot-product elimination and the trivial-kernel statement for arbitrary n, with zero laws and cancellation for nonzero multiplication. Reverse the upper block’s row order and the b-column order to put both cross blocks in lower form. Restriction of rank, conjugate transpose, permutations and inertia are the analytical linear algebra above. [Z3](checks.py) includes complex pivots, a contact counterexample and the deletion inequality. Neither solver certifies an untested continuum limit.

## Finding witnesses and checking them separately

[Search](rank.py) takes maximum antichains via alternating paths in a bipartite matching and a largest height layer. Candidates for b are maximal points strictly below the antichain or minimal points strictly above. Any comparable cross pair must be a cover. Peel a column with one remaining neighbor. If none exists discard a popular row. Also search transposed, reversing both lists afterwards. Optimality is unnecessary. A weaker comparison takes consecutive height layers. Floating-point cross ranks are reported separately.

[Certificates](witness.dat) store d,N,replicate,r then both ordered lists of zero-based indices. [Verifier](verify.py) regenerates coordinates from the common seed. It lifts all binary64 values to exact integers with a common power-of-two denominator and recomputes strict Minkowski comparisons. It checks disjointness, antichain, forbidden entries, nonzero pivot relations and absence of **any** intervening point. No matching result or floating rank enters that check. The Z3 per-history query checks the deletion implication against each measured outer rank. All 72 certificates verify.

| Dimension | N | Main rank budget | Median required rank lower bound | Histories exceeding budget |
|---|---:|---:|---:|---:|
| 1+1 | 128 | 10 | 29 | 12/12 |
| 1+1 | 256 | 16 | 41 | 12/12 |
| 1+1 | 512 | 22 | 60 | 12/12 |
| 3+1 | 128 | 38 | 81 | 12/12 |
| 3+1 | 256 | 64 | 158 | 12/12 |
| 3+1 | 512 | 106 | 293 | 12/12 |

Medians can be odd because they average the middle two values. At N=512 in 3+1 the range is 280–306. Keeping 106 modes and both kinds of zeros costs at least **87–100 missing pivot links**, depending on history. The rank budget here is $2\lfloor N^{1-1/d}/2\rfloor$ per charged block. It is a heuristic. The separate Sorkin–Yazdi eigenvalue threshold in 1+1 keeps many more modes. **None of the 36 two-dimensional certificates excludes that larger budget.** Its particular projection nevertheless leaks.

![Rank budget versus required causal submatrix rank](bound.svg)

This is a finite obstruction to using the cut as a microscopic commutator. It does not rule out a regulator used only in an entropy calculation, an algebra of smeared observables, a higher rank or an area law for another state. It does not establish signaling in the original retarded response. An exact support condition can be much more demanding than a finite receiver tolerance.

## Joining the charged propagator to the entropy test

For propagation stored source first let $C=i(K^T-\bar K)$. The opposite charge has $-\bar C$. Hermitian spectral positive parts give $W=C_+$ and $\bar W_{\rm opp}=W-C$. The covariant generalized eigenvalues in the retained inner region are those of $Wv=\lambda C v$, with both matrices restricted after the outer cut and projected on the inner commutator modes. Conjugate charge contributes $1-\bar\lambda$. Thus a complex field gives the sum of $\lambda\ln|\lambda|+(1-\lambda)\ln|1-\lambda|$ over the first block, with zero terms by continuity. At zero field it counts two real copies. This defines a Gaussian test state on a supplied background, without a charged sea or a gauge-field entropy. Degenerate spectral multiplets at the cut are kept together. We check a rephasing per size and validate the real eigenvalues and their excluded interval (0,1) to numerical tolerance.

[Charged rows](charged.dat) contain d,N,r,threshold flag, then outer and inner ranks, relative Frobenius mass on spacelike pairs, relative diagonal norm and entropy, repeated for zero field. The masks are $|t-1|+|\mathbf x|<.5$ or .7. The global and local spectral cuts use the respective counts. The 2D threshold is $\sqrt{N}/(4\pi)$ in these commutator units. This is a massive charged extension of the neutral prescription. At N=512 the [scores](scores.log) give

| Prescription | Charged nats | Paired change from zero field | Spacelike norm fraction | Diagonal fraction |
|---|---:|---:|---:|---:|
| 1+1 rank | 1.2925 ± .0296 | +.01488 ± .00220 | .13720 | .00147 |
| 1+1 threshold | 3.5714 ± .0499 | +.02358 ± .00667 | .05882 | .00087 |
| 3+1 rank | 10.8386 ± .211 | +.01760 ± .0132 | .33278 | .00409 |

The 3+1 shift is unresolved relative to the paired variation and all three cuts fail exact support. An independent [curvature deformation](gravity/README.md) on the same flat reference orders uses one real massless degree of freedom and checks the absolute area response. Its inferred Newton normalization cannot be transferred to the charged state merely by replacing a species count.

## A causal alternative with an adverse geometric result

[Detector plan](detector.md) · [Calculation](detector.py) · [Scores](detector.log)

Instead of compressing C, retain the full SJ state and choose a nondegenerate principal set of physical detector events inside the subdiamond. Use the same triangular algorithm there. Of the r certified pairs choose the first or last $k=\min(r,\lfloor m^{1-1/d}/2\rfloor)$ pairs for m interior events. Inheriting the principal matrix leaves every spacelike zero intact. The selected cross block is still triangular and the [proof](Minor.lean) ensures no center. This is a finite algebra on actual events. It sacrifices access to the other events. It does not give a rank-k representation of the entire microscopic field. Index tie breaking, global knowledge of incidence and the marked region enter the detector choice. Overlap of the two selections is possible.

All 72 reference orders and 72 additional 3+1 deformations admit finite measurements. One deformed case at N=128 in 3+1 (replica 11, positive v) falls short of the desired budget. Both selections retain a minimum singular value above .039 throughout. At 512 in 3+1 the first and last sets give 50.144±.911 and 51.498±.760 nats, within 5% on ten of twelve histories. At 512 in 1+1 they give 12.352±.160 and 13.285±.139, within 5% on five of twelve.

Use the [same fixed-count shape transport](gravity/shape.py) with v=±.18. Recompute the marked detector sets and the embedding connection for each deformation. This tests a particular operational rule with a **changing detector algebra**. It is not an entropy derivative at fixed detector, covariant curved-space Green function or backreacting solution. At N=512 in 3+1 the first-set slope is **−9.792±1.02 against +14.893**, the last-set slope **−7.197±.912 against +15.296**. The comparison multiplies each flat reading by the same area secant. The signs disagree at all three sizes. The calculation shows that retaining finite, exactly causal detector readings alone does not produce the desired area response. It suggests testing transported detectors separately from a change of accessible algebra.
