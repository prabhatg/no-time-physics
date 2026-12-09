#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(pwd)
sha256sum -c inputs.sha256
sha256sum -c forecast.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r inputs revealed "$work/"
cp predict.py score_after_release.py normalize_reveal.py diagnostics.py verify_generator.py "$work/"
cd "$work"
export OPENBLAS_NUM_THREADS=1
python3 predict.py
python3 normalize_reveal.py
python3 verify_generator.py
python3 score_after_release.py revealed/stages.csv revealed/true_pairs.csv score.json
python3 diagnostics.py
for file in agent-a-spatial-forecast.json revealed/stages.csv revealed/true_pairs.csv score.json specimen-errors.csv pair-outcomes.csv; do
    cmp "$root/$file" "$file"
    sha256sum "$file"
done
echo 'Clean temporary replay passed for both provenance commitments, 144 stage labels, all true pairs and exact frozen scores.'
