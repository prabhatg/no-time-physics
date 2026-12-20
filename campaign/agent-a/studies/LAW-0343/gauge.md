# Can null signals measure the magnetic vertex?

[Forecast](gauge-plan.md) · [Checks](gauge.py) · [Trial statistics](gauge.log)

**New test.** Four null rays can replace the timelike shortcuts of [LAW-0342](../LAW-0342/gauge.md) in a constant magnetic field. The correction has a calculable resolution cost. A candidate for strong-sector disorder gives a qualitatively different small-loop signal.

## Why the mass insertion needs a companion

In a flat background let $E=\delta(t-r)/(4\pi r)$, $D=\partial-iqA$, $P=D_0^2-\mathbf D^2$, and $K(y,x)=U(y,x)E(y-x)$ with straight transport U. As in the prior study, $P_y K=I+J$ with $J=(P_y U)E$. The radial transport equation removes the mixed derivative and U at coincidence fixes the delta source. Thus
$$
G=K(I+J+m^2 K)^{-1}.
$$
Products integrate over intermediate events. On finite causal regions bounded smooth coefficients give a retarded Volterra series, since the spatial integral of E at time t is t and repeated time convolutions have factorial denominators. Every term transforms by the endpoint frames. A neutral mass mixing must commute with the charge generator, hence nonzero mixing still enforces equal charges. Endpoint covariance alone fixes neither the magnitude nor the backreaction of a maintained field.

For uniform magnetic B along z, differentiation in symmetric gauge gives $J=(qB)^2 r_\perp^2 K/4$ on each displacement. A bare Wilson phase with only mass feedback gives **zero** at m=0 at coincident spatial coordinates and T>0. The quadratic contribution from $-KJ$ instead uses two null legs meeting at $r=t=T/2$. The zeroth-field convolution there weighs directions uniformly with total mass $1/(8\pi)$. The two collinear spatial legs enclose zero flux. Therefore the coefficient of $(qB)^2$ is $-(1/8\pi)(T^2/16)(2/3)=-T^2/(192\pi)$. In the normalized trace of a commuting SU(3) background along $\mathrm{diag}(1,1,-2)/(2\sqrt3)$ the coefficient gains a factor 1/6. The following experiment tests the *single insertion* only. Higher multiple insertions also contribute at finite B.

## A quadrilateral made entirely of future null transmissions

For a ray $u=r(1,\mathbf n)$ from x to y choose a reference $v=\delta(1,\mathbf m)$. The source at $x-v$ sends equal coherent arms via x and via $y-v$, both arriving at y. One arm follows v then u. The other follows u then v. The transports acquire the same endpoint frames. Their relative phase is the flux of the parallelogram. With $\beta=|qB|\delta r$ and $C=(\mathbf m\times\mathbf n)_z$ the balanced destructive-port probability is
$$
p_\beta=\sin^2(\beta C/2).
$$
The observable estimate of $J/K$ is $3p_\beta/\delta^2$ averaged over independent isotropic reference directions. Indeed $\mathbb E_{\mathbf m} C^2=|\mathbf n_\perp|^2/3$. The limit is exactly $(qB)^2r_\perp^2/4$ and the observer needs no magnetic axis. The same procedure for a divergence term in a varying field would need additional phase information. The test uses an external coherent reference sent early enough for the comparison, a common frame, parallel rays, equal optical lengths in each arm pair, and the span δ. It cannot assign arbitrary extra neighbors to an unmodified random order. The flux comparison can be multiplied into the carrier at y before the final hop, assuming ideal timing and no disturbance. It does not establish autonomous dynamics or a positive state in the presence of measurement feedback.

## Exact direction and shot errors

