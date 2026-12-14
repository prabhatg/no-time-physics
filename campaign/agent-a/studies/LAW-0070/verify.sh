#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
study_dir=$PWD
replay_dir=$(mktemp -d)
trap 'rm -rf "$replay_dir"' EXIT

python3 issuer.py "$replay_dir/public.json" "$replay_dir/vault.json"
python3 predict.py "$replay_dir/public.json" "$replay_dir/predictions.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/pre-score.sha256")
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/score.json"

python3 issue_nulls.py "$replay_dir/null-public.json" "$replay_dir/null-vault.json"
python3 predict.py "$replay_dir/null-public.json" "$replay_dir/null-predictions.json"
(cd "$replay_dir" && sha256sum -c "$study_dir/null-pre-score.sha256")
python3 score_nulls.py "$replay_dir/null-predictions.json" "$replay_dir/null-vault.json" "$replay_dir/null-score.json"

(cd "$replay_dir" && sha256sum -c "$study_dir/score-output.sha256")
if [[ -d issued ]]; then
    for artifact in vault.json score.json null-vault.json null-score.json; do
        cmp "issued/$artifact" "$replay_dir/$artifact"
    done
fi

for experiment in primary null; do
    input="$replay_dir/score.json"
    if [[ "$experiment" == "null" ]]; then input="$replay_dir/null-score.json"; fi
    python3 -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["summary"],sort_keys=True,indent=2))' \
        "$input" > "$replay_dir/$experiment-summary.json"
    cmp "$experiment-summary.json" "$replay_dir/$experiment-summary.json"
done
"${LEAN:-lean}" TorqueHandoff.lean
"${LEAN:-lean}" OpticalNull.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/predictions.json" "$replay_dir/score.json" "$replay_dir/optical-null.svg"
cmp optical-null.svg "$replay_dir/optical-null.svg"
echo 'Both frozen inputs and forecasts, both sealed benchmarks, exact proofs, scores and figure replayed.'
