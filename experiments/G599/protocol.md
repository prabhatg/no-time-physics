# G599 · Field erasure recovers a conditional interference signal from recoil

## Registered question

The marginal field signal cannot distinguish coherence. The joint fringe requires coherence in the modeled two-arm analyzer; access to a momentum superposition is an additional assumption.

## Candidate and rival

Coherently project a two-direction emitted field into its plus port, then read the plus momentum superposition with reference phase φ.

A classical path mixture gives the same field marginal and no conditional fringe.

## Instrument, calibration and limits

Calibrate balanced eraser and momentum analyzer on externally prepared path superpositions; the coupling imbalance comes from one-port intensity calibration.

In the rotating-wave resonant cavity, an excited two-state atom converts to a ground atom and one extra photon with coupling proportional to the square root of the final occupation. Pulse areas are integrals of g dt, preset in radians. A number-selective reader and an independently aligned internal-state analyzer have ideal unit detection. The full ladder-matrix evolution is the apparatus. Contact area, mode structure and the interaction Hamiltonian are supplied; an internal-state return is a phase-sensitive contact reading, not an elapsed-time derivation.

## Held-out preparations and decision

Every configured preparation and channel is fixed in [design.json](design.json). Their numerical forecasts appear in [forecasts.json](forecasts.json). Calibration and control cases carry a role label there in the design. Each of the two model descriptions fails a channel if the absolute signed forecast-minus-reading difference exceeds 2 × 10⁻⁸ in that channel’s stated units. This deterministic numerical allowance is orders below the physically relevant changes; there is no estimate of laboratory uncertainty. All weighted configurations return by construction. A zero event probability records zero, with the issued preparation retained. The phase, torque or energy model is supplied for this simulation. Keep both descriptions if readings coincide.

T520 registered joint port and source-recoil readings on the same simulated shots. The measured covariance of 0.027073 motivates keeping the record of a finite electromagnetic mode through subsequent probes. B204 changes the supplied interaction to resonant exchange, giving a test in a different model class. This sequence uses independent numerical ensembles and does not reuse T520 shots.
T535's one-photon preparation gave a 0.9998278 field increment probability against zero for a rigid mode. This invites a direct test of whether that real or unread increment predicts the next material probe, and whether an apparent momentum impulse could have a classical random-direction explanation.
G598's biased emitter gave a second recoil moment of 0.68573703 against 0.17143426 for a mean-impulse substitution. A stochastic two-direction source still supplies the whole marginal impulse distribution. The next test intervenes on the field and momentum superpositions together.


## Replay

Run `./replay.sh` in this directory with the versions in environment.txt. The script first verifies the forecast against the frozen design and then writes the registered data, residuals, figure and report. Raw arrays use twelve decimal places; tolerances in protocol govern scientific scoring.

Model background: Jaynes & Cummings, Proc. IEEE (1963), https://doi.org/10.1109/PROC.1963.1664.
