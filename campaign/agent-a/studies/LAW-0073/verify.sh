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
python3 audit.py "$replay_dir/public.json" "$replay_dir/audit.json"
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/audit.json" "$replay_dir/score.json"
python3 edge_walk.py "$replay_dir/walk.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/replay-output.sha256")
python3 -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["summary"],sort_keys=True,indent=2))' \
    "$replay_dir/score.json" > "$replay_dir/score-summary.json"
cmp score-summary.json "$replay_dir/score-summary.json"
"${LEAN:-lean}" StaticDynamic.lean
"${LEAN:-lean}" Walk.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/predictions.json" "$replay_dir/score.json" "$replay_dir/delayed-arm.svg"
cmp delayed-arm.svg "$replay_dir/delayed-arm.svg"
echo 'Frozen inputs, forecasts, exact score, canonical audits and figure replayed.'
