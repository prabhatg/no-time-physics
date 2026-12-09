# G602 · Recover an action scale from two mechanical moments across grating standards

## Registered question

Tests conditional identification in a model class. Marks of known momentum and length, and the assumed diffraction law, remain essential.

## Candidate and rival

Deblur with independently calibrated variance σ²; (M₄−3M₂²/2)/(k² M₂)=ℏ² for a sinusoidal thin phase grating.

A uniform classical sinusoidal kicker has the same phase scale and predicts zero excess.

## Instrument, calibration and limits

Calibrate momentum gain, spatial frequency k, and noise width using blank mechanical standards. Repeat two samples with equal z and distinct action units. The mechanical standard is supplied, not inferred from phase.

A short standing field pulse imprints exp(−iz cos(kx)), with z equal to the integrated potential divided by ℏ. One period is sampled uniformly. A momentum analyzer with separately calibrated impulse marks reads diffraction orders; its scale and the standing-wave period are external. A phase-controlled reference supplies the quadrature origin. The independent numerical apparatus samples the phase mask, applies Fourier propagation at 128 and 256 sites and reads momentum bins. The impulsive approximation, a plane input wave, ℏ, free kinetic energy and any wait between pulses are inputs. A free wait uses t in external clock units.

## Held-out preparations and decision

Every configured preparation and channel is fixed in [design.json](design.json). Their numerical forecasts appear in [forecasts.json](forecasts.json). Calibration and control cases carry a role label there in the design. Each of the two model descriptions fails a channel if the absolute signed forecast-minus-reading difference exceeds 2 × 10⁻⁸ in that channel’s stated units. This deterministic numerical allowance is orders below the physically relevant changes; there is no estimate of laboratory uncertainty. All weighted configurations return by construction. A zero event probability records zero, with the issued preparation retained. The phase, torque or energy model is supplied for this simulation. Keep both descriptions if readings coincide.

T520 registered joint port and source-recoil readings on the same simulated shots. The measured covariance of 0.027073 motivates keeping the record of a finite electromagnetic mode through subsequent probes. B204 changes the supplied interaction to resonant exchange, giving a test in a different model class. This sequence uses independent numerical ensembles and does not reuse T520 shots.
T535's one-photon preparation gave a 0.9998278 field increment probability against zero for a rigid mode. This invites a direct test of whether that real or unread increment predicts the next material probe, and whether an apparent momentum impulse could have a classical random-direction explanation.
G598's biased emitter gave a second recoil moment of 0.68573703 against 0.17143426 for a mean-impulse substitution. A stochastic two-direction source still supplies the whole marginal impulse distribution. The next test intervenes on the field and momentum superpositions together.
The G599 field-erasure comparison motivates a mechanically different interferometer where phase-only, second-moment and distribution-shape evidence have different implications. The source in the grating apparatus is externally clamped.
The held matched-action gratings in T538 have the same quadrature −0.56673545. G600’s second mechanical moment 2.635808 also agrees exactly with the sinusoidal classical force. Test coherent free evolution and the fourth mechanical moment as complementary discriminators.
G601 separated the thin-grating and smooth classical force distributions with their fourth moments. Substitute the measured second and fourth moments jointly to ask if the inferred action survives an independently calibrated blur and an altered spatial period.


## Replay

Run `./replay.sh` in this directory with the versions in environment.txt. The script first verifies the forecast against the frozen design and then writes the registered data, residuals, figure and report. Raw arrays use twelve decimal places; tolerances in protocol govern scientific scoring.

Model background: Thin-grating atom diffraction and temporal Talbot background: https://doi.org/10.1103/RevModPhys.81.1051.
