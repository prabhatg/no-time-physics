# What can be measured with neither seconds nor metres?

[Order experiment](order.md) · [Counting detector](recorder.md) · [Geometry forecast](finiteplan.md) · [Angular reader](angular.py) · [Output](angular.log)

## Time and length are separate targets

[LAW-0372](../LAW-0372/range.md) allowed a longer guide together with altered particle dispersion and a shorter photon marker delay. In a flat, homogeneous 3+1 comparison take two kinds of extra reading.

* For endpoint geometry, use [the tagged order](order.md). The integer counts of open intervals have mean $\nu\pi\tau^4/24$. Recover elapsed-time ratios by fourth roots. Reconstruct the squared invariant separation of two **incomparable** endpoints from the Lorentz Gram matrix of five earlier tags and the corresponding interval counts. This second reader can use no clock ticks at all. Its input still encodes timelike intervals and an assumed dimension. It estimates a spacelike interval rather than the length of a meandering track.
* For the actual path, [mirror.py](mirror.py) reuses the [unaltered generator](previous.py) from 0372. All 54 original ties persist. Add a passive prompt return along the same reciprocal path with fixed light speed and independently controlled local turnaround. Use X alone, compare open-interval count of the round trip against an independent reference prepared for the nominal round trip. A 1% longer guide multiplies the mean count by $1.01^4$. At a million expected events per reference the threshold $1.005^4$ classified 110592/110592 synthetic exposures correctly on each side. At 100 counts it classified only 61339/110592 on each side. The two identical totals at the low budget were checked with a different seed and did not stay equal. A free baseline latency .2 reduced by .02 times the nominal one-way length hides the longer echo again. This costs a separate calibration of the return hardware. The echo is a time-based test of the guide. The Gram test is independent of flight dispersion.

In the blinded four-class grid the prepared tick spans change by the inverse of 1.0002 and the endpoint length by 1.01, separately or together. With $2^{20}$ expected unit counts, 3820–3822/4096 cases per class pass the temporal test and 4087–4091 the spatial test. At $2^{24}$ both pass all 16384. The predeclared simultaneous lower success endpoint is .99810 per class. Tiny intervals can be empty and collinear anchors fail to determine a spatial angle. These are conditional success frequencies of synthetic experiments.

## From order to the decay variable

Can the recovered angle replace one of two energy readings? Tag O and A on the central inertial worldline and two timelike straight markers from O along the visible directions. Let P and R be endpoints with $O\prec P\prec R\prec A$. This geometry uses slower markers aligned with the hits. It needs a memory of each direction, a local rest frame and a repetition or deployment protocol. It does not assume the decay particles are slow. The tags and the two clock endpoints must be communicated to a common future reader.

Mark untagged Poisson events independently into seven equally likely classes. Use a distinct class in each of six open intervals OA, OP, PA, OR, RA, PR and the comparison clock. Thus even overlapping intervals can be sampled by independent Poisson totals. The unit count refers to **one** color. The simulation draws precisely these sufficient statistics, without materializing the full order. No count scale reaches the decoder.

Write $S_{ij}=\sqrt{N_{ij}}$ and $T=\sqrt{S_{OA}}$. Up to the common time unit,
$$
 t_P=\frac{T^2+S_{OP}-S_{PA}}{2T},\qquad
 r_P^2=t_P^2-S_{OP}.
$$
Repeat for R. The directional cosine and missing fraction obey
$$
 c=\frac{S_{PR}-(t_R-t_P)^2+r_R^2+r_P^2}{2r_Pr_R},\qquad
 s=\frac{e(1+c)/2}{1-e+e(1+c)/2},\quad w=1+s-e,\quad y=s/w ,
$$
with $e=2E_p/M$ the smaller visible energy fraction. The last identity uses missing mass zero and a parent at rest. If it is used to infer s, it cannot independently validate the missing mass. To test that hypothesis use both energies as in [recorder.md](recorder.md). The detector has an exact ambiguity even with angles. Opposite rescalings of the two energy odds preserve their product and a compensating detector response. One independent interior calibration fixes that one-parameter rival.

Test 12 interior kinematic points, 4 drift/stretch combinations and 1024 trials each. The reader uses the count ratios $t_{\rm clock}/T$ and $r_P/T$ relative to nominal ratios .15 and 1/16 with half-change thresholds. The marker radius is varied at fixed time independently of the second clock. The high-budget outcome was forecast. No random future change is predicted autonomously.

|Expected unit count per color|Clock correct|Radius correct|Angular bin and w cut correct|All correct|
|---:|---:|---:|---:|---:|
|10⁴|25619|35112|44286|16808|
|10⁸|49152|49152|49152|49152|
|10¹²|49152|49152|49152|49152|

The last two rows have maximum accepted y errors .001706 and .00001692. This interior grid cannot establish the far tighter requirement on an *integrated* detector response near the edges. A 2× linear rescaling with 1/16 the density preserves every count distribution. [A local rescaling rival](order.md) even hides both changes in separated patches if sampling varies. A fixed metric with the same record law remains viable. We obtain relative duration, relative length and angle in a specified class. The Lorentzian dynamics of the apparatus, causal tags, Poisson law, rest calibration and initial preparations are independent inputs. A thermodynamic arrow needs low entropy memory and is not implied by interval sizes.
