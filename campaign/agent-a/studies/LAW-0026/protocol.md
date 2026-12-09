# Protocol: linked fifth/sixth returns, spin and reset heat

Status: prospective; no held records or scores exist. Owner: Agent A,
LAW-0026, issue #48.

## Question

Can two linked local records on the same particle predict two independently
calibrated downstream readings--a Ramsey spin contribution and reset heat--when
all lower-order returns and the endpoint are matched?

Three eight-flight routes use the same multiset of flight durations and the
same endpoint.  Their long flights occur at positions A={2,4,5}, B={2,4,6},
C={2,4,7}.  They share the third and fourth returns, but have the following
fifth/sixth return pairs:

| route | fifth | sixth | ideal record |
|---|---:|---:|---|
| A | 5.24 P | 6.12 P | late, late |
| B | 5.00 P | 6.12 P | early, late |
| C | 5.00 P | 5.88 P | early, early |

The supplied scale is h=0.060 m and g=9.80665 m s^-2, so
P=sqrt(8h/g)=0.2212382838 s.  All routes end at 8P=1.769906270 s and the
supplied constant-horizontal-speed law gives the common endpoint 2.950891 m.
A separately calibrated endpoint ruler is read on every primary preparation.

## Instruments and acquisition

Two nonabsorbing timing pointers produce trits {early, late, missing}.  Pure
route controls calibrate detection efficiency 0.970 and conditional wrong-bin
probability 0.006 for each pointer.  Separate destructive commissioning cohorts
of 20,000 preparations read only the fifth or only the sixth pointer.  The
source mixture is inferred from those cohorts before the held forecast.

The same held particle then encounters a fundamental-harmonic Ramsey analyzer.
The route-conditioned signed X expectations, including the calibrated analyzer,
spin efficiency and pointer coherence, are frozen as A=-0.087681, B=-0.162307,
C=-0.126936.  Second-harmonic positive controls are A=+0.833670,
B=+0.804080, C=+0.818809.  Coil-off X/Y and fundamental Y are zero controls.

The two timing trits are jointly compressed and reset.  A separate synthetic
trit calibration fixes

    Q_reset = Q0 + xi k_B T H(B5,B6)

with Q0=0, xi=1 in the reported dimensionless heat unit k_B T per issued
preparation.  The held aggregate calorimeter uncertainty target is 0.0025 k_B T
per issue and must remain below 0.003.

Planned acquisition is 320,000 issued preparations: 100,000 primary; six
30,000-shot spin controls (coil-off X/Y, fundamental Y, second-harmonic X/Y and
one timing-window swap); and 40,000 endpoint-ruler controls.  Pure-route pointer
calibrations and the two 20,000-shot source commissioning cohorts occur before
the forecast and are not part of the held total.

## Frozen primary vector and denominator

The primary 13-vector contains eight joint-trit frequencies (all cells except
missing/missing), four signed-spin sums in the both-read cells divided by all
100,000 issued preparations, and reset heat in k_B T per issued preparation.
The ninth cell is fixed by normalization.  Every pointer miss, spin miss and
ruler miss remains in the issued denominator.  No complete-case denominator is
allowed.

The candidate uses one source route for all three instruments.  The
factorized-record rival replaces the joint trit distribution with the product
of its measured marginals while retaining the candidate spin transfer.  The
last-record-only rival matches candidate timing and heat but predicts Ramsey
spin from the sixth record alone.  An unrestricted hidden path controller is
not excluded and must be reported as a surviving rival.

## Covariance and decision

The forecast propagates commissioning mixture uncertainty and shared nuisance
uncertainty in the pointer efficiency/wrong-bin rate, route spin transfer,
analyzer scale, coherence, h, g, ruler and calorimeter calibration with a fixed
16,384-member deterministic ensemble.  Exact multinomial/spin sampling
covariance and the held calorimeter variance are added only by the scorer.
The registered primary statistic is Q=d^T C^-1 d with the fixed 99% cutoff
chi2_13=27.68825.  Pass means Q<=27.68825.  Rival rejection uses the same rule.
No component may be dropped after reveal.

Controls must pass their registered 99% marginal or joint limits.  A failed
control makes the primary result inconclusive, not a candidate pass.  Miss rates
are reported and tested against their calibrated binomial intervals.

## Randomness, separation and falsifier

Commissioning uses a public domain-separated deterministic seed.  Held
randomness is derived as SHA256(`no-time-physics|LAW-0026|held-v1|` plus the
immutable forecast commit).  The apparatus refuses a non-40-hex commit.  It
does not import the predictor, forecast or scorer.  The scorer never imports the
apparatus.

The candidate is falsified if the primary Q exceeds 27.68825 with all controls
passing.  Factorization is rejected only if its own Q exceeds that cutoff.
Last-record erasure is rejected only if its own Q exceeds that cutoff.  A heat
difference alone is not counted as a separate experiment.

## Supplied physics and limits

The simulator supplies a flat metric, P, Newtonian vertical flight
z_i(s)=g s(D_i-s)/2, local g, ideal wall redirects, horizontal speed, field
waveform, gyro scale, Ramsey/Bessel law, pointer response, entropy-to-heat law,
ruler and calorimeter standards.  The underlying harmonic phase amplitude is

    a_(r,n) = |gamma G sum_i integral z_i(s)
               exp(2 pi i n(t_i+s)/P) ds|.

Planck's constant is implicit in the calibrated spin law; c and Newton's G are
unused.  The test does not derive an absolute interval or length.  Success is
limited to this frozen three-route model and does not establish Maxwell,
Lorentz or Einstein dynamics.

