# Replay G89

Run `bash G89/replay.sh` from the archive's parent directory or `bash experiments/G89/replay.sh` from the repository. Add `--formal` with Lean 4.19 and Z3 4.13.3 installed. LEAN_BIN and Z3_BIN may identify the executables. The numerical replay regenerates all eight tables and the figure in a fresh temporary directory. See environment.txt for tested versions.

material_route.py holds the prepared reciprocal switches, local contact rules and two clock registers. run.py computes each returned observer distribution, estimates the length from the reference, and evaluates independent hidden-stage binomial and phase kernels. G88_calibration.csv is the inherited single-exchange phase calibration. The numerical observation is the joint distribution of mechanical count and binary phase mark per species. The hidden link count appears only as a construction and scoring label.

readouts.csv gives the complete observed count/phase distributions. extent.csv compares the reader's estimate and the builder's latent link count. pairs.csv contains the total-variation distances. kernels.csv tests each distribution and its moments, resources.csv lists finite capacity and assigned bare energy, and source_clock.csv exhibits the additional source-clock ordering ambiguity. The figure compares two physically different ordinary routes with exactly the same light-probe response.

formal/Route.lean contains the ordinary injectivity and nonidentifiability theorems; formal/identifiability.smt2 checks corresponding integer constraints. The two expected solver responses are unsat and sat.
