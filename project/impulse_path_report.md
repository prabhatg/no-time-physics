# Measuring an emitter’s path through a radiation-pressure kick

A single pair of endpoint readings overestimated the path of a recoiling emitter by up to **1.416%** during the cavity round trip containing the kick. Sixty-four original-energy tagging intervals reduced the worst error to **0.397%**. With 64 brighter intervals and a detectable pair emitted at the collision itself, **all 87 driven cases were within 0.1%** at both follow-up resolutions. The finest run’s worst error was **0.0572%**. The receiver used event identifiers, paired arrivals and a fixed detection threshold. It had no velocity input.

## The observable and its limit

Each material emission sends two photons in opposite directions from the same place. One stationary receiver records the rightgoing pulse, the other records the leftgoing pulse. They match the source event identifiers. For successive matched events, the positive differences in their local arrival labels are Δu and Δv. Units set c=1. The path estimate is

$$
\widehat L = \sum_i \sqrt{\Delta u_i\,\Delta v_i}.
$$

Fixed propagation offsets disappear on taking differences. A uniform boost multiplies one difference by a positive factor and divides the other by the same factor. Each summand is the straight interval between two emission events in flat spacetime. Inserting an observed intermediate event can only reduce the estimate or leave it unchanged.

Two paths illustrate why an unseen kick matters. Endpoints with total (Δu,Δv)=(1,1) give an estimate of 1. A freely moving, inertial emitter between these endpoints accumulates length 1. An emitter that first travels through increments (0.9,0.1), then (0.1,0.9), has exactly the same endpoints, but accumulates 0.3+0.3=0.6. A pair emitted at the change of direction distinguishes the paths. No finite set of endpoint measurements guarantees a chosen accuracy against arbitrary unobserved kicks.

## Physical test

The source is the same finite charged-sheet material, local readiness circuit, internal cavity and thermal recapture rule as in the opposite-pulse reunion experiment. We used a cold 17-layer specimen, a recovered compressed 17-layer specimen, and a recovered 25-layer specimen whose central cavity started cold while its exterior was compressed. Four cells separate the rear and front optical mirrors. A stored probe is released through an embedded tag. Its first full return emits a marked anchor pair.

Prepositioned, independently energized drive heads respond to that anchor by sending a photon back to the rear sheet. The sheet reflects it with finite recoil. Each drive head is modeled as an incoming radiation boundary. Its received and outgoing fluxes at the sheet enter the energy and momentum balance. The head’s power supply and its later mechanical motion are outside the modeled specimen. The optical distance to the head orders the collision relative to the tags without specifying a laboratory firing time.

For each material we tested three drive energies, 0.03, 0.12 and 0.25, from either side at four offsets, 0.18, 0.37, 0.63 and 0.81 cold widths. A twenty-fifth drive sequence used one photon from each side. This makes 75 driven first-lap intervals, plus three undriven controls. Every intended impact occurred within the selected first lap. In the finer run they lay between 15.0% and 88.1% of its reference path length. The highest sampled rear-sheet speed was 0.801c. These are deterministic model conditions, and the multiple readouts for a given condition share its trajectory.

Physical tags embedded along the outward probe leg weakly reflect part of the probe. When that reflection reaches the rear sheet, a finite stored excitation powers the opposite pair. A drive collision can also trigger a pair with a distinct ID; this tells the receiver where to split the arrivals without revealing the velocity change. The base run installed 64 subdivisions and analyzed nested subsets of that same stream. Independent 1-, 4-, 16- and 64-subdivision hardware runs on four cold-specimen cases changed the actual first-lap path by less than 0.00010% relative to the 64-tag hardware.

The east and west relays retained their previous offsets, +1,600 and −1,500 cold widths in the original apparatus frame relative to the arming origin. Both photons of a pair must meet the original 0.005 threshold relative to the initial probe energy. A missing intermediate tag merges adjacent intervals. Endpoints must be visible. No reconstruction uses interpolation over a missing tag or a force law.

For the comparison value we integrated du/q at the emitting sheet, where q is its local mechanical plus-momentum divided by rest mass. The quadrature splits at every material/optical contact and at each impulse. The receiver reads separate files that contain pulse IDs, arrivals and energies. Its predictions were hashed before scoring against the mechanical reference. The independent reference uses the supplied metric and mechanical dynamics.

## The first lap is the hard interval

| Regular intervals used | Driven laps within 0.1% | Median error | Worst error |
|---:|---:|---:|---:|
| 1 | 24/75 | 0.513% | 1.416% |
| 4 | 24/75 | 0.392% | 1.154% |
| 16 | 27/75 | 0.164% | 0.893% |
| 32 | 42/75 | 0.089% | 0.639% |
| 64 | 48/75 | 0.061% | 0.397% |

These results use the original auxiliary pulse energy and the finer increment of 0.00125. The 64-interval configuration passed the looser 1% threshold in all 75 pushed laps. Adding the collision indicator at the original brightness brought the 0.1% pass count from 48 to 52. At large recoil, the dimmer photon sometimes fell below threshold. In the worst case, the collision mark itself was unavailable. Removing approximately one out of five ordinary intermediate tags by a deterministic ID rule lowered the 64-interval count to 42/75. Three undriven controls reconstructed even their single first-lap interval to within 0.000004%.

