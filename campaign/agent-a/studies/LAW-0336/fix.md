# Does a fixed observation space restore the entropy response?

[Forecast](fix-plan.md) · [Computation](fix.py) · [Raw data](fix.dat) · [Paired tests](fix.log)

## Which quantities stay the same?

LAW-0335 compared mass-square M=0 and M=1/16 in units ℓ⁻², ℓ=ρ₀^(−1/4). It reselected the largest commutator modes at both the host and inner cuts for each mass. Here the original eight orders are reused, with the same stratified counts, half-height-one 3+1 flat embedding and inner memberships. This is a new paired analysis of existing samples. No launch schedule, evolution of a detector or reconstruction of a ruler is inferred. Physical length and orientation in time enter through the state and diamond construction. A fundamental metric remains compatible.

[Link construction](ar_links.cpp), [order sampling and host eigensolver](ar.py) and [causal substitution](response.cpp) are preserved from LAW-0335. With L the link matrix, $K_0=\sqrt{\rho_0/6}\,L/(2\pi)$ and $K_M=(I+M\ell^{-2}K_0/\rho_0)^{-1}K_0$. The antisymmetric matrix is $D_M=K_M-K_M^T$. At a given count n use either A, floor(√(n/2)), or B, ceil(n^(3/4)/16), commutator pairs. The host has 12,288 events, giving 78 or 73 pairs. No coefficient is refit.

* **Host adaptive.** Choose the top paired eigenspace V of −D_M² at each mass. **Host fixed.** Keep the massless V, compress $J=V^T D_M V$ and construct the Sorkin–Johnston covariance $C=|iJ|/2$ on the resulting subspace. This changes the regulated preparation. Generally $|iV^T D_M V|$ differs from $V^T|iD_M|V$.
* Let U be the rows of V in the inner diamond. **Inner adaptive.** Select the leading real paired span P of $UJU^T$. **Inner fixed.** Use P from the massless reference. For both choices the final matrices are $B=P^T UJU^T P$ and $W=P^T UCU^T P$. At fixed P but adaptive V the host-supported smearings still change. Only fixing both makes the lifted smearing vectors $VU^T P$ identical across masses.
* For the positive generalized frequencies d of iB relative to W, sum $(1+p)\log(1+p)-p\log p$ with $p=1/d-1/2$. Use two copies for a complex scalar in zero gauge field. This counts no gauge edge modes. Fit the change of this entropy with an intercept against $A/\ell^2=4\pi\sqrt{3n/(2\pi)}$ in each window, exploiting the prescribed occupancy and flat geometry. All intervals use eight independent hosts and seven degrees of freedom. They exclude regulator uncertainty.

## A fixed span is weaker than a fixed commutator

The same label v can represent different Weyl observables if their group commutator phase, set by $v^T B w$, changes. Quantify the relative Frobenius shift in B using the common inner basis. Where nonsingular, a congruence R can instead map $B_1$ to $B_0$. For $X=B_0 B_1^{-1}$ we have $XB_1=B_1 X^T$. If the real principal root exists, $R=\sqrt X$ therefore satisfies $RB_1=B_1R^T$ and $RB_1R^T=B_0$. A conjugate-pair Darboux basis gives a fallback. Transforming $W_1$ to $RW_1R^T$ with the same R preserves the entire generalized spectrum, hence the entropy. This identifies finite CCR algebras abstractly. It does not produce a unique map of physical detectors between masses. Changing B alone would instead test a different state and may violate Gaussian uncertainty.

## Scores and interpretation

The transferred proper-time prediction for one minimally coupled complex field is $-(1-e^{-M}+M E_1(M))/(24\pi)=-.00267438404$ at M=1/16 and Λℓ=1. This is an external planar continuum comparison. No electric response is measured by these entropy runs.

|Host|Inner|Primary A|Primary B|Secondary A|Secondary B|
|---|---|---:|---:|---:|---:|
|Adaptive|Adaptive|+.004549 ± .003450|+.001160 ± .001201|+.001272 ± .001196|+.001935 ± .000713|
|Adaptive|Fixed|+.003384 ± .003531|+.001896 ± .001157|+.003084 ± .001403|+.002878 ± .000771|
|Fixed|Adaptive|−.000824 ± .000736|−.000475 ± .001049|−.000537 ± .000341|−.000399 ± .000132|
|Fixed|Fixed|−.001433 ± .000935|−.000539 ± .000769|−.000668 ± .000394|−.000567 ± .000140|

Values are changes in ηℓ² with nominal 95% half-widths. Primary occupancies are 16,28,48 and secondary 80,128,224. Both adaptive spectra agree with [massless](fix-zero.dat) and [massive](fix-mass.dat) parent rows within the preset tolerance. Fixing the inner vectors alone leaves every mean positive. Freezing the outer projection changes the means to negative for both windows, with either local choice. At fixed inner vectors, freezing the outer projection shifts the primary estimates by −.004817 ± .003498 for A and −.002435 ± .001288 for B. Both paired intervals exclude zero without multiplicity correction. The nonzero secondary interactions in [the log](fix.log) warn against attributing the entire shift to a single projection.

**The original sign objection depends on the host prescription. The quantitative transfer still fails.** Even with both spaces fixed, the primary A interval [−.002368,−.000497] and B interval [−.001308,+.000230] miss the target. B includes zero. The near coincidence of signs in the fixed case cannot select this prescription as the physical regulator.

Across both windows the fixed/fixed median commutator drift is .04235 in A and .04213 in B. Across all 192 common-inner comparisons, no principal-root fallback was needed. The maximum relative skew residual was below 5×10⁻¹⁵ and the largest entropy change after congruence below 3×10⁻¹⁴ nats per real copy. No naive commutator replacement violated the uncertainty test in these cases (maximum d=1.922 rounded up). Passing that inequality alone does not make a replacement equivalent to changing coordinates. A harder independent test would select the entire observable algebra by a coupling to a fixed detector and compare responses rather than selecting a spectral projection by its fit to entropy.

## Replay

Use one CPU, C++17, Python 3.12, NumPy and SciPy. Run [fix-replay.sh](fix-replay.sh) with bash from a clean study copy. The script rebuilds both link and triangular-action helpers and invokes [fix.py](fix.py) on the same eight seeded orders. It compares all 384 score rows and the aggregate log at relative 2×10⁻⁶ and absolute 3×10⁻⁷. The two parent data files are used for comparison only. Raw columns are host j, rank choice (0=A, 1=B), inner count, outer and inner freeze flags, massless and massive single-real entropies, twice their difference, relative form drift, form alignment residual, entropy alignment residual, largest naive-swap frequency and fallback indicator. The final five columns are unused zeros for adaptive inner rows. Windows 0 and 3 in the aggregate correspond to the first and second triplets of counts.
