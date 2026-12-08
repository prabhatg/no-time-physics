# G83 · A stationary head can infer direction from two local interactions

Two heads calibrated to the same 80% forward write made different predictions for an incoming carrier from the other side. A two-zone head transmitted the correct reverse symbol on **88.0561% of monochromatic launches**. A symmetric one-zone head transmitted that symbol on **0%**. The two-zone head also delivered an exact forward–reverse or reverse–forward word with a blank tag on **70.7459% of all reference launches** and **75.1552%** on a held-out packet. No reverse or two-pass data entered the calibration.

## Mechanism and calibration

The carrier hops between adjacent sites with matrix element −1. Its contact Hamiltonian is a sum of site projectors multiplied by local material operators. In the first zone operator A couples a charged blank slot to a spent R slot. In the second zone B couples spent R and F slots. Both couplings are real, time independent and individually reversible. There is no input bit identifying which direction the carrier is travelling. An incoming forward carrier reaches the charging transition before the symbol-conversion transition. A reverse carrier reaches the conversion zone with a blank slot, on which that operator vanishes. Reflection, overlap, a finite transit phase and head motion limit this simple sequential picture. The calculation solves the complete scattering problem.

More explicitly, the position-dependent part is the sum over head positions s of |s⟩⟨s| times [g f₁(n−s) A + g f₂(n−s) B + 0.35 δ(n−11−s) I]. The two normalized eight-site profiles start at 2 and 13. The head can hop by one site and has an excitation gap of 0.24. The active section spans 24 sites. Its finite spatial extent and a common internal material mode spanning both zones are model inputs. In the ready sector A exchanges the battery excitation for the symbol, a pair of balanced rotor kicks and a spent-cell excitation. B reverses the symbol and rotor labels at unchanged energy. The explicit 108-state tensor construction closes exactly on the three predicted slot states. Its uncharged vacuum cannot write. The classical fixed geometry, coupling shapes and quantum action scale ℏ=1 are supplied.

Only the integrated strength g was fitted. At k=π/2, the first 80% crossing occurred at g=2.5192588121. A comparator with a single symmetric blank-to-F coupling met the identical target at g=2.2713126666. Outcomes below sum to 100% within each row and use all launches.

| Head and incidence | Transmitted blank slot | Transmitted R | Transmitted F | Reflected |
|---|---:|---:|---:|---:|
| Two zones, forward | 8.9177% | 8.1142% | **80.0000%** | 2.9681% |
| Two zones, reverse | 8.9693% | **88.0561%** | <0.000001% | 2.9747% |
| One zone, forward | 16.8480% | 0% | **80.0000%** | 3.1520% |
| One zone, reverse | 16.8480% | **0%** | 80.0000% | 3.1520% |

Turning off both write couplings left only defect scattering and gave zero symbols. Disabling just the second zone left the R yield near 88% in both directions and eliminated F. The full flux-normalized scattering matrix obeyed reciprocity. The reciprocal of a forward transition that consumes a charged blank starts with its corresponding outgoing material state. Launching a new reverse carrier at a fresh charged blank tests a different matrix element.

## What the receiver could read

Between encounters the same carrier and movable support acquire a channel-dependent phase on the 32-site return link. An ideal address increment selects the next charged slot. Each transmitted exit updates a degenerate travelling copy, read once at the final receiver together with a tag reset by a resonant swap. A first reflection goes into a separate monitored collector and ends that run. The reported probability is for a late, integrated blank-tag receipt with an exact word. G82 scored a finite gate and a particular interference output port, so its percentages have a different acceptance rule.

| Packet and actual route | Receiver reads correct word | Receiver reads opposite word | Other transmitted words | Reflected before delivery |
|---|---:|---:|---:|---:|
| Reference FR | 70.8145% | 1.09×10⁻⁹% | 23.3050% | 5.8804% |
| Reference RF | 70.6774% | 6.90×10⁻¹⁰% | 23.4437% | 5.8790% |
| Held-out FR | 75.2512% | 3.21×10⁻⁶% | 18.4393% | 6.3095% |
| Held-out RF | 75.0591% | 3.59×10⁻⁶% | 18.6412% | 6.2997% |

