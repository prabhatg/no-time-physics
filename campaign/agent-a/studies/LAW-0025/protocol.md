# LAW-0025 · Prospective third-return transfer

**Agent A design, before calibration and before held acquisition.** This is one
prospective executed simulation if completed. It asks whether a third-return
mechanical record selects between two paths that T585's fourth-return timer and
terminal ruler cannot separate, and then predicts a signed spin reading on a
fresh cohort. It does not reuse T585's outcomes as a new count.

## Claim and nearest cases

The counting owner is Agent A. Route II has flight-period multipliers
(1, 1.12, .88, 1.12, .88, 1.12, .88, 1). Route III has
(1, 1.12, 1.12, .88, .88, .88, 1.12, 1). Both contain the same duration
multiset, reach the fourth floor return at 4.12 reference periods, end after
eight flights at the same time and horizontal position, and have the same
uniform-time height distribution. Their third returns occur at 3.00 and 3.24
periods. Their ideal fundamental signed coherences differ. The closest test is
T585/LAW-0024, whose fourth-return commissioning was explicitly restricted to
two other routes. T584 used stationary spatial moments and supplied rapid
mixing. T580 tested a persistent field against independent redraw. T571 added a
separate mechanical stage.

The apparatus is a software simulation of ballistic flights, independent
mechanical timers, an endpoint ruler and a Ramsey spin analyzer. The
intervention exchanges the order of otherwise identical flight durations. The
observable is all-issued signed spin X at the fundamental drive, predicted from
a separately issued third-return commissioning cohort. The primary rivals
assign the opaque mixture wholly to II or wholly to III. Both rivals pass the
fourth-return and endpoint controls. A general hidden-state wall law survives.

## Supplied dynamics and scales

The reference period is P = sqrt(8 h / g) = 0.2212382838 s from supplied apex
h = 0.060 m and laboratory gravity g = 9.80665 m s^-2. Within a flight of
duration D, z(s) = g s(D-s)/2. Every wall contact redirects a fixed total speed
of 2.000 m s^-1. The apparatus does not model the actuator, finite wall recoil,
heat or reset. A supplied longitudinal gradient 0.76077 microtesla/m is
modulated at harmonic n of 1/P. The supplied neutron gyro magnitude is
1.83247e8 rad s^-1 T^-1. Uniform drive phase makes the route coherence J0(a),
where a = |gamma G sum integral z(t) exp(i 2 pi n t/P) dt|.

Visibility is .90 and spin detection efficiency .98. The clock, flat spatial
metric, gravity, initial energy, gyro scale, field waveform and analyzer phase
are all external inputs. This test neither derives an interval unit nor fixes
absolute hbar, c or Newton's G. The field-gradient symbol G is unrelated to
Newton's constant.

At nominal calibration the third returns are 0.66371485 s and 0.71681204 s,
separated by 53.09719 ms. The fourth return for both is 0.91150173 s. The common
terminal position under the supplied redirect law is 2.95089148 m. Before
visibility and efficiency, the fundamental signed coherences are approximately
-0.186249 for II and -0.011505 for III. The expected all-issued readings are
-0.164272 and -0.010147. At equal mixture the candidate predicts -0.087210.
The second-harmonic all-issued values are +0.813816, +0.859896 and +0.836856.

## Separate commissioning and held cases

The independent apparatus commits one secret route-II fraction in [.20, .80],
a seed and a 256-bit salt before any acquisition. A distinct spin-insensitive
commissioning cohort issues 20,000 mixture M2 particles. Two third-return gates
have half-width 10 ms, Gaussian timing width 5 ms and .97 detection efficiency.
The aggregate fields are gate_II, gate_III, outside, miss and issued. Every
event is retained in a compressed symbol record. The predictor inverts both
gates' acceptances and leakage to infer the route-II fraction. Only that
commissioning record may be opened before the numerical forecast is public.

The independent commissioning subsequently returned 7,842 II-gate records,
10,682 III-gate records, 895 detected outside both gates and 581 misses from
20,000 issued trials. Under the frozen gate model, the inferred route-II
fraction is 0.423343 +/- 0.003633. Before any held record, the ordered-route
forecast for all-issued M2 signed X is -0.075381 +/- 0.006575 at the
fundamental and +0.840386 at the second harmonic. The all-II rival predicts
-0.164256 and the all-III rival -0.010135 at the fundamental.

After the public freeze, the evaluator may issue:

- 30,000 fresh M2 spins for each of filters n=0,1,2 and axes X,Y
- 10,000 third-return timer shots for each of II, III and M2
- 10,000 fourth-return timer shots for each pure route II and III
- 10,000 endpoint-ruler shots for each of II, III and M2

The held total is 260,000 issued trials. Missing spin contributes zero to
(plus-minus)/issued. Every timing and ruler loss remains in its issued
denominator. Separate destructive cohorts never provide several returns from
one particle. Exchangeability across cohorts and the two-route family are
therefore supplied assumptions.

## Calibration covariance

model.py fixes the full nuisance model before commissioning. Shared Gaussian
standard uncertainties are gradient .3%, apex .04%, gravity .003%, drive
frequency .003%, floor speed .001 m/s, analyzer zero .003 rad, visibility .004,
and spin efficiency .001. The third timer has efficiency .97 +/- .001, width
5.0 +/- .1 ms and common zero 0 +/- .25 ms. The independent fourth timer uses
the same numerical uncertainty magnitudes with its own efficiency, width and
zero. The ruler has efficiency .97 +/- .001, width 5.0 +/- .1 mm and common
zero 0 +/- .5 mm. A fixed scrambled Sobol sample of 4096 propagates all common
nuisances. Conditional multinomial covariance for each issued categorical cell
is added to the shared calibration covariance. The commissioning binomial
uncertainty in mixture fraction is common to every M2 prediction.

## Frozen decisions

The primary coordinate is M2 all-issued signed X at n=1. Each model is rejected
if its squared standardized residual exceeds chi-square(1)'s 99% cutoff
6.63490. The candidate, all-II rival and all-III rival receive their own frozen
mean and variance. The six M2 spin coordinates provide a separately reported
joint check with 99% cutoff 16.81189. The full 31-coordinate apparatus check has
99% cutoff 52.19139. These separate decisions do not have simultaneous 99%
coverage.

The fourth-return null requires each route's all-issued in-gate fraction above
.90 and their absolute difference below .02. The ruler requires each II, III
and M2 in-gate fraction above .90 and maximum minus minimum below .02. Failure
of either control invalidates the intended indistinguishability claim even if
the primary spin statistic passes. Report the second harmonic even when all
three models survive it. Preserve all misses, outside-gate records, failed
controls and the committed route fraction. No laboratory or empirical claim
follows from this simulated acquisition.

For cross-runtime replay, verify the SHA-256 of each uncompressed event stream
and compare its decompressed symbols and exact aggregate integer counts. Gzip
container bytes are not a portability requirement because zlib implementations
can differ. Forecast and score arrays use documented numerical tolerances after
checking labels, shapes, positive definiteness and every pass/fail decision.