The kick contributes a smaller fraction of the accumulated length over a longer record. Over all eight laps, 32 original-energy regular intervals per lap already achieved 75/75 at 0.1%, with worst error 0.079%. The primary benchmark deliberately isolates the first lap.

## Spending a fixed energy reserve

After seeing the baseline threshold losses, we specified a follow-up with two brightnesses and two first-lap tag densities. The emitter uses fewer tags during the following seven laps to stay within the same 0.00013 rest-energy reserve. The bright setting emits 1.8 × 10⁻⁷ model energy units per photon in the rear sheet’s instantaneous rest frame, compared with 1.1 × 10⁻⁷ originally. The drive and detector threshold stay fixed. The emitter knows from the returning anchor that the drive protocol has begun. It receives no information about the exact collision location when choosing the regular tag spacing.

Twelve new configurations were specified before the follow-up was scored, with new energies and offsets and a different two-sided push. They supplement the original 75 and use the same three material types. The table gives results at increment 0.000625; each configuration was physically evolved with its own finite optical backreaction.

| Bright first-lap intervals | Collision pair included | Original cases within 0.1% | New cases within 0.1% | Worst error, all 87 |
|---:|:---:|---:|---:|---:|
| 64 | No | 53/75 | 8/12 | 0.3622% |
| 64 | Yes | 75/75 | 12/12 | 0.0572% |
| 256 | No | 75/75 | 12/12 | 0.0912% |
| 256 | Yes | 75/75 | 12/12 | 0.00365% |

At increment 0.00125 the four corresponding worst errors were 0.3616%, 0.0566%, 0.0905% and 0.00307%. For the two successful collision-marked settings the maximum eight-lap spend, including any impact tags, was 0.00004104 with 64 first-lap intervals and 0.00011016 with 256. Remaining scheduled laps used eight intervals per lap. Thus regular high-rate measurement and a local collision indicator trade against one another. This experiment directly tested a known drive window; it did not test advance detection of an unexpected disturbance.

For one cold 17-layer specimen, the strongest return from the eastern drive head arrived near the end of the lap. At the finest increment, the 64-interval bright collision-marked estimate was 2.065766 cold widths against an independently integrated 2.064586. The 256-interval bright collision-marked configuration gave 2.064647 against 2.064576. Its slightly different source path was evolved and scored separately.

## Numerical and formal checks

The two finest follow-up meshes changed the independent first-lap reference by at most 0.00105% over their common cases. The largest change in reported error was 0.000961 percentage points. The 0.1% verdicts in the bright follow-ups were stable across both meshes. The numerical floor matters when interpreting the smallest errors. The maximum fine baseline absolute residual in total energy or momentum was below 7.0 × 10⁻⁹ model units. The local drive-reflection balances closed within 4.5 × 10⁻¹⁶. Under a factor-1.25 boost of the full apparatus, port intervals transformed back within 1.9 × 10⁻¹¹ cold widths and the mechanical path agreed within 8.4 × 10⁻¹² in the three checked cold-specimen cases.

Z3 found no counterexample over positive real inputs to five statements: the upper bound under subdivision, its equality condition, boost invariance, and mass-shell preservation at each drive orientation. The code also verifies an analytic smooth-acceleration example with total rapidity change ln(3). For N equal proper-length intervals the fractional excess is sinh(z)/z−1, with z=ln(3)/(2N). The numerical and analytic results agree to roundoff. For a free instantaneous change from rest to 0.8c centered between equal proper-length halves, using only endpoints is 15.47% high; including the collision gives the exact path. The material sample also relaxes after the collision, which is why additional ordinary tags still help. The hyperbolic worldline underlying the smooth benchmark is given in [Preskill’s Caltech notes](https://preskill.caltech.edu/ph236c/Preskill_QFT_curved_spacetime.pdf#page=58).

## Scope and next question

The input to the reconstruction is the ordering and spacing of actual light arrivals against calibrated local null rulers. No universal clock schedules a pulse or a push. Flat light-cone geometry, receiver scales, detection thresholds, and material interaction laws remain inputs. The measured quantity here is the emitting sheet’s accumulated proper length. Predicting the four independent matter/light registers on a traveler/home flight was the preceding reunion test.

A next experiment would let a change in *local stress* open a short, bright tagging burst when the emitter has no advance notice of the push. The difficult cases would be disturbances that reach the rear sheet before a warning can propagate, or two impulses hidden in one ordinary tag interval.

## Reproduction

The archive contains the C++ material and interaction models, separate receiver and reference streams, two protocols, prediction commitments, numerical and SMT checks, scores at all resolutions, and plotting code. Use Python 3 with NumPy, a C++20 compiler, and a Z3 shared library. Matplotlib is used for the figure. The follow-up multiprocessing script assumes Linux fork semantics. From the extracted directory, replay the saved outputs with

```sh
export OPENBLAS_NUM_THREADS=1
python verify.py
```

To regenerate the experiment in a separate extracted copy, run

```sh
export OPENBLAS_NUM_THREADS=1
python simulate.py
python receiver.py
python score.py
python formal.py
python diagnostics.py
python followup.py
python refinement.py
python figure.py
python verify.py
```
