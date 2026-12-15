#!/usr/bin/env bash
set -euo pipefail
arg=${1:-${FIELDS186:-}}
if [[ "$arg" != "--full" && -n "$arg" ]];then arg=$(realpath "$arg");fi
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
if [[ -z "$arg" ]];then
  for d in ../fields186 ../../fields186 ../records/fields186;do
    if [[ -d "$d" ]];then arg=$(realpath "$d");break;fi
  done
fi
if [[ -z "$arg" ]];then arg=--full;fi
tmp=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
if [[ "$arg" == --full ]];then
  d=$tmp
  bash generate.sh "$d" >"$tmp/streams.sha256"
  diff streams.sha256 "$tmp/streams.sha256"
  for phase in magnet loops strip charge;do
    bash measure.sh "$d" "$phase" >"$tmp/$phase.sha256"
    diff "$phase.sha256" "$tmp/$phase.sha256"
  done
else d=$arg;fi
cat magnet.sha256 charge.sha256 loops.sha256 strip.sha256 >"$tmp/check"
grep '\.obs$' streams.sha256 >>"$tmp/check"
(cd "$d" && sha256sum -c --quiet "$tmp/check")
python3 score.py "$d" >"$tmp/score.txt"
diff score.txt "$tmp/score.txt"
python3 offset.py "$d" >"$tmp/offset.txt"
diff offset.txt "$tmp/offset.txt"
lean Checks.lean
python3 checks.py | tee "$tmp/checks.txt"
diff checks.txt "$tmp/checks.txt"
grep nominal-gate score.txt
