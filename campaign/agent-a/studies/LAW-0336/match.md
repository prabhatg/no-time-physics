# Equal rank does not equalize seven clock rates

[Protocol for review #712](match-plan.md) · [Calculation](match.py) · [Data](match.dat) · [Paired analysis](match_stats.py) · [Intervals](match.log)

Hold the inner count at 512 and the exterior ratio at two. For each of four paired families, use the positive part of the entire 2,048 by 2,048 Hermitian order matrix iD without a host cut. D is half the signed precedence matrix. This isolates the moment restriction at the price of a smaller exterior. The seeds overlap with the L=4 experiment.

For each m form columns $1,P_1(u),…,P_m(u),P_1(v),…,P_m(v)$ on the inner events. Remove the constant row of the design pseudoinverse to obtain X. Verify that X recovers every nonconstant coefficient of each retained polynomial exactly to 1e−9. Compress the inner two-point matrix by X on the left and its transpose on the right. There are exactly 2m retained moment coordinates. Every commutator has full rank and every covariance passes the Gaussian uncertainty check. This is a numerical quadrature for Legendre moments, exact on the tested polynomial displacements. It is not exact on the vacuum kernel.

Compare three states on the same coefficient labels.

* **Analytic** uses the two independent Minkowski current moment matrices of LAW-0335. Multiply each row and column n by (2n+1)/2 to convert moments to expansion coefficients. An independent exact polynomial integration checks all entries for the first 12 moments. The seven gain and error results agree with the archived LAW-0335 calculation within 3e−9 at all three ranks.
* **Order** uses the compressed Sorkin–Johnston state. Its empirical commutator can differ from that of the analytic reference.
* **Bins** uses the disjoint rank-bin Minkowski covariance in [the shared-algebra test](clock.md), compressed by the same X. It has exactly the same commutator as the order state. This comparison holds both the sampled algebra and its readout fixed.

Compute Gaussian modular evolution with occupation floor 1e−10. Reconstruct both chiralities jointly, allowing cross-couplings. Use the seven centered gains on the same interior grid as LAW-0335. No rate is refitted to the analytic result. The largest absolute gaps compare paired means over the seven probes.

|m per chirality|Analytic cubic gain|Order cubic gain|Bins cubic gain|Largest order–analytic gap|Largest order–bins gap|
|---:|---:|---:|---:|---:|---:|
|8|.8683|.4482|.3980|.5108|.1517|
|16|.9666|.4767|.4236|.5893|.1613|
|32|.9911|.4969|.4464|.5972|.1678|

The 5% rule fails at every rank, under both absolute and relative scoring. At m=32 the order gains in order of t, tx, t²+x², t³+3tx², x³+3t²x, F(u) and F(v) are .661, .817, .715, .497, .394, .595 and .593, where F(s)=(1−s²)³. The three-profile consistency error is .0513 and the local cubic prediction error .4219.

At the same empirical commutator, order minus bins gives −.1678 ± .0267 for t and +.0505 ± .0403 for the first cubic. Intervals are paired 95% Student intervals across four hosts. The first difference establishes a material state dependence in this finite comparison. The much larger gap between bins and analytic moments shows why assigning the entire discrepancy to state choice would be premature. The empirical commutator at m=32 differs from the analytic one by a mean .498 in relative Frobenius norm. Using uniform rank midpoints instead of embedded labels reduces the largest design condition number from 76.6 to 10.1, yet the largest order–analytic gain gap remains .586. Exterior size, observable choice and finite quadrature remain open. There is no autonomous clock or absolute ruler in this diagnostic.

Run `OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python match.py > match.dat` and `python match_stats.py > match.log`. Columns 1–4 give family, m, coordinate mode (0 embedded, 1 rank) and state (0 analytic, 1 order, 2 bins). Columns 5–10 give design condition, relative commutator and covariance gaps from analytic, smallest and largest whitened commutator magnitudes and clipped count. Columns 11–12 give local consistency and cubic transfer. Columns 13–19 and 20–26 give gains and centered errors in the stated seven-probe order. Repeated analytic entries are controls, not independent observations.
