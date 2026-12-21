# Separate tests of duration and distance

[Reader](records.py) · [All counts and quantiles](records.log) · [Earlier pulse](../LAW-0388/records.md) · [Forecast](protocol.md)

With N expected events per trial, divide the Poisson sample equally in expectation between exponent calibration and count readout. Use 100,000 independent preparations per budget. The simulator generates the exact marginal pair-count, nested-increment and split-lens laws on the specified hosts. It does not materialize billions of vertices. The positions and host are withheld from the primary reader. Preparation tags and coevality are supplied.

In the power family $a(t)=(3t)^p$, $D=4+4p$ and past fraction $F(t)=t^D$. Invert half the observed comparable fraction of disjoint pairs for $c(D)=\prod_{j=0}^3 (D-j)/(2D-j)$. For ages $1/3,4/9,5/9,2/3,.72$ read the nested predecessor counts divided by total and take their $1/\hat D$ powers. Preserve visibility and monotonicity checks. Score the first gap relative to the first-to-fourth span, true ratio 1/3. The distortion host has four-volume density proportional to $(3t)^8+(3t)^{12}$ with $F=w t^{12}+(1-w)t^{16}$, $w=.04342121$ after volume normalization. This corresponds to an evolving effective power. The observer still fits one exponent.

For the ruler use equal ages T and true separation d=.8 in generating the data. In each power component the common fraction is $J_D=(T-d/2)^{D-1}(T-d/2+Dd/4)$. Split counts into common, two private and remainder cells. Estimate T by inverting the pooled marginal and d by inverting J. Mixtures combine the two J values linearly with weights w and 1−w. Each distance trial has its own pair calibration. The early T=.5 and late T=.6 observations are separate experiments. Primary streams use [389,host,log₂N] with 5 or 6 appended for lenses. Missing, empty and unusable records count as failures.

|N|Matter gap median absolute error|Drift gap median|Late ruler successes, matter|Late drift, single power|Late drift, exploratory triple|
|---|---:|---:|---:|---:|---:|
|2²⁶|1.4148%|6.036%|72,535|0|0|
|2²⁸|.7053%|3.371%|91,084|0|0|
|2³⁰|.3540%|2.530%|99,796|0|58,424|
|2³²|.1764%|2.497%|100,000|0|85,143|

**Duration.** For fixed nonzero fractions the binomial and Poisson errors are $O_P(N^{-1/2})$. Their inversion has bounded derivatives locally. The four matter medians give a log slope −.50023. At $2^{30}$ the central 80% of signed errors is [−.665%,+.681%]. The earlier .243% was a 32-trial median. The previous large replication gave .3537%. A material transition clock would be an independent test only with an invariance premise. No identification of proper time from a dimensionless relative gap follows.

**Distance.** The earlier wide ruler gets zero successes across all eight host/budget cells. Even at $2^{32}$ it is empty 94.77% of the time in matter. At the later epoch drift spoils the one-power fit despite 99,462 visible readings in the largest sample. Its infinite-exposure estimate is .721008, a −9.874% error. Its clock has a −2.509% limiting gap bias. Wider exposure cannot remove either bias.

## Exploratory repair after the failure

Give the receiver the two candidate basis powers 12 and 16 but no mixture weight. For a uniform event X, the probability for k independent companions all to precede it is $E[F(t_X)^k]$. Conditional on component i the normalized event-age distribution is Beta$(D_i-3,4)$ since the spatial section supplies $(1-t)^3$. For $k=1,2$ the observable moments are
$$ p_k=\sum_{i_0,\ldots,i_k}\left(\prod_j w_{i_j}\right)\frac{\mathrm B(\sum_j D_{i_j}-3,4)}{\mathrm B(D_{i_0}-3,4)}.$$
The quadratic $p_1$ has **two** admissible roots .04342121 and .70275550 at the population value .051096028. Thus even infinite pair calibration cannot select a profile here. The two fork probabilities $p_2$ differ, .009453595 against .009567164. Measure both indicators in disjoint triples using the same expected event budget. Count the first companion before X and, among those successes, also the second before X. Choose the root with closer fork frequency, clipping an out-of-range sample to the feasible interval and a negative discriminant to zero. Invert the mixture F and J with the selected weight. Seeds [389,123,log₂N].

Wrong branches fall from 1,541 to 2 to 0 to 0. Sparse common events still dominate at low cost. At the largest exposure, 99,392 are visible and 85,143 of all preparations meet the .03 criterion (binomial SE .00113). The exploratory gain uses extra **structural information** and a different count statistic. It does not establish arbitrary-profile reconstruction. A metric generating the same joint record law gives identical errors.
