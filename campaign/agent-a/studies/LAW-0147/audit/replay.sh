#!/usr/bin/env bash
# Run at the root of the extracted audit, in a disposable copy.
set -eu
export PYTHONPATH="$PWD"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
check_log() {
    out="$1"
    shift
    echo "Replaying $out"
    python "$@" > "$tmp/${out//\//_}"
    diff -u "$out" "$tmp/${out//\//_}"
}
check_log six.log six.py &
long=$!
check_log mixed.log mixed.py 4 &
charged=$!
check_log independent/second.log independent/second.py
check_log independent/extensions.log independent/extensions.py
for g in 0111 1110; do
    check_log "jet$g.log" variation.py "$g"
    check_log "finite$g.log" finite.py "$g"
    cp "branches/cubic$g.csv" "$tmp/archive"
    python branches/cubic.py "$g"
    cmp "$tmp/archive" "branches/cubic$g.csv"
done
check_log candidate.log candidate.py
check_log physics/fterms.log physics/fterms.py
check_log weights.log weights.py
check_log branches/axes.log branches/axes.py
wait "$charged"
wait "$long"
check_log rescue.log rescue.py
bash review.sh full
echo "All outputs matched."
