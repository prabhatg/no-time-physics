# What does a geometry detector see?

[Plan](conformal-plan.md) · [Independent implementation](conformal.py) · [Interval results and numerical diagnostics](conformal.log) · [Batches](conformal.dat)

**Summing all outcomes leaves the geometry prior intact.** Conditioning on a detector outcome can change the apparent volume distribution substantially. None of the channel responses transfers the proposed one-scalar coefficient on these finite orders. A further bound shows that even the small coherent effect of this particular reference disappears exponentially at zero gravity bias.

## Preparation and conditioning

Use the [event rule](plan.md) with one real species unless stated. Hold the geometry label p and its rank identification fixed in a common control register. A second, equal path bit selects either the isolated output (D=I) or the prescribed field circuit on p. This compares two preparations of the matter register. It does not mix p with a second randomly selected geometry. Write z for the overlap with the isolated output as bra. In the real Gaussian integral its matrix is

$$
B=\tfrac12(I+D^T D)+\tfrac i4(2I-D-D^T),\qquad z=\det(B)^{-1/2}
$$

with the root obtained by continuation from zero imaginary part. Each scalar pivot in complex symmetric elimination has positive real part because the real part of B is positive definite. Indeed an eliminated block acting on a complex vector chosen to kill its first components tests the real part of the Schur complement on the surviving vector. Multiply inverse principal square roots of **pivots**. The principal square root of the final determinant can choose a wrong sign. Check $z^2\det B=1$ by a separate determinant. A floating evaluator uses generalized eigenvalues of the imaginary and real parts of B, first checked against the interval evaluator. All integer rank coefficients and small matrices are exact before 160-bit Acb operations.

For S species the projected and rejected probabilities are $|z|^{2S}$ and its complement. In a separate experiment with zero phase offset, the bright and dark probabilities are $(1\pm\mathrm{Re}\,z^S)/2$. A second phase setting gives the imaginary component. These probabilities require initialized matter, a path qubit, coherent control of all gates, a common phase and identification, and a final path measurement. Keeping every output preserves the distribution of the old label. A device could use the detector bit to route later geometry, but that extra rule is a dynamical input.

## Same source in every channel

Use the uniform permutation prior tilted by $\exp(-\beta A)$, with $A=2n-2\sum f_k$ and $f_k=2^{-k}(1-2k+\binom{k}{2})$ on interior count k. Here β is a geometry weight parameter. The [two source profiles](conformal-plan.md) have uniform null marginals on a supplied unit square. Pure independent coordinate maps preserve the rank law. The average marked h has linear response $\int h^2=8192/33075$ at zero bias.

The integer moment method and the simulation coupling are adapted from [LAW-0338](../LAW-0338/conformal.md). Given p at t=0, let U,V be independent sorted samples of n uniform coordinates. Reweight by the conditional mean of $\prod_i(1+t h(U_i,V_{p_i}))$. The linear and quadratic coefficients are exact sums over individual sites and distinct pairs. With rising factorial notation and $i\le j$ starting at 1, use $E[U_i^a U_j^b]=(i)_a(j+a)_b/(n+1)_{a+b}$. Every permutation uses this same source for gravity, projection and coherent measurements. In each channel divide its sum by the bare partition function **before** taking the log. For z take the imaginary part of this log to test phase.

All first derivatives vanish. Reversing both ranks changes the sign of h and reverses the order. Up to permutation of indices, reversal transposes D and preserves the overlap. In fact $2B=(D^T-iI/2)(D-iI/2)+(5/4+i)I$. Interchanging the factors preserves the determinant, and the argument extends continuously while turning on the imaginary term. The interval calculations independently check the linear zeros.

|n|β|Bare log Z|Inclusive log probability|Projected log probability|Bright log probability|Phase of mean z|
|---:|---:|---:|---:|---:|---:|---:|
|6|.10|.002450 / −.036517|0 / 0|.018824 / .002782|.003890 / .000406|.007670 / −.001169|
|8|0|0 / 0|0 / 0|.046289 / .000766|.007699 / .000216|.014420 / −.000070|
|8|.10|.002166 / −.074428|0 / 0|.039033 / .007616|.006819 / .001090|.014548 / .000164|

Entries give coefficients of t² in + and − shapes. For n=8 the reference scalar would give .108403 / .108403 for the auxiliary Euclidean comparison and −.044347 / .044347 for the Lorentzian phase. All six channels, counting complements separately and including the phase and inclusive null, fail every one of the eight 20% comparisons across n=6,8 and β=0,.10. The benchmarks are deliberately risky transfer hypotheses. Detector probabilities need not be effective actions, and the branch state has no demonstrated continuum vacuum limit. No inference about a physical central charge follows. The [log](conformal.log) includes all n=4,6,8 comparisons. The two channels sum to one in either experiment on each permutation. Their log coefficients need not sum to zero.

## Equal prior for five or six events

Let $Z_n$ be the permutation **mean** of the chosen probability times $\exp(-.12 A)$ at size n. The odds of six over five after conditioning are $e^{-\lambda}Z_6/Z_5$. Propose the other size and a fresh uniform permutation. In Metropolis acceptance the ratio of permutation counts cancels the proposal correction. The two directed stationary fluxes agree across all 86,400 edges by taking the lesser of the two unnormalized point weights before permutation normalization. The code verifies aggregate balance numerically with relative error below 1e−11.

