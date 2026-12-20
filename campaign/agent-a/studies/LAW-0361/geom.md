# Can two clocks agree on duration and still disagree on shared marks?

[Plan](geomplan.md) · [Independent geometry code](geom.py) · [Trial results](geom.log)

**Yes.** Even two equal proper spans centered on the same event can share only half their expected counts. The result depends on the relative motion of the instruments. A separate measurement of a remote tip can expose the difference. This review used the target overlaps, with no main study results. I tested parallel motion first. The relative-boost result and added pilot were developed afterwards.

## A hidden motion with an exact answer

Use a flat 3+1 spacetime with signature +−−− and constant proper Poisson intensity. Put time in units of the common proper span T and distance in units of cT. The normalized overlap s is the common four-volume divided by π/24. The endpoints and light cones are supplied. Mark identities in a scored interior are unavailable.

Suppose the two diamonds have coincident centers and relative rapidity η ≥ 0. In the symmetric frame their axes have rapidities ±a with a=η/2. Write t for time, z for axial coordinate and b for transverse radius. In the quarter t,z ≥ 0, one boost gives both the larger absolute rest time and the larger absolute axial position. The condition for a point to belong to both diamonds is therefore
$$
t+z\le K=e^{-a}/2,\qquad
b^2\le 1/4-t\cosh a-z\sinh a+t^2-z^2.
$$
The other three quarters have the same volume. Integrate the transverse disk over the triangle. The two quadratic terms cancel by symmetry, giving
$$
s=96(K^2/8-e^a K^3/6)=e^{-\eta}.
$$
The script cross-checks this formula numerically up to η=5. Boosting both devices together leaves s invariant by preservation of order and four-volume. A relative boost changes s. In particular η=ln 2 (speed .6c) preserves both proper spans and gives exactly the same center-incidence and center-radar distributions as rest. Yet the common fraction falls from one to one half. If the interaction has no additional velocity dependence, all overlap-based predictions use the half-overlap law. Measuring a center shift and fitting either velocity or exposure to the joint signal would forfeit this check.

**One added observation.** In A's frame, the future tip of B lies at time $T\cosh\eta/2$ and radius $cT\sinh\eta/2$. The outgoing null pulse from A that just reaches it departs $Ts/2$ after the center. Use a calibration reflector at that tip, returned pulse identification, and the departure record on A. With a symmetric host of duration H let $d=T/H$, and let U be the order fraction from the initial host tip to departure. Then
$$
s=(2U^{1/4}-1)/d.
$$
This is also a direct prediction of how a Doppler reading should change the clock–field correlation. The measurement needs known co-centering, equal proper durations, continuous access to the calibration axis and a known null path. The host must include the departure, and the radar return can require a later gate. With H=3T, independent host streams of one million events each for d and U at η=ln 2 yielded .00260 RMS error and 2,048/2,048 successful interval decisions. This test does not address an arbitrary combination of offset and relative motion. The exact s here assumes a scalar shared weight on the entire intersection.

## Parallel axes with a displaced center

Let τ and r be the absolute time and distance of the offset in A's rest units. Overlap vanishes for $\tau+r\ge1$. If $r\le\tau$ and $\tau+r<1$, the later past tip and the earlier future tip enclose a diamond, giving $s=((1-\tau)^2-r^2)^2$. For $0\le\tau<r$ with $\tau+r<1$,
$$
s=(1-r)^3(1+r)-\frac{2\tau^2(1-r^3)-4\tau^3+(2+r)\tau^4}{r}.
$$
To see this, at fixed spatial point let x,y be its distances to the two axes. The intersection in time has length $[1-x-y-\max(|x-y|,\tau)]_+$. For $u=x+y$, $v=x-y$ the spatial volume element integrated around the axis is $\pi(u^2-v^2)\,du\,dv/(4r)$ on $u\ge r, |v|\le r$. Integrating first at τ=0 gives the spatial term. For τ below r, differentiating the time length subtracts the integral on $|v|<\tau$ up to $u=1-\tau$. Integrating that derivative gives the correction above. As a check, the evaluator also integrates intersecting spatial balls in time slices. Both calculations agree to 1e−8 on the test grid. Overlap decreases with either offset, since the time lengths decrease with τ and the ball intersections decrease with r.

