# How much signal would a rank test need?

**Present sensitivity is inadequate for the specified alternative, even at the largest nominal LAW 0374 coupling.** In a complete two-source Eöt-Wash comparison with independent Gaussian errors, the rank-two alternative at that coupling is only 0.051 standard deviations from its closest rank-one impostor. Even an optimal test with five-sigma false-alarm control has power at most $3.74\times10^{-7}$ there. A solar measurement as well as better terrestrial sensitivity would change the conclusion.

[Local design](powerplan.md) · [Profile calculation](power.py) · [Enclosures](power.log). The plan hash before calculation was 2651a1d58146a67ba66e2019618951a69bf9990712f590d47e15125d7c1fcd5d. The published results were already known. This is a prospective power calculation using their error scales. No measurement is claimed to have been hidden from the literature. All quoted powers require the specified error model.

## Specify the alternative first

Use Earth and Sun as columns. The primary rows are Be minus Ti and Be minus Al. [Wagner et al., Table 3](https://arxiv.org/pdf/1207.2442) give standard uncertainties $(1.8,4.7)$ and $(1.3,4.0)$ in units of $10^{-13}$ on the dimensionless free-fall differences. Their summary includes statistical and systematic errors combined in quadrature. It does not supply the full four-channel covariance needed for this calculation. Use independent Gaussian errors as a design baseline and challenge the assumption below.

Withhold Be–Al toward the Sun. For nonzero first entry a single field predicts $M_{22}=M_{12}M_{21}/M_{11}$. With noise, fit **all** the entries with their uncertainties. Three observed entries with a free fourth admit a rank-one completion for generic data. Near a zero pivot, the prediction as a quotient is unstable. The distance test avoids this division.

Compare all means of rank at most one with two specified rank-two templates.

* A common entry magnitude A with signs $(+,+,+,-)$ in row order. There is no single separation scale for arbitrary rank-two signals. A second independent contribution can have arbitrarily small amplitude or nearly parallel charges.
* Start from $M_{ij}=2d^2 k_i q_j$ in the linear long-range limit and reverse the sign of the last entry only. This adds a rank-one disturbance confined to a single channel. It need not be a second physical scalar. Use the [LAW 0374 charges](../LAW-0374/force.md) with $q_E=0.28533517$, illustrative $q_\odot=0.28$ and $k_i$ the signed test-body charge differences. At $d=10^{-6}$ the unperturbed entries are $(-3.189,-3.129,-2.326,-2.283)\times10^{-15}$. At the earlier nominal ceiling $2.43590\times10^{-6}$ the withheld forecast is $-1.355\times10^{-14}$ and the rival gives $+1.355\times10^{-14}$. The ceiling is a reference from the original model. A general additional interaction would require its own bounds.

## A uniform false-alarm guarantee

Let D be the Mahalanobis distance from the observations to the rank-at-most-one set. For rows $(x_i,y_i)$ with standard uncertainties $(a_i,b_i)$ and common within-row correlation ρ, take the two rows independent. Profile each row's free amplitude on the line of slope t by generalized least squares. This gives

$$
D^2=\min_{t\in\mathbb R\cup\{\infty\}}
\sum_i\frac{(y_i-t x_i)^2}{b_i^2-2\rho\,t a_i b_i+t^2a_i^2}.
$$

At infinity the objective is $\sum_i x_i^2/a_i^2$. The script isolates every real stationary point of the rational objective by exact polynomial arithmetic, evaluates each interval with Arb and includes the point at infinity. It checks the common-error sign template against distance $\sqrt{2}A$ at unit noise. Let L denote D evaluated on the true alternative mean.

1. Under any null there exists a fixed true line. Projection onto its two free amplitudes leaves at most the norm of two standard normals after whitening and profiling. This holds even at the zero mean. Thus $P(D>c)\le e^{-c^2/2}$. For the one-sided Gaussian five-sigma tail $p=2.86652\times10^{-7}$ take $c=\sqrt{-2\log p}=5.48908$.
2. The distance to a set is 1-Lipschitz. The four-dimensional noise norm exceeds 3.09 with probability below 0.05. Thus $L\ge8.57908$ suffices for at least 95% power. This conservative criterion avoids assuming the fitted rank has a regular chi-square law at zero.
3. Any level-p test must also have size at most p at the closest null. The optimal simple Gaussian shift test against that one null has power $\Phi(L-5)$, an upper bound for every test valid over the composite null. Thus $L=5$ allows **at most 50% power**. For 95% power one needs at least $L>6.64485$.

For the equal-size alternative the smallest A with **mean separation five** is $1.546\times10^{-12}$. The minimum for 95% power at the specified false-alarm rate is bracketed between $2.054\times10^{-12}$ (necessary) and $2.653\times10^{-12}$ (sufficient, rounded up). At the allowed nominal coupling the second template needs about 168-fold smaller standard errors across all four entries to meet the sufficient criterion.

**Covariance stress.** Within-row correlations of −0.5 and +0.5 move the five-distance A to $1.523$ and $1.622$ in units of $10^{-12}$. For completely unspecified Gaussian correlations use the diagonal metric. The standardized covariance has trace four, hence largest eigenvalue at most four. Each projected noise norm is stochastically bounded by twice its independent counterpart by diagonalizing the projected covariance. Doubling both the rejection and sufficient separation thresholds is therefore safe. This requires $A\simeq5.305\times10^{-12}$ for the sufficient guarantee. The independent-error upper power limit does not apply to arbitrary nearly singular covariance. Unknown biases or uncontrolled drift fall outside these guarantees.

## Which experiments would help?

Each row below describes one separate design with the last entry reversed. The primary test was chosen in advance. No search over panels is assigned a joint significance. Values of d beyond the published bound indicate the signal shortfall. They extrapolate a linear template.

|Rows and coverage|L at earlier ceiling|d for L = 5|d sufficient for 95% power|
|---|---:|---:|---:|
|Be–Ti and Be–Al, published error scales|0.0513|2.40 × 10⁻⁵|3.15 × 10⁻⁵|
|Ti–Pt and Be–Ti, matched orbital errors|0.0740|2.00 × 10⁻⁵|2.62 × 10⁻⁵|
|Ti–Pt and Sr/Cs, matched errors|0.00000678|0.00209|0.00274|
|Sr/Cs and Yb⁺ E3/E2, matched errors|0.000000705|0.00649|0.00850|
|Ti–Pt and Be–Ti, improved Earth only|0.0790|1.94 × 10⁻⁵|2.54 × 10⁻⁵|
|Ti–Pt and Be–Ti, improved both sources|110|5.18 × 10⁻⁷|6.79 × 10⁻⁷|
|Both clock ratios at hypothetical 10⁻¹⁹ amplitude error|0.0000243|0.00111|0.00145|

* **Free fall.** Use $2.75\times10^{-15}$ as the rounded combined scale from [MICROSCOPE](https://arxiv.org/abs/2209.15487) for Ti–Pt. The matched solar channel is hypothetical. The improved design assigns $10^{-17}$ to Ti–Pt from the mission's upgrade discussion and $2.4\times10^{-16}$ to Be–Ti from a [20 mHz, 180-day differential sensor projection](https://arxiv.org/abs/2611.23897). Neither establishes solar performance. Assuming both levels for **both** sources gives sufficient power even at $d=10^{-6}$ under the conservative Gaussian covariance rule, which requires $9.61\times10^{-7}$. An Earth-only improvement leaves the solar errors dominant.
* **Clocks.** Compare slopes of log frequency ratios per $U=\Phi/c^2$ for the same long-range field. A matched Earth experiment would repeat co-located ratio measurements at two potentials separated by the same $1.65\times10^{-10}$ as the solar annual half swing. Remove universal redshift, control environmental changes and fit the solar phase separately. Assign the same error on each fitted slope as for the Sun. [Schwarz et al., Eq. 4](https://arxiv.org/pdf/2005.07408) give $5.2\times10^{-7}$ for Sr/Cs. [Filzinger et al., Eq. 10](https://arxiv.org/pdf/2301.03433) give $3.0\times10^{-9}$ on the inferred α slope, corresponding to $6.95$ times that uncertainty on the optical ratio. Use [0374's illustrative sensitivities](../LAW-0374/drift.md) $-66899/90000$ and $+0.003099$ respectively. The second depends on a speculative nuclear size contribution. At fixed α without that term the leading optical response vanishes. At the coupling ceiling the annual amplitudes are $4.08\times10^{-22}$ and $1.70\times10^{-24}$. The sufficient criterion would need a common fitted amplitude uncertainty of about $2.82\times10^{-25}$ or smaller. An equal error in one clock reading does not imply that uncertainty in an annual fit.
* **Charge stress.** Varying Sun q from 0.26 to 0.30 gives primary L between 0.0477 and 0.0550 at the ceiling. After the planned run, the [amplified trajectory](../LAW-0374/units.md) was also tested using $q'=q+44.879895(1-q)$ and its own ceiling $2.67568\times10^{-8}$. Its primary L is only 0.0316. Amplification tightens the composition constraint too.

A resolved departure would reject the assumed single separable response. It would not count particles. An instrumental disturbance can produce the same alternative. These estimates require external duration and potential calibration and a supplied distance model. A fundamental metric with matching records remains allowed.