|S=2 channel|λ=0|λ=1|
|---|---:|---:|
|Inclusive|1.01506|.37342|
|Project|.56922|.20940|
|Reject|1.13254|.41664|
|Bright|.92406|.33994|
|Dark|1.22578|.45094|

With S=0, bright and project give the inclusive odds and their complementary events are impossible. The inclusive odds also agree with the S=0 result of LAW-0338. For S=2, the large departure from the earlier unnormalized prescription's 21.60 at λ=0 arises from changing the field law. The response to λ is fixed by the imposed number prior. There is no derived volume cost, duration or length unit.

## A bound on the survival of global coherence

The following post-score argument controls large n at **β=0**. It applies to the isolated reference. Nearby orders differing in only one event can retain much greater coherence.

Let k count the increasing pairs among the disjoint adjacent index pairs (1,2),(3,4),… in p. Each such pair is a cover with entry −8/9 in D. Removing the phase by the triangle inequality and then using the minor expansion of a Gram determinant gives

$$
|z|^2\le\det[(I+D^T D)/2]^{-1},\qquad
\det[(I+D^T D)/2]=2^{-n}\sum_{|X|=|Y|}\det(D_{X,Y})^2 .
$$

For each row subset X use the equal column subset and allow a further choice whenever an increasing pair has its later member in X and earlier member outside X. Independently replace the later column by the earlier one in any collection of these eligible pairs. The minor stays lower triangular since every shifted column is still strictly later than the preceding selected row. Each replacement contributes a factor 64/81 in squared determinant. Summing only these choices and averaging over uniform X, the eligibility events have independent probability 1/4. Hence the determinant is at least $(97/81)^k$. Integer determinants check the bound on every permutation of sizes 4,5,6,8.

For a uniform permutation these k ascents come from independent fair comparisons. At t=0 this proves

$$
\mathbb E|z|^2\le U_n=(89/97)^{\lfloor n/2\rfloor},\qquad |\mathbb E z|\le\sqrt{U_n}.
$$

There is also exponential suppression for both finite sources at $|t|\le.4$. Indeed $|f|<.8$, $|g|\le1$, so conditional on the sorted first ranks each second coordinate has independent density at least .36. Each disjoint ascent then has conditional probability at least $.36^2/2$ and the same argument bounds mean projection by $(1-(16/97)\,.36^2/2)^{\lfloor n/2\rfloor}$.

Even the *infinitesimal* coherent transfer vanishes. In unsorted coordinates the second score of the source product is $T=\sum_{i<j}h_i h_j$. By independence and centering, $\mathbb E T^2=\binom n2(\int h^2)^2$. Thus the coefficient of t² in either log port probability at zero phase is bounded in magnitude by

$$
\frac{\sqrt{U_n\binom n2}\int h^2}{1-\sqrt{U_n}}
$$

by Cauchy–Schwarz, linear cancellation and the lower bound on each mean probability. At n=512 this gives .001471, and at 1024 less than 4.83 × 10⁻⁸. The argument bounds neither the log of the rare projection probability nor the phase of an exponentially small complex mean. A nonzero geometry action tilt can change the probability of ascents.

## Numerical cross-check at finite deformation

At β=0 use twelve independent batches of forty orders. Pair source values 0 and ±.4 and signs using common uniform variates with conditional CDF inversion. Evaluate conditional channel probabilities directly. These averages do not count actual successful detector records.

|n|Estimated mean projection at t=0|Estimated magnitude of mean z|Effective size for projection out of 480|
|---:|---:|---:|---:|
|50|4.26 × 10⁻¹¹|5.83 × 10⁻⁶|204|
|80|9.73 × 10⁻²⁰|2.66 × 10⁻¹⁰|158|
|160|1.25 × 10⁻⁴⁵|2.72 × 10⁻²³|124|

For n=80 the estimated change of bright probability, averaged at ±.4 relative to zero and divided by .4², is (1.134 ± .213) × 10⁻¹⁰ and (1.015 ± .338) × 10⁻¹⁰ on the two profiles. At n=160 the same contrasts are (−4.06 ± 2.25) × 10⁻²⁴ and (−3.49 ± 2.47) × 10⁻²⁴. The half-widths use Student t with 11 degrees of freedom and are descriptive. The smallest observed importance effective size $(\sum w)^2/\sum w^2$ for projection among the larger draws is 54.6. It cannot rule out unseen rare cases. No finite-t log slopes are inferred. The scaled detector differences retain precision by subtracting the real overlaps before adding the common offset. A physical two-port detector would face shot noise of order one half per trial. Reaching an absolute error of 10⁻¹⁰ at one setting alone takes about 2.5 × 10¹⁹ independent shots for one standard error.

Run python -B conformal.py from the study directory, redirecting stdout to conformal.log. The [batch file](conformal.dat) records n, sign, t, batch number, batch means of projection, real and imaginary z and marked h, then sums of squared projection and |z|. The two t=0 ensembles use the same geometry draws. The supplied axes, phase convention, reference state and externally controlled readout remain physical resources. No independent duration or ruler follows, and a metric with equal records survives.
