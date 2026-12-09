# Gauge and weak-sector continuation

B121 is complete. Use its published individual experiment archives as the evidence of record. B126, B131 and B136 are unscored unless their own B-number metadata, scoped score commits and verified public checkpoint exist.

Each later batch must begin with the previous batch verified on public main. The working inputs are b126.py with ring.py, suite126.py, su3_revision.py and plaquette.py; b131.py with beam.py, reactor.py and suite131.py; and b136.py with finite.py and suite136.py. All need author.py and suiteio.py. G403 imports the frozen electric calibration from T328/calibration.json, published under experiments/T328/calibration.json. B131's G417 recovers published, unblinded fitted amplitudes from Daya Bay and RENO. B136 models finite pulsed two-state scatterers.

The watch.py script verifies the previous release marker matches the checkout, reads the preceding release finding and the last sector's measured discriminator, writes selection.json and freezes all five protocols and competing numerical forecasts. It only then executes the five hidden evaluators. In a resumed session start its batch loop at the next uncompleted gauge/weak batch. Check for partially created scoped Git directories before restarting; complete a previously frozen study using its original source and predictions. Never rescore an existing public experiment as a new result.

Each standalone study has a scored scoped history and a replay.sh entry point. The releasekit tools generate its bundle, archive, checksum manifest, clean replay and checkpoint. The active numbering for the three future groups is T340–342/G403–404, T353–354/G415–417 and T365–367/G428–429. The B121 report contains the B120 phase-evaluator correction and retains T326's original score.
