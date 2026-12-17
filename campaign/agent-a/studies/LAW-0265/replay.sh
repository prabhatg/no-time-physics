#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c *.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py "$d/"
pids=()
for sub in dashen higgs pions pivot records rival;do
    bash "$sub/replay.sh" >"$d/$sub.out" &
    pids+=("$!")
done
(cd "$d"; python rot.py >rot.log; python cone.py >cone.log; python draw.py) &
pids+=("$!")
(cd "$d"; python bridge.py >bridge.log) &
pids+=("$!")
(cd "$d"; python transfer.py >transfer.log; python challenges.py >challenges.log) &
pids+=("$!")
if [[ ${1:-} != --skip-lean ]]; then
    lean --version
    bash proof.sh |diff -u Pinned.log -
else
    echo 'Partial replay checks the saved proof log only.'
fi
for pid in "${pids[@]}";do wait "$pid";done
cat "$d"/*.out
for k in cone bridge transfer rot challenges; do diff -u "$k.log" "$d/$k.log";done
for k in paths.csv portal.csv plane.svg;do cmp "$k" "$d/$k";done
test "$(grep -c 'depends on axioms' Pinned.log)" -eq 28
if grep -E 'sorryAx|warning:|error:' Pinned.log;then exit 1;fi
test "$(grep -hE ' (sat|unsat)$' challenges.log */*.log|wc -l)" -eq 40
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0265 replay passed ${1:-including Lean}"
