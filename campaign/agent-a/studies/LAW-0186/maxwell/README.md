# LAW-0186 • Can widening the signed stencil recover a Maxwell response?

**There is an analytical route to a weak quadratic limit. Every candidate fails the finite-count gate at N=2048.** The route needs strong cancellations between macroscopic loops. It gives no pole, retarded dynamics, positive quantum measure, mobile charge or common limiting speed.

[Derivation including shared-loop variance](bound.md) • [Initial design](design.md) • [Exploratory cover correction](extension.md) • [Geometry check](check.md) • [Scores](compare.log)

## Three distinct tests

Take the flat Hessian of the sum of signed multiples of 1−cos(loop phase), divided by volume. Each loop compares two distinct two-step routes with common endpoints. The weights in §1 of the derivation depend only on the full interval count n and the external retention p=M/N. N is the expected count in the fixed region and M=N^α. No observed response enters the normalization.

1. **all** assigns phases to every comparable pair. Average over independent point thinning analytically. Conditional pair geometry no longer depends on n. The mean uses the signed cancellation at count M. The variance bound O(M²/N) gives mean square convergence for 0<α<1/2.
2. **cover** applies those weights unchanged on the original cover graph. The absolute response is O(Mp²). Most paths used in the first construction are absent here. Simply keeping its weights loses the signal for α<2/3.
3. **corrected** uses only genuine covers. Following the first trials we multiplied each loop weight by binom(n,2)/(20 C∞), C∞=9π²/16. This accounts for the expected squared area sum of isolated interior pairs. Its geometry error bound O(M√p) permits a sufficient interval 0<α<1/3. The argument in [bound.md](bound.md) needs independent scrutiny. Formal checks cover algebraic pieces only.

The results concern each fixed smooth external potential in the high density Poisson limit. They retain the [prior negative result](../../LAW-0185/maxwell/README.md) on fixed weights. Neither the enlarged graph nor the density-dependent correction is the original positive action.

## Finite tests

For the 24 common Poisson orders at N=2048, entries are mean ± trial standard deviation. Long is the fraction of the total absolute electric contribution from endpoint time gaps above .5 in a duration-2 region.

| Construction | E | B | Affine | Compact | Long |
|---|---:|---:|---:|---:|---:|
| Target | 1 | −1 | 1 | −1 | |
| all .4 | −.03885 ± .00295 | −.01171 ± .00090 | −.02275 ± .00158 | −.05977 ± .01182 | .99984 |
| cover .4 | −.00468 ± .00041 | −.00118 ± .00011 | −.00227 ± .00021 | −.00513 ± .00059 | .99748 |
| corrected .25 | −.00485 ± .00066 | −.00054 ± .00007 | −.00159 ± .00027 | −.00186 ± .00030 | .999997 |
| all .75 | .09034 ± .04823 | −.20897 ± .02295 | −.01297 ± .04514 | −.49931 ± .60599 | .98454 |
| all 1 | 2.22 ± 58.65 | −3.48 ± 30.54 | −6.82 ± 38.80 | 83.26 ± 336.45 | .90350 |

No individual probe jointly meets the .1 absolute bias and .1 SD gates at this N in any construction tested. At α=.25 the effective count is only 6.73. At .4 it is 21.11. The all-edge analytical means for E and B at .4 are −.03897 and −.01171. The .75 electric discrepancy from prediction is 2.94 nominal standard errors and remains unresolved. No finite-run extrapolation establishes convergence. [Scores](compare.log) include all other counts and fixed-count controls.

In a separate [geometry test](isolation.log) with 512 unit intervals at 32768 interior points, the isolated count averaged 9.342 ± .145 against 3π, and the area sum 5.430 ± .178 against 5.552 (standard errors). Screening points whose individual isolation probability is below exp(−40) costs at most n² exp(−40) in either mean by a union bound and bounded area. This test checks the normalization independently of the signed sums.

## Reproduction and scope

Use `bash replay.sh` for checksums, Lean, symbolic and Z3 checks, quadrature cross-check and rescoring. Add `--full` to recompute all rows and geometry with Python, NumPy, SciPy, SymPy, z3-solver, Lean 4.19 and a C++ compiler. The full replay passed locally. The data in rows.dat and extra.dat give kind, N, replicate, realized count, comparable-pair count, construction, α, four quadratic responses in table order, absolute E contribution and long part. The C++ routine uses the exact pair identity m Σh²−(Σh)² for m route phases h. Small samples check the cover enumeration against common.py and test gauge shifts. Lean checks seven finite identities or implications. Z3 checks eight negated implications and two satisfiable cases. Neither certifies the analytic limits.

The external potentials are A₁=t−1, A₂=x₁, A₁=√15(t−1)²/2 and A₂=L(1−|z|²/R²)₊^ℓ with z=(t−1,x), Euclidean radius R=.55 and ℓ=12. Other components vanish in each test. The last support lies strictly in the diamond. By radial integration each derivative has integrated square L²π²ℓR²/(4ℓ²−1), set equal to the volume. One electric and two magnetic terms then yield −1. Thirteen Gauss nodes integrate the degree-24 polynomial on the clipped chord. An independent adaptive integral checks the first sample.

**Time** enters the causal order through a supplied Minkowski sprinkling. The long-gap diagnostic and the time dependence of the probes use that background. **Distance** enters through spatial positions, straight chords, volume, and the reference Maxwell contraction. The action uses counts and phases given p. Neither a duration standard nor a length standard follows here. A fundamental metric producing the same records remains allowed.
