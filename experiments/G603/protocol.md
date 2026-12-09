# G603 · A field calorimeter can register energy release on a forward matter transfer

## Registered question

This is a change in field energy, not a complete calorimeter for switch work, onsite energies and coupling energy; a negative flux can release stored energy.

## Candidate and rival

Use the signed difference of independently calibrated electric bins, g[(m+1)²−m²]/2, at the same material transfer.

Use the matter arrival probability but assign each transfer the positive neutral-link energy g/2.

## Instrument, calibration and limits

Calibrate the electric meter statically on prepared integer levels, with the sign fixed by change in stored field energy.

An oriented electric link joins two occupation sites. Moving a quantum from L to R increases flux by one unit. The prescribed electric energy is gE²/2, the hopping amplitude is −k, and v is the potential added on R. A field-independent matter preparation sets the boundary flux m. The full matter × electric-link Hamiltonian supplies a numerical apparatus. A level-resolved electric meter, site meter, and reference-assisted hopping analyzer have ideal response. Gauge charge, Hilbert space, hopping in energy units, ℏ=1, boundary field, gate duration, orientation and controls are supplied. The model has one link and no propagating photon.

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


## Replay

Run `./replay.sh` in this directory with the versions in environment.txt. The script first verifies the forecast against the frozen design and then writes the registered data, residuals, figure and report. Raw arrays use twelve decimal places; tolerances in protocol govern scientific scoring.

Model background: Kogut & Susskind, Phys. Rev. D 11 (1975), https://doi.org/10.1103/PhysRevD.11.395.
