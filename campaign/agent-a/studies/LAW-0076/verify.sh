#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
study_dir=$PWD
replay_dir=$(mktemp -d)
trap 'rm -rf "$replay_dir"' EXIT
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1

python3 issuer.py "$replay_dir/public.json" "$replay_dir/vault.json"
python3 predict.py "$replay_dir/public.json" "$replay_dir/predictions.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/pre-score.sha256")
python3 forecast_register.py "$replay_dir/predictions.json" "$replay_dir/forecast-register.json"
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/public.json" "$replay_dir/score.json" > "$replay_dir/main-verdict.txt"

python3 correlation.py issue "$replay_dir/tc-public.json" "$replay_dir/tc-vault.json"
python3 correlation.py predict "$replay_dir/tc-public.json" "$replay_dir/tc-predictions.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/tc-hashes.sha256")
python3 correlation.py score "$replay_dir/tc-public.json" "$replay_dir/tc-score.json" --vault "$replay_dir/tc-vault.json" --predictions "$replay_dir/tc-predictions.json" > "$replay_dir/tc-verdict.txt"
(cd "$replay_dir" && sha256sum -c "$study_dir/replay-output.sha256")

"${LEAN:-lean}" StationaryVacuum.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/score.json" "$replay_dir/tc-score.json" "$replay_dir/stationary.svg"
cmp stationary.svg "$replay_dir/stationary.svg"
echo 'Frozen forecasts, certified stationary and unequal-time scores, proofs and figure replayed.'