The packets have momentum centers π/2 and π/2−0.22 and widths 0.07 and 0.12, truncated at three widths. The preregistered 30% all-launch joint yield and 95% conditional accuracy for FR/RF both passed on each input. With equal priors the predicted wrong-word probabilities per launch were 8.91×10⁻¹² and 3.40×10⁻⁸. These small tails are numerical predictions of the ideal model. The separately propagated finite packet verifies aggregate single-pass probabilities to about 8.1×10⁻⁵ absolute and does not establish that experimental error floor.

A single crossing versus a forward–reverse–forward retrace gave pooled correct joint probabilities of 68.5923% and 73.1849%. A receiver has only the three physical slot values. On **0.5259% of reference FRF launches** the last two slots were blank and the receipt matched a single F. Arrival on a known route is available to the evaluator only. Classifying by a hidden string length would miss this failure.

A supplemental equal-path recombination summed over all transmitted words, including ambiguous ones, and both support states. Its reference FR/RF visibility was 12.50% with ordered writing, 98.10% with the one-zone comparator and 99.997% with the writing disabled. The held-out ordered visibility was 9.23%. The residual coherence includes unresolved common records. This diagnostic assumes a phase-matched external combiner.

## Where the energy went and what both gravity probes predict

A prepared three-slot bank contains 0.75 model energy units. Each committed symbol consumes 0.25 and deposits 0.0625 in each of four places: the symbol, rotor A, rotor B and the spent cell. No unspent slot is discarded from the balance. On equally weighted reference FR/RF runs, including reflected launches, the mean fuel depletion was **0.436959** for 1.74784 committed symbols. The two opposite rotor means were −0.16504 and +0.16504 momentum units. The independently movable support gained **0.017715** kinetic energy from the carrier; it gained 0.014103 in the dark control. The held-out bank depletion and support gain were 0.444590 and 0.019059. All spent rotor and head excitation energy enters the field calculation.

| Stationary enabled-minus-dark gravity prediction, model units | Probe at −24 | Probe at +24 |
|---|---:|---:|
| Two zones, reference | **−1.86919×10⁻¹⁰** | **−3.62281×10⁻¹⁰** |
| Two zones, held-out | −4.62185×10⁻¹⁰ | −7.94790×10⁻¹⁰ |
| Forward-matched one zone, reference | −1.18692×10⁻⁹ | −1.90342×10⁻⁹ |

The probes read the settled field after the entire packet has been collected and the signal has reached the probes. The energy of each carrier channel is 3−2cos(k) minus the final support excitation. Accepted and reflected carrier energy and their 0.8-unit tag deposits enter distinct fixed calorimeters. Common preparation costs, initial support masses and source depletion cancel against the identically prepared dark assembly. Depletion and the remaining carrier energy were computed before averaging. For the reference two-zone pair the integrated source difference closed to 1.5×10⁻¹⁵. Numerical metric differentiation agreed with both direct probe shifts to within 4×10⁻¹⁸ in that case.

The stationary calculation inherits G82's weak-field coupling, mirrored axial geometry and zero residual axial stress after thermalization. The calorimeters and guide absorb stopping impulses; their settled deposited energies are included. Microscopic heat flow, mechanical stress during reflection and transients during capture are outside this comparison. These are model predictions, not laboratory measurements.

## Reproduction and limits

The archive gives the full per-branch distribution for early reflection and successful transmission, including the support channel, per-word confusion matrices and both gravity-head sector sums. A direct transfer-matrix solver and a retarded lead solver agreed within 1.7×10⁻¹⁵ in scattering amplitude at the audited momenta. Doubling packet quadrature from 32 to 64 points changed the reported matrix probabilities by less than 4.0×10⁻¹⁵. A supplemental 3,072-site propagation launched reference packets independently from both ends. Its largest single-pass absolute deviation was 8.08×10⁻⁵. Lean and Z3 checked the order-dependent action of the two local generators and fuel balance; the scattering and probe results are numerical.

The result explains how the order of two stationary carrier–material interactions can encode incidence direction. Address advancement, collection, travelling copies and the final tag swap are supplied. The experiment gives no independent derivation of those operations, a fundamental time variable, or gravity from the Hamiltonian.

**G84 question.** Can a local powered head advance exactly one slot on a completed write and leave the address unchanged on a failed or reflected passage? Remove the return-link address increment, test F/FRF and FR/RF without giving the receiver a pass count, and charge the address mechanism's depletion and recoil to both probes.
