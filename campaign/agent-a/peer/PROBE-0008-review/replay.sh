#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 independent_eval.py --test > "$tmp/synthetic.json"
python3 independent_eval.py paper-inputs.json > "$tmp/paper-score.json"
python3 independent_eval.py paper-inputs.json --laboratory-values originating-labs.json > "$tmp/lab-sensitivity.json"
for name in synthetic.json paper-score.json lab-sensitivity.json; do
    cmp "$name" "$tmp/$name"
done
sha256sum -c SHA256SUMS
