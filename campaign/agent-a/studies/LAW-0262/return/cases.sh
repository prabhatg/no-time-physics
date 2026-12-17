#!/usr/bin/env bash
set -eu
echo 'sample relativeTau meanX minRadius negativeFraction coherence pressureOverEnergy gain directionalContrast'
echo 'run dim side periods ax ay line refinement shift firstXnegative minCoherence minRadius JatFirst YatFirst peakGain peakAt maxWorkError maxCharge steps'
run() { "$cmd" "$@"; }
cmd=$1
run 1 64 1 0 0 0 1 0
run 1 128 1 1 0 0 1 0
run 1 128 1 0 1 0 1 0
run 1 128 1 .1 1 0 1 0
run 1 128 1 1 1 0 1 0
run 1 256 1 1 1 0 1 0
run 1 256 2 1 1 0 1 0
run 1 512 1 1 1 0 1 0
run 1 512 1 1 1 0 1.5 0
run 1 1024 1 0 0 1 1 0
run 1 1024 1 1 1 1 1 0
run 1 1024 1 1 1 1 1 1.5707963267948966
run 1 2048 1 1 1 1 1 0
run 3 12 1 1 1 0 .55 0
run 3 16 1 1 1 0 .55 0
