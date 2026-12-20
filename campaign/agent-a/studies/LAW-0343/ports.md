# What positive energy means for a finite set of detectors

[Protocol](ports-plan.md) · [Computation](ports.py) · [Full distribution](ports.dat) · [Results](ports.log) · [Independent construction and limits](state.md)

For a finite order, positivity of the Sorkin–Johnston choice $[i\Delta]_+$ means positivity of a matrix with the right antisymmetric part. A finite order has no required group of translations with nonnegative energy generators. The sign of an eigenvalue of $i\Delta$ is not the sign of a translation energy. The Källén–Lehmann argument requires a translation-invariant vacuum with the forward spectral condition and scalar Lorentz covariance. The old bounded retarded mean cannot have that representation, by [the cone theorem](audit.md). One cannot infer that averaging alone destroys positive semidefiniteness. Averaging the same smeared positive matrices preserves that property.

Here the marked graph has a preparation frame. Even the exact free mean commutator leaves excess symmetric fluctuations. There is a direct spectral test for the stationary, centered independent-cluster state at fixed finite D. Its covariance between any two time slabs separated by more than 2D vanishes since no cluster meets both. After spatial smearing its translation-invariant temporal two-point function has compact support as a distribution. Its Fourier transform is entire. If it vanished on the open negative-frequency axis it would vanish everywhere, contradicting the nonzero variance. Thus the positive-frequency condition fails. Independently, [the cluster calculation](state.md) detects a positive variance for a mode that is exactly zero in the free theory, even inside the calibrated window. Cross-cluster correlations change the argument. The global dyadic model instead has the site-variance obstruction in [kernel.md](kernel.md).

## Finite compression experiment

Use a spatial standing wave $\sqrt2\cos(\pi x)$ on a periodic cube of side 8, temporal profiles $h=\sin^4(\pi t)$ on (0,1), $h'/\pi$ and $(h''+\pi^2 h)/\pi^2$, extended by zero. The angular frequency is π for m=0. With transform $\int f(t)e^{i\pi t}dt$ the three amplitudes are $iH(1,-i,0)$ where $H=\int_0^1\sin^5(\pi t)dt$. The target vacuum covariance is $W_0=H^2 vv^\dagger/(2\pi)$ with $v=(1,-i,0)^T$. Its 00 entry is .018347539589. This normalization differs from unit L² temporal tests.

Set D=1 and condition on n clusters starting uniformly in $[-2,1]$. Outside that interval no cluster contributes. The time volume 3 cancels the three equally probable active roles. The simulation averages the two short-edge outer products with coefficient .75 then antisymmetrizes to get $\Delta_n$. Its expectation is $2\operatorname{Im}W_0$ by the null mean. Choose
$$
W_n=W_0+[i(\Delta_n-2\operatorname{Im}W_0)]_+ .
$$
This is positive and $2\operatorname{Im}W_n=\Delta_n$ because complex conjugation interchanges the positive and negative spectral parts of imaginary antisymmetric matrices up to sign. The positive-part correction minimizes total added trace among positive additions realizing the commutator error. Indeed, an addition A must satisfy $A\succeq0$ and $A-\bar A=i(\Delta_n-2\operatorname{Im}W_0)$. Taking the trace on the positive eigenspace gives the lower bound, attained by the construction. The operator norm of the addition is at most the error norm. For fixed bounded probes the expected Frobenius error is $O(n^{-1/2})$ by independence. The [full matrix extension](state.md) adds a small positive slack for conditioning and may have unbounded operator norm with increasing n.

|Clusters|Mean largest added diagonal / vacuum 00|Empirical SE|95th percentile|
|---:|---:|---:|---:|
|1024|59.12%|4.32%|122.13%|
|16384|15.61%|1.05%|34.83%|
|262144|3.40%|.21%|6.17%|

All 192 samples met the matrix gates. **None of the three group means met 1%.** This is a covariance preparation for specified ports, using the desired vacuum as input. A thermal or squeezed preparation is a rival with the same commutator. Knowledge of the entire sample and future detector subspace is a strong extra assumption. No dynamical selection of this state has been established. A slowly growing prespecified countable list can be approached on each finite prefix by increasing the density after fixing the prefix. Extending to a distribution on arbitrary profiles requires uniform estimates. The global unbounded-band site obstruction is separate.

Rows in ports.dat give log₂ n, repeat, the three upper triangular commutator entries, and three diagonal additions in units of the reference vacuum 00. The source clock, standing wave and volume are supplied.
