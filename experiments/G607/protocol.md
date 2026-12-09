# G607 · Independent mechanical pair forces for a color-singlet baryon and meson

## Registered question

The mechanical instrument takes an energy difference over two external distance marks. The ratio tests a prescribed additive Casimir pair potential in fixed singlets. Flux-tube geometry, gauge work and QCD baryon forces remain outside this model.

## Candidate and rival

At the registered separation apply the same radial potential derivative l. A baryon singlet gives a two-quark Casimir expectation −2/3, a singlet meson −4/3.

A pair force calibrated on a meson gives the same effective coupling to a quark pair inside a baryon.

## Instrument, calibration and limits

Calibrate the potential gradient with fixed separation marks and independent energy readings on the meson; use the same coefficient on a single marked baryon bond, holding other couplings fixed.

The device is a finite global SU(3) color-singlet contact model, using distinguishable quark slots and paired antiquark slots. A pair contact has supplied generator sum T_i^a T_j^a, with generator trace normalization 1/2 and antiquark generator −T*. A direct meson pair A and crossed pair B have overlap 1/3; D=(B−A/3)/sqrt(8/9) completes a two-state invariant space. The forecast works in invariant amplitudes; the apparatus diagonalizes the full four-slot tensor operator built from eight explicit generators. Apparatus access is restricted to invariant projectors and energy differences. Contact areas and any spatial potential are supplied. This tests color algebra in a toy model with prescribed interactions, without confinement or continuum QCD predictions.

## Held-out preparations and decision

Every configured preparation and channel is fixed in [design.json](design.json). Their numerical forecasts appear in [forecasts.json](forecasts.json). Calibration and control cases carry a role label there in the design. Each of the two model descriptions fails a channel if the absolute signed forecast-minus-reading difference exceeds 2 × 10⁻⁸ in that channel’s stated units. This deterministic numerical allowance is orders below the physically relevant changes; there is no estimate of laboratory uncertainty. All weighted configurations return by construction. A zero event probability records zero, with the issued preparation retained. The phase, torque or energy model is supplied for this simulation. Keep both descriptions if readings coincide.

T520 registered joint port and source-recoil readings on the same simulated shots. The measured covariance of 0.027073 motivates keeping the record of a finite electromagnetic mode through subsequent probes. B204 changes the supplied interaction to resonant exchange, giving a test in a different model class. This sequence uses independent numerical ensembles and does not reuse T520 shots.
T535's one-photon preparation gave a 0.9998278 field increment probability against zero for a rigid mode. This invites a direct test of whether that real or unread increment predicts the next material probe, and whether an apparent momentum impulse could have a classical random-direction explanation.
G598's biased emitter gave a second recoil moment of 0.68573703 against 0.17143426 for a mean-impulse substitution. A stochastic two-direction source still supplies the whole marginal impulse distribution. The next test intervenes on the field and momentum superpositions together.
The G599 field-erasure comparison motivates a mechanically different interferometer where phase-only, second-moment and distribution-shape evidence have different implications. The source in the grating apparatus is externally clamped.
The held matched-action gratings in T538 have the same quadrature −0.56673545. G600’s second mechanical moment 2.635808 also agrees exactly with the sinusoidal classical force. Test coherent free evolution and the fourth mechanical moment as complementary discriminators.
G601 separated the thin-grating and smooth classical force distributions with their fourth moments. Substitute the measured second and fourth moments jointly to ask if the inferred action survives an independently calibrated blur and an altered spatial period.
G602 separated matched grating actions only after adding a physical momentum and spacing standard; the single-pulse phase transfer is inherently limited. A dynamic electric link allows a different test, using local flux both as a stored source variable and as an independent energy record.
T540 held out positive and negative backgrounds from the neutral-link calibration. Retain that signed detuning in the next two probes: switch the voltage during transfer and inject a second charge into the unreset link.
G603's signed field calorimeter shows why a final matter arrival leaves information in the link. Open both coherent routes and ask whether the distinguishability of their field records alone predicts matter interference.
T541's ordered electric drive gave a signed dressed hopping quadrature 0.27892754, while averaging the voltage predicted 0.045386356. G604 also showed that leaving a field record weakens a matter fringe. Ask corresponding order and record questions inside a globally color-invariant singlet space, where pair projectors can themselves be noncommuting.
T543 found the direct and crossed meson singlet projections changed under a single two-quark contact. The next comparisons therefore probe ordered contacts, a representation tag, and the reversible phase left by its pointer, on singlet preparations.
The singlet projectors and their coherent echo test representation content only at supplied contact area. Ask whether independently marked mechanical work could distinguish two representations at the same spatial gradient.


## Replay

Run `./replay.sh` in this directory with the versions in environment.txt. The script first verifies the forecast against the frozen design and then writes the registered data, residuals, figure and report. Raw arrays use twelve decimal places; tolerances in protocol govern scientific scoring.

Model background: Generator convention and completeness: https://arxiv.org/abs/1912.13302.
