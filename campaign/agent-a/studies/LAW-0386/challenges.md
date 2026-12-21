# What survives when the calibration is challenged?

These are post-protocol tests on the [frozen study](https://github.com/prabhatg/no-time-physics/commit/18f58c5fb2a3ae18cacb14b00f7bbc6eeb337be4). They reuse its data. [Evaluator](challenge.py) · [Log](challenge.log) · [All 256 pulse scores](records.tsv)

## A second stable equation agrees at both ends and at one finite momentum

The [minimal repair](spectrum.md) is unique under pointwise minimality before slope normalization. Could a measurement of its infrared behavior, contact, light cone, two interior coefficients and one spacelike response select that rule? **No.** Here is a positive rival with exactly those readings, constructed after the main analysis.

Let $H=h_+/(1+A)$, so $K_1(z)=\int zH(s)/(z+s)\,ds$. On $[1/8,6]$ write $s=a+b\cos\theta$, $a=49/16$, $b=47/16$ and $0\le\theta\le\pi$. Change only this band by

$$H_{*}(s)=H(s)+\epsilon s^2(s+1)\sin(8\theta),\qquad \epsilon=3/10000.$$

On 188 intervals Arb checks $(2/1.04540-1)h>2\epsilon s^2(s+1)$ with $h>0$, using the inherited log series and $1+A<1.04540$. Thus $2H_{*}\ge h$ everywhere and $H_{*}$ is nonnegative. With the unit slope below, adding $2H_{*}-h$ to the signed equation and renormalizing by two realizes this rival in the nonnegative additive class. It gives up pointwise minimality. The half-plane sign argument survives every nonnegative mass shift. Beyond 8 the upward slope bound is unchanged and the total moment used in the gap estimate agrees. Inside the band the density stays positive. The new endpoints are locally Hölder continuous, sufficient for the Cauchy boundary value there.

For any polynomial P of degree at most six, the integral of $P(s)\sin(8\theta)$ against ds vanishes. After substitution, $\sin(8\theta)\sin\theta=(\cos(7\theta)-\cos(9\theta))/2$ is orthogonal to all the resulting cosine modes. Hence the difference moments of orders −2 through 3 vanish. Order −2 is a moment of the difference only. The individual integrals diverge at zero. These equalities give the same slope, contact, cone, interior constant and square-root coefficient, the same leading static moments S and Q, and the same infrared expansion through order two including the log. The code separately integrates all six polynomial identities using exact Catalan moments.

Define $r=b/(z+a+\sqrt{(z+a)^2-b^2})$ for $z>0$. Divide $s^2(s+1)$ by $z+s$. Only the remainder $z^2(1-z)$ contributes. In the cosine expansion of $1/(z+a+b\cos\theta)$ the nth cosine integral on $[0,\pi]$ is $\pi(-r)^n/\sqrt{(z+a)^2-b^2}$ by the geometric series. Taking orders 7 and 9 gives

$$K_{*}(z)-K_1(z)=-\pi\epsilon z^3(1-z)r^8.$$

The response agrees at **z = 1** and differs by **+8.247489145 × 10⁻⁷** in K at z = 2. The propagator shift has the opposite sign. Arb evaluates the closed form and numerical angular integration cross-checks it. The first quadrature requested absolute tolerance 10⁻¹⁶ and triggered a roundoff warning. The replay uses 10⁻¹⁴. The precision claim comes from the closed form. No finite instrument resolution establishes uniqueness since ε may be arbitrarily small.

The same argument works for any finite list of positive spacelike calibrations $z_i$. Replace $s^2(s+1)$ by $s^2\prod_i(s+z_i)$ and choose a sine order exceeding the degree of that polynomial plus four. The orthogonality proof still covers moments through three. At any unlisted positive z the remainder is nonzero and the corresponding cosine integral has a strict sign. Compact support inside a positive band permits a sufficiently small perturbation. This is a non-identifiability result for finitely many such readings in the unrestricted class, with no objection to a separate dynamical selection principle.

## Removing the supplied redshift from the pulse

The [frozen estimator](reconstruct.py) infers D without p. Its final raw pulse nevertheless contains the known host redshift $2^p$, as in LAW-0385. The original score measures how well the inferred profile corrects a pulse already normalized by that reference. This qualification leaves the separate relative clock and distance tests unchanged.

The new reader takes only matched pair counts, total count, five ordered probe counts and the number E of empty pulse shots. Neither the density nor the host label enters its score. Solve for D from the ordering fraction. Set $R=(M_3/M_0)^{1/D}$ and replace the supplied redshift by $R^{(D-4)/4}$. Cancel the common factor analytically to obtain

$$Y=\frac{4E}{8192\sqrt{\pi}}\sqrt{\int_0^1 6u(1-u)[1+u(R-1)]^{D-4}du}.$$

This remains conditional on the power family, fixed shot count, aperture and probe identification. The code independently inverts the order fraction and checks against a second calculation using the stored redshift and profile estimates. It repeats the missingness gates. Intervals are approximate Student 95% intervals over valid means. Success fractions include all preparations.

|Host and exposure|Reference used|Valid|Mean [95% interval]|Within 3%|
|---|---|---:|---|---:|
|Radiation, 2²⁴|Host|32|.9995 [.9911,1.0079]|24/32|
|Radiation, 2²⁴|Counts|32|.9993 [.9908,1.0078]|25/32|
|Matter, 2²⁰|Counts|18|.9272 [.8655,.9889]|5/32|
|Matter, 2²⁴|Host|32|.9992 [.9808,1.0176]|11/32|
|Matter, 2²⁴|Counts|32|1.0000 [.9626,1.0374]|8/32|

The high-exposure matter mean still clears the forecast on its point estimate. The interval extends beyond both edges of [0.97,1.03]. The exact binomial 95% interval for individual success is [.1146,.4340]. Neither formulation establishes reliable single-preparation prediction. This pulse tests the direct link, independently of which continuum completion is chosen.

## Finite detector power under a specified background

With the [eight-record waveforms](tests.md), use independent Bernoulli trials and the leading response probabilities at coupling .005. Add the same absolute probability of a spurious count to each arm, treating signal and background hits as disjoint categories. Condition on the total hits under equal rates. The weighted-arm count then has a hypergeometric null distribution. Use a one-sided Fisher test at a conservative 0.00134989803163 threshold. Integer sums give the rejection region. Sum the alternative product binomial probabilities numerically through 150 hits per arm, with omitted probability below 10⁻¹².

|Background per shot|20,766 shots per arm|25,000|40,000|
|---:|---:|---:|---:|
|0|94.67%|98.24%|99.98%|
|.0001|86.58%|93.80%|99.79%|
|.0005|55.95%|69.11%|93.13%|

These powers test two finite state preparations. The shared response difference at opposite gaps cannot select between them. The calculation assumes independent trials, a calibrated phase and no unknown differential background. It cannot validate the continuum spectrum or bound the cost of preparing either state.

## Static interval correction and laboratory sensitivity

The original [static routine](https://github.com/prabhatg/no-time-physics/blob/18f58c5fb2a3ae18cacb14b00f7bbc6eeb337be4/campaign/agent-a/studies/LAW-0386/static.py) tested a rounded interval endpoint against 7. The comparison could skip the last completed cell [6.99825025,7]. The [corrected routine](static.py) carries the mesh identity through subdivisions, sets the final endpoint exactly and requires positive contributions from every completed cell. At r/L = 1 the new unrounded bounds to eight places are [1.21323756,1.34237379]. All [outward-rounded table entries](force.md) survive. The torque inequality uses separate moment bounds.

For the completed torque scenario the ceiling disappears if the Newton projection floor falls to $(.05+(.808+3.885772\times.0107)/.90)/2.699\simeq .3683$ fN m or below. The projection floor .49 fN m and gain envelope are sensitivity assumptions. The original paper reports an excellent Newton fit. The conditional calculation here supplies no detection.

## Review provenance

Two additional model reviewers saw the saved study, source and results. The mathematical reviewer checked the Fourier sign, gap bound and tail, and proposed a compact derivative perturbation preserving five moments. The explicit six-moment and finite-calibration construction above builds on that challenge. The physical reviewer identified the host redshift, the missing interval and the projection sensitivity. The record-only implementation and power calculation were then added, and the source rows were checked against Lee Table 11.4 and Appendix A.1. This is an open internal review. Independent Agent B replication remains pending.