### Three independent calibration streams

Use repeated identical calibration geometries, with no scored trial reused. Condition each pooled host stream on N uniform interior points. The evaluator places H=3T. The readers infer d from samples. They assume a symmetric centered host and identical durations and orientations transferred between preparations. No conditioning is imposed on the actual signal counts.

1. **Duration.** On the central line the order fraction of the inner diamond between A's two tips is $d^4$.
2. **Time offset and direct radius.** Let U,V be the fractions between each host endpoint and the marked B center, with the latter inside the host. The [incidence method](../LAW-0360/aperture.md) gives $h=(1+\sqrt U-\sqrt V)/2$, $\tau=|h-.5|/d$, and $r=\sqrt{h^2-\sqrt U}/d$. Noise can make the radicand negative. Clip it to zero. Squared radius is decreasing in both U and V. This direct radius only vetoes disagreement.
3. **Radar length.** A separate stream uses the two central-line marks for emission and return of a null signal reflected instantly at the B center. Their ordered past fractions E,D from the host start obey $r=(D^{1/4}-E^{1/4})/(2d)$. This is a distinct propagation experiment requiring a supplied path and two-way speed. Absolute meters and seconds are unavailable from the counts alone.

Use Clopper–Pearson intervals with .005 in each tail of each of the five fractions. The union bound gives at least 95% simultaneous marginal coverage per preparation, without assuming within-stream independence. Evaluate adverse corners, require the two radius intervals to intersect, and use the midpoint of the resulting overlap range from time offset and radar only when width ≤.02. The code stops if a duration lower bound vanishes. No such case occurred. This is a joint guarantee on erroneous declarations per preparation, without a conditional coverage claim among accepted declarations. Intervals use floating-point quantiles. The extra boost pilot uses the same tail convention for two fractions.

|Offset in units of T and cT|s|Qualified at 10⁴|At 10⁶|At 10⁸|Overlap RMS at 10⁸ before qualification|
|---|---:|---:|---:|---:|---:|
|Coincident|1|0|1,568|2,048|.000429|
|Spatial contact|0|2,048|2,048|2,048|.00000004|
|Time .159104|.5|0|0|2,047|.000266|
|Radius .266385|.5|0|2,048|2,048|.000164|
|Time .10 and radius .25|.463694|0|0|2,048|.000191|

Each cell uses 2,048 preparations with N events **per stream**. The maximum cost is 300 million calibration counts per preparation. At mean 64 per signal diamond, a host has mean 5,184, so about 19,290 independent replica hosts per stream are needed at that dose. Conditioning also needs exposure control. Single realizations with 64 counts do not support this precision. No wrong qualified midpoint occurred on the grid. All unqualified trials, point errors and coverage misses appear in the log. The most costly case does not indicate a universal lower bound. Better estimators could exploit the nesting of the radar intervals.

**Latency rival.** A reflector accepting .05T before the center and releasing .05T after it gives the same radar law as an instantaneous reflector farther away by .05cT. In the mixed case the true s=.463694 becomes an apparent .393600. The temporal offset and duration still agree in the population limit. The incidence radius exposes the mismatch in all 2,048 tests at one million events per stream. At 10,000 it fails to detect it, but no narrow interval qualifies. The latency rival matches the radar data, not the full incidence calibration. The hidden-boost rival above survives that calibration too.

## Locality limit and independent resources

Overlap is a volume statistic. A point carrier following a regular timelike trajectory has zero four-volume and almost surely samples none of the marks of a continuum Poisson sprinkling of finite intensity. A tube with nonzero cross-section, distributed couplings or separate collection routes must be specified. A diamond's final tip can receive a message from each mark, but a serial carrier cannot traverse two spacelike marks. A distributed reduction may work if local records commute and propagate to a common future with known delays. Using the number of collected messages as the input to a scalar formula would turn the intended independent response into classical count processing. The geometry audit does not supply a local dynamical implementation of that response.

The order measurements give relative durations and radii under flatness, constant intensity, known endpoints and reproducible geometry. The null speed, matter motion, synchronization assumptions and readout costs remain external. A metric with the same record statistics is fully compatible. A velocity scan through η=ln 2 at fixed measured center and proper duration is a separate falsifier for the full-volume model once the motion of the interaction itself is controlled.
