# A shared length predicts the probability of receiving nothing

[Follow-up](incidence-plan.md) · [Code](incidence.py) · [Intervals](incidence.log) · [Count distributions](incidence.dat) · [Geometry](curve.md)

In the direct scalar channel, hypothesize that the same length k sets the mass $m=\sqrt6/k$ and the intensity $\kappa=\gamma/k^2$. Use $\hbar=c=1$. Freeze $\gamma=1$ for the minimal trial. Assume independent Poisson predecessors with intensity equal to κ times the conformally transported massless Green measure multiplied by physical source volume. Keep a separate timelike tail if present. This is the direct term used for echo, clock, pulse and loop sampling. It describes one receiver per trial.

In the expanding flat patch of de Sitter, fix $a_o=1$. At comoving lookback r the source has $a_s=1/(1+Hr)$. The radial cone measure $r\,dr$ picks up $a_s^4/(a_s a_o)$, giving

$$
 \lambda(R)=\kappa\int_0^R\frac{r\,dr}{(1+Hr)^3}
 =\frac{\kappa}{2}\left(\frac R{1+HR}\right)^2,\qquad
 \lambda_\infty=\frac{\gamma}{2(Hk)^2}=\frac{\gamma}{12}(m/H)^2.
$$

This is the **entire** past cone within the patch. A source switched on at finite lookback or finite aperture only decreases the count. A comoving change of units gives the same total at each vertex. In a de Sitter epoch of N prior e-folds the factor is $(1-e^{-N})^2$. A preceding different cosmology can add other records. The convergence is specific to this weighting and patch. Minkowski space has infinite mean on its whole past cone.

At fixed $m/H=\mu$ the length cancels. Adjusting the mass to repair relic abundance while keeping μ cannot repair the record rate. Independent recursion gives a Poisson branching tree with expected generation sizes $\lambda_\infty^n$. Below one, the probability of reaching depth n is at most that expected size, so the tree is finite almost surely. Total size including the root has mean $1/(1-\lambda_\infty)$. Even discarding the Poisson assumption, the chance of any first arrival is at most the mean. Correlations between branches cannot fix a missing first edge at fixed marginal rate. Correlating the root with its environment can change that conditional rate, an additional hypothesis.

|μ|Mean|No first arrival|Expected size|Minimum relative SD|All three echo counts positive at HL=.1|
|---:|---:|---:|---:|---:|---:|
|.1|.00083333|99.91670%|1.000834|34.63|6.28e−16|
|.3|.0075|99.25281%|1.007557|11.53|4.58e−13|

The last column uses independent roots and mean $\lambda_\infty[.1/(1-.1j)]^2$ for $j=-2,0,2$. It measures availability, before any accuracy requirement. The [65,536 trials per parameter](incidence.log) include all empty outcomes, Wilson intervals, second-generation tests and critical and supercritical controls. At μ=.1 even the second generation was absent throughout the finite run. Its theoretical appearance probability is about $6.94\times10^{-7}$.

For any finite-variance nonzero-mean signal estimator W that vanishes on emptiness, Cauchy applied to W and the nonempty indicator gives
$$
 \operatorname{Var}(W)/(\mathbb E W)^2 \ge p_0/(1-p_0),\qquad p_0=e^{-\lambda_\infty}.
$$
For one pooled reading from n independent roots, 1% precision therefore requires $n\lambda_\infty\ge\log(10001)$. Ordinary Poisson counting needs $n\lambda_\infty\ge10^4$. The dense three-return experiment used a mean of 2048 at the center. That requires a rate multiplier **245,760,000** or **27,306,667**, respectively, at fixed k. A shared random environment can make extra samples less useful. The lower bound excludes a silent receiver reporting a predicted value from its prior. Local stored energy, externally arranged light paths and independent bulk measurements can provide additional information.

A constructive fork is to set the cone intensity by a separately measured discreteness density, or introduce and calibrate γ once. For a static spherical shell [measured at L to 2L](window.md) with mean F, the resulting transferable prediction is $\lambda_\infty=F/[3(HL)^2]$ in the same ideal direct channel. Unknown relative receiver efficiency, beaming, and new populations violate this test. Merely repeating trials on a fixed dead receiver is ineffective. The logical alternative of a fundamental metric with the same stochastic response survives.
