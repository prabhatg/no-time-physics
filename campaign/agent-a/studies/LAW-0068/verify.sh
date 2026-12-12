#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
replay_dir=$(mktemp -d)
trap 'rm -rf "$replay_dir"' EXIT
mkdir "$replay_dir/frozen"

(cd issued && sha256sum -c ../pre-score.sha256)
unzip -q frozen-forecasts.zip -d "$replay_dir/frozen"
for artifact in public.json predictions.json; do
    cmp "issued/$artifact" "$replay_dir/frozen/$artifact"
done
python3 issuer.py "$replay_dir/public.json" "$replay_dir/vault.json"
python3 forecast.py "$replay_dir/public.json" "$replay_dir/predictions.json"
python3 score.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/score.json"
for artifact in public.json vault.json predictions.json score.json; do
    cmp "issued/$artifact" "$replay_dir/$artifact"
done
"${LEAN:-lean}" WeakField.lean
python3 verify_z3.py
python3 plot.py "$replay_dir/predictions.json" "$replay_dir/vault.json" "$replay_dir/bending.svg"
cmp bending.svg "$replay_dir/bending.svg"
echo 'Frozen packet, post-reveal data, proofs, and figure replayed.'
