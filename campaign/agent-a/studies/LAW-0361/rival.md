# Which part of the clock prediction needs joint Poisson increments?

[Independent plan](rivalplan.md) · [Numerical evaluator](rival.py) · [Results](rival.log)

I received the proposed laws and the earlier full-overlap scores. I inspected the 0360 cross-check before designing the attack. I implemented the memory alternatives without the 0361 evaluator. The strongest conclusion cuts both ways. **The signs at half overlap are robust even under arbitrary dependence, but their precise magnitudes need more than two Poisson streams and all their cross covariances.** None of the attacks changes the single-instrument response conditional on the marks.

## A rival with temporal memory

Normalize the run length to one, with clock and probe counts A and B each of mean 64. At half overlap let the early half have common count C and private counts a,b, all independent Poisson of mean 16. In the late half sample a fresh jointly Poisson pair of marginal means 32 and common mean 32U. The reference sets U=½. Let h(n) be the sign of n−16 except that h(16) is set to .329652571… by requiring zero expectation for a Poisson variable of mean 16. Try

* First memory has $2U=1+h(a)$. Reverse memory flips the sign of h.
* Product memory has $2U=1+h(a)h(b)$. Reverse memory flips the sign of the product.
* A separate global mixture uses a fair coin once to select identical or independent streams for the entire run.

Each stream in isolation is still a homogeneous Poisson process with exactly the same joint law at all its own observation times. Conditional on the early histories, each late marginal is unchanged. For any two time windows I,J the cross covariance is $32|I\cap J|$. Indeed correlations between early and late increments vanish by conditioning, and in the late half the covariance is linear in U with $EU=1/2$. In the product case even $E[U\mid A_{early}]=E[U\mid B_{early}]=1/2$ for the observed marginal histories, since the unobserved other private count is independent and has centered h. Thus the conditional expectation of the full B given the entire A stream is $32+A/2$, and conversely. All cross observations linear in one count and arbitrary in the other agree. The first memory preserves the conditional mean of A given B, but need not preserve the converse.

The price is a decision at the halfway boundary with private records and a controllable mixer. It requires causal access to those records before the late interactions, e.g. at a common apparatus followed by two outputs. It cannot be implemented this way between causally isolated regions. The mixture only needs a shared initial bit. These challenge the recording law when overlap is inferred statistically. If the instruments have independently verified access to exactly the same points in a fixed intersection of a Poisson measure, the rival changes that physical premise. At exact unit count correlation, equality of the counts holds almost surely by zero difference variance. Zero correlation alone does not generally imply independence. We keep both endpoint controls unchanged.

**When is the original law forced?** For jointly independent increments and homogeneous Poisson marginals the pair in a short bin has probabilities of double or higher marginal jumps of order the bin size squared. At half overlap its simultaneous jump probability is 32 times bin width to leading order, by the given covariance. The two private rates must then both be 32. Multiplying the independent bin generating functions and refining gives the unique joint generating function of three independent Poisson streams. Independent increments of each stream separately do not establish this premise.

## Size of the effect

Put $z=\exp(i\phi)$, $\sin\phi=3/64$, $w=1+(\xi/64)(u-1)$. Before weighting the first four coefficients of u by $(1,-9,16,-8)$, the generating function for the memory rivals is

$$
 E_{a,b}\left[z^a w^b\exp\{16(zw-1)+32[(z-1)+(w-1)+U(z-1)(w-1)]\}\right].
$$

Divide the weighted result by the product of the two single means and subtract one. The script uses analytical extraction conditional on a,b and checks it against Fourier evaluation on 32 points to 1e−10. The omitted private-count probability beyond 127 is less than 5e−69 per marginal. Fourier aliasing before normalization is at most 34 times the Poisson upper tail at 32 with mean ξ, since the clock has unit modulus. These are floating-point checks. At ξ=1 the responses are

|Law at half overlap|Real|Imaginary|
|---|---:|---:|
|Independent joint increments|.00192534|−.07620030|
|First memory|.00766662|−.07602248|
|First reversed|−.00375193|−.07642284|
|Product memory|.00200376|−.07625279|
|Product reversed|.00190637|−.07618858|
|Global mixture|.00206556|−.07629861|

The first reversed memory flips the **real** part with unchanged calibration. Turning the final phase analyzer by a quarter turn tests that component with the same apparatus, at the expense of imaginary-part trials. Doubling the phase per mark gives real parts .007717 and −.015435 for the baseline and first reversed cases. This needs a new calibrated phase. The 1e−8 comparison in the plan is numerical resolution, far beyond typical sampling errors.

## Why the signs resist the attack

This additional bound was developed after the attack. For any coupling of the two Poisson marginals put $s=\operatorname{Corr}(A,B)$, $g=\sin(\phi A-3)$, $v=f(B)/Ef-1$, $K=|EZ|$. The imaginary signal is $E[gv]/K$. Centering is exact. With $F(t)=e^{-t}(1-9t+8t^2-4t^3/3)$, set $d=\xi F'(\xi)/F(\xi)$. The one-stream correlations are

$$
 \alpha=\operatorname{Corr}(g,A)=8K\sin\phi/\sigma_g,\qquad
 \beta=\operatorname{Corr}(\mathrm{sign}(d)v,B)=|d|/(8\sigma_v).
$$

The first follows by differentiating the Poisson characteristic function, the second by differentiating the thinned mean at fixed retention. For the variances use the double-frequency characteristic function and the [two-thinning second moment](../LAW-0360/nonlocal.md). In the Hilbert space of centered random variables, the angular distance of two unit vectors is the arccosine of their correlation. By two triangle inequalities the angle between g and sign-adjusted v differs from $\arccos s$ by at most $\delta=\arccos\alpha+\arccos\beta$. Clip the endpoints to [0,π] and take cosines. The following outward-rounded numerical evaluations of the analytical bounds require no memory model.

|ξ|Sufficient s for the predicted sign|Allowed imaginary part at s=½|
|---:|---:|---:|
|¼|above .174396|[.0234408, .0441863]|
|1|above .093685|[−.0884035, −.0636254]|

Here $\delta<\pi/2$ and $s>\sin\delta$ suffices. The bounds use the **conditional instrument means** and independent readout noise given the histories. Correlated readout errors are outside the result. A simpler near-equality check in the log uses $|z^A-z^B|\le |z-1||A-B|$ and Cauchy–Schwarz against centered v.

## An additional measurement of memory

In a dedicated calibration replace the scalar by a second clock. Apply two independent Ramsey readouts per stream with phases restarted in the late half. Each ±1 outcome at count n has mean $\sin(\theta n-32\sin\theta)$. Denote the early outcomes X,Y and the late outcomes P,Q. Use fresh detectors with independent errors given counts. In the reference, $E[XPQ]=0$ and $E[(XY-L)PQ]=0$, where $L=E[XY]$ follows from the reference. The code evaluates both conditional expectations by the same early and late generating functions.

At the exploratory setting θ=π/16, L=.1909474. First memory gives .085521 for the first statistic. Product memory gives .038016 for the second. At a midpoint cut, Hoeffding bounds each one-sided error by .05 with 3,277 and 23,521 independent starts respectively, for the individual simple comparisons. This uses ranges of widths 2 and $2(1+|L|)$, includes all ideal starts and presumes a known reference L. At the original angle the corresponding sufficient counts exceed a million and 54 million. Loss, unknown offsets and multiple comparisons would need separate allowances. The split test challenges two memory alternatives. Finite control settings cannot establish independent increments against unrestricted memory.