Condition on the intersection sphere of the two null legs. For uniform independent directions, C has the law $\sqrt{1-z^2}\,w$ with independent uniform z,w on [−1,1]. Then
$$
\mathbb E C^{2k}=\frac{4^k(k!)^2}{(2k+1)!(2k+1)}.
$$
Put $d(b)=\mathbb E p_b$. A ratio to the desired quadratic tail is $R_b=18\hat p_b/b^2$ where the hat is the dark fraction in M ideal binary shots. The denominator b is supplied to the evaluator only. The mean is $1-b^2/25+O(b^4)$ from the moments. For one direction pair,
$$
\operatorname{var}\hat p_b=d(b)-d(2b)/4-d(b)^2+d(2b)/(4M).
$$
Thus one-shot relative standard deviation of the average over N directions grows as $\sqrt{18/N}/b$ in weak fields. Noiseless access to the conditional probability instead gives variance $29/(25N)$ for the ratio as b tends to zero. These are additional errors conditional on the sphere, excluding field-sampling variance elsewhere.

A two-span reading $(4R_{b/2}-R_b)/3$ cancels the quadratic bias. It uses both spans at the same directions with independent shot noise at each span, twice the measurements, and can be negative. Its covariance uses $\mathbb E(p_b p_{b/2})=[2d(b)+d(b/2)-d(3b/2)]/4$. The numbers below evaluate the moment formulas, with N=65,536 pairs and 32 shots **per span**. The final column is a single synthetic run. Errors are RMS around the target one.

|β|Direct mean|Direct RMS|Two-span mean|Two-span RMS|Two-span sample|
|---:|---:|---:|---:|---:|---:|
|.01|.999996|29.30%|1.000000|78.73%|1.51634|
|.1|.999600|2.96%|1.000000|7.88%|.94357|
|.5|.990051|1.22%|.999987|1.62%|.99282|
|1|.960806|3.95%|.999799|.879%|1.00338|
|2|.852437|14.76%|.996929|.633%|.99593|

At .5 the systematic error barely passes 1%, while both RMS errors fail. At .01 and one shot, all 65,536 direct trials were silent. The extrapolated sample mean was 14.6484 from a single nonzero half-span observation. The corresponding empirical sample SE for the direct arm is zero, misleading in this regime. No silences were excluded. The code includes all configurations and hashes of regenerated per-direction arrays. The direct integral over z checks the moment series numerically.

## Strong-sector rival and extra price

Free scalar exchange gives $1/(4\pi r)$ in the static massless limit, or $e^{-mr}/(4\pi r)$ with mass. No positive mixture with finite total mass rises linearly. The absence of confinement here motivates a separate holonomy test.

For an explicit rival, add independent singular center sheets at fixed time and fixed projected position $\mathbf a\cdot\mathbf x$ with isotropic unit normal $\mathbf a$. Take Poisson intensity $4\sigma/3$ in the time and projected-position plane, integrating over normalized orientations. A transverse piercing contributes a uniformly chosen nontrivial SU(3) central phase. Spatial loops at fixed time are unchanged almost surely. Relative charge and smooth spatial magnetic calibration alone cannot determine σ.

For a planar contour spanning time and a spatial displacement, let A be its temporal projected area magnitude. Projection onto a random normal contributes a mean factor 1/2. The expected count is $2\sigma A/3$. The mean per-piercing character is −1/2 in the fundamental and 1 in the adjoint, yielding $e^{-\sigma A}$ and 1 respectively. This gives a formal Euclidean rectangle diagnostic $-\log W/T=\sigma r$. Real-time dephasing alone does not derive this static energy. A reflection-positive continuation and dynamical account of the defects are missing.

**The null comparison sees the cost.** The parallelogram has temporal projected area $\delta r|\mathbf n-\mathbf m|$. At zero smooth field the additional fundamental dark fraction is
$$
\int_0^2 \frac{a}{4}(1-e^{-\sigma\delta r a})\,da
=\frac23\sigma\delta r+O((\sigma\delta r)^2).
$$
The inferred residual diverges as $2\sigma r/\delta$ even at zero applied magnetic field. At $\sigma r^2=1$ and $\delta/r=.1,.01,.001$ the dimensionless residuals are 18.58, 198.51 and 1998.50. This exploratory test excludes the thin-sheet completion **if** smooth finite residuals are required in that channel. A defect core or correlated distribution changes the prediction and costs additional physics. No claim about actual nuclear spectra follows.

Run `python -B gauge.py > gauge.log`. Durations and lengths in all these tests use background geometry, calibrated arm displacements and detector timing. The records determine the flux contrast. A fundamental metric reproducing all records remains allowed.
