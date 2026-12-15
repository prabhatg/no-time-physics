#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
root=$PWD
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 read.sha256
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
lean --version
python -V
python -c 'import z3; print(z3.get_full_version())'
g++ --version|head -1
if [[ ${1:-} == --full ]]; then bash rebuild.sh;fi
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
archive=../LAW-0189-records.zip
if [[ ! -f $archive ]]; then archive=../../archives/LAW-0189-records.zip; fi
unzip -q "$archive" -d "$w/data"
(cd "$w/data";sha256sum --quiet -c "$root/measurements.sha256")
python bridge/compare.py records "$w/data" "$w/data"
task(){
 case $1 in
 proofs)
  python gap.py "$w/Gap.lean"|diff -u gap.log -
  diff -u Gap.lean "$w/Gap.lean"
  python proofs.py|diff -u proofs.log -
  for f in Sharing Gap;do lean "$f.lean"|diff -u "$f.log" -;done ;;
 scores)
  (cd "$w";python "$root/score.py" "$w/data" >scores.log;python "$root/chart.py" >speed.svg)
  for f in scores.log scores.csv control.csv speed.svg;do diff -u "$f" "$w/$f";done ;;
 meters) bash pilot.sh ;;
 *) bash "$1/replay.sh" ;;
 esac
}
jobs=()
parts=(bridge proofs scores geometry cone meters records toron color)
for p in "${parts[@]}";do
 (task "$p"; echo "Verified $p") > "$w/$p.report" 2>&1 &
 jobs+=("$!")
done
rc=0
for j in "${jobs[@]}";do wait "$j" ||rc=1;done
for p in "${parts[@]}";do cat "$w/$p.report";done
test "$rc" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0189'
