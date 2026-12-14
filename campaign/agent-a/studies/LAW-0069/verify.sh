#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
study_dir=$PWD
sha256sum -c dependency.sha256
replay_dir=$(mktemp -d)
trap 'rm -rf "$replay_dir"' EXIT
mkdir "$replay_dir/frozen"
unzip -q frozen-forecasts.zip -d "$replay_dir/frozen"
cp issued/vault.json "$replay_dir/frozen/vault.json"
(cd "$replay_dir/frozen" && sha256sum -c "$study_dir/pre-score.sha256")
python3 issuer.py "$replay_dir/public.json" "$replay_dir/vault.json"
python3 predict.py "$replay_dir/public.json" "$replay_dir/predictions.json"
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/score.json"
for file in public.json vault.json predictions.json; do
    cmp "$replay_dir/frozen/$file" "$replay_dir/$file"
done
cmp issued/score.json "$replay_dir/score.json"
python3 -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["summary"],sort_keys=True,indent=2))'     "$replay_dir/score.json" > "$replay_dir/score-summary.json"
cmp score-summary.json "$replay_dir/score-summary.json"
"${LEAN:-lean}" Circulation.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/circulation.svg"
cmp circulation.svg "$replay_dir/circulation.svg"
echo 'Frozen forecasts, issued data, scores, proofs and figure replayed.'
