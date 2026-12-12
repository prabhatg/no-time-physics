#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
study_dir=$PWD
replay_dir=$(mktemp -d)
trap 'rm -rf "$replay_dir"' EXIT
export PYTHONDONTWRITEBYTECODE=1

python3 issuer.py "$replay_dir/public.json" "$replay_dir/vault.json"
python3 predict.py "$replay_dir/public.json" "$replay_dir/predictions.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/pre-score.sha256")
python3 forecast_register.py "$replay_dir/predictions.json" "$replay_dir/forecast-register.json"
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/public.json" "$replay_dir/score.json"
python3 projection_audit.py "$replay_dir/projection-audit.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/replay-output.sha256")
python3 -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["summary"],sort_keys=True,indent=2))' \
    "$replay_dir/score.json" > "$replay_dir/score-summary.json"
cmp score-summary.json "$replay_dir/score-summary.json"
cmp projection-summary.json "$replay_dir/projection-audit.json"
"${LEAN:-lean}" CanonicalAux.lean
"${LEAN:-lean}" ProjectionAudit.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/score.json" "$replay_dir/accuracy.svg"
cmp accuracy.svg "$replay_dir/accuracy.svg"
echo 'Frozen forecasts, interval score, auxiliary-state witnesses, formal checks and figure all replayed.'
