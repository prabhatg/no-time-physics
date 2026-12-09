# Joint spin and detector evaluator for LAW-0001

The simulation issues each spin-½ probe once. The same active arm retains that probe, one polarized spin-1 source and one pointer throughout both contacts. The bypass and active amplitudes recombine before the port and final source readouts. All input phase angles are in radians. Probabilities and overlap are dimensionless.

The source-axis lottery picks either of two orientations, symmetrically placed about the input spin. The code forms the total-spin Casimir from spin-½ and spin-1 raising and lowering matrices. Its eigenspaces at 15/4 and 3/4 receive separately specified phases at each contact. Between contacts an isometry correlates the source's recoiled subspace with a two-component pointer. The overlap convention is κ = ⟨unmarked|marked⟩. A positive interferometer phase advances the active arm relative to its bypass. Each readout projects the full spin and pointer state. The exact switch average precedes the per-issue draw, as appropriate to independently drawing the switch on every issue and pooling the records. The source's two-step recoil probability is checked explicitly. The simulator uses the supplied spin dynamics, optical phases, axis angles and Born measurement law. It supplies no clock interval, spatial measurement, scale of action, or physical sample.

The instrument response is an explicit conditional probability table for all nine recorded outcome cells. Its latent rows run in the order (+,0), (−,0), (+,1), (−,1). Its recorded columns run in the order (+,0), (+,1), (+,M), (−,0), (−,1), (−,M), (M,0), (M,1), (M,M). M means that reader failed to produce a record. Each cell count is divided by all issued trials for its setting. A run draws the joint counts directly from the multinomial distribution at the registered full-state probabilities. These counts are the generated raw observations. Aggregate registration does not generate, or purport to measure, individual issue time stamps. Conditional independence of losses and symmetric flips are assumptions of the simulation's calibrated detector model.

The raw latent distributions are numerical checks on propagation. The nine recorded counts per setting are the inputs for scoring. Separate pointer tomography cannot supply the phase of κ. Two-sector interferometric calibration, an interferometer phase reference and independently calibrated reader response remain requirements for laboratory interpretation. This apparatus is an implementation separate from the analytic forecast, written within Agent A's lane. Agent B's blinded physical or computational challenge is a separate record.

Run from this directory after the forecast and claim have been recorded:

```sh
python3 primary_settings.py > primary-apparatus.json
python3 apparatus.py primary-apparatus.json --counts counts.json > issued.json
```
