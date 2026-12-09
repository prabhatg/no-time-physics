# T535 · A finite photon reservoir drives both an atomic return and a field increment

## Registered question

The two marginals share one exchange and sum to unity, making their agreement a conservation and transfer check.

## Candidate and rival

Use the same Jaynes–Cummings rung for both readings: P_inc=sin²(a√(n+1)) and P_exc=1−P_inc.

A prescribed drive retains the vacuum-calibrated Rabi angle at all occupations and supplies no recorded increment.

## Instrument, calibration and limits

The angle standard is the vacuum atomic Rabi fringe; the number pointer resolves prepared 0, 1 photon with unit efficiency.

In the rotating-wave resonant cavity, an excited two-state atom converts to a ground atom and one extra photon with coupling proportional to the square root of the final occupation. Pulse areas are integrals of g dt, preset in radians. A number-selective reader and an independently aligned internal-state analyzer have ideal unit detection. The full ladder-matrix evolution is the apparatus. Contact area, mode structure and the interaction Hamiltonian are supplied; an internal-state return is a phase-sensitive contact reading, not an elapsed-time derivation.

## Held-out preparations and decision

Every configured preparation and channel is fixed in [design.json](design.json). Their numerical forecasts appear in [forecasts.json](forecasts.json). Calibration and control cases carry a role label there in the design. Each of the two model descriptions fails a channel if the absolute signed forecast-minus-reading difference exceeds 2 × 10⁻⁸ in that channel’s stated units. This deterministic numerical allowance is orders below the physically relevant changes; there is no estimate of laboratory uncertainty. All weighted configurations return by construction. A zero event probability records zero, with the issued preparation retained. The phase, torque or energy model is supplied for this simulation. Keep both descriptions if readings coincide.

T520 registered joint port and source-recoil readings on the same simulated shots. The measured covariance of 0.027073 motivates keeping the record of a finite electromagnetic mode through subsequent probes. B204 changes the supplied interaction to resonant exchange, giving a test in a different model class. This sequence uses independent numerical ensembles and does not reuse T520 shots.


## Replay

Run `./replay.sh` in this directory with the versions in environment.txt. The script first verifies the forecast against the frozen design and then writes the registered data, residuals, figure and report. Raw arrays use twelve decimal places; tolerances in protocol govern scientific scoring.

Model background: Jaynes & Cummings, Proc. IEEE (1963), https://doi.org/10.1109/PROC.1963.1664.
