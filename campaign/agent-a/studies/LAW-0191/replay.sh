#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
root=$PWD
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 extension.sha256 followup.sha256
if grep -nE '\bsorry\b|\badmit\b|^axiom ' *.lean */*.lean;then exit 1;fi
lean --version
python -V
python -c 'import z3; print(z3.get_full_version())'
g++ --version |head -1
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
task(){
 case $1 in
 proofs) lean Boundary.lean
    lean Certified.lean
    python checks.py|diff -u checks.log -
    python stein.py|diff -u stein.log -
    python figure.py|diff -u results.svg - ;;
 main) (cd "$w"; for f in returns bound independent;do python "$root/$f.py" >"$f.log";done)
    for f in returns.log bound.log bounds.csv rational.txt independent.log Certified.lean;do diff -u "$f" "$w/$f"; done ;;
 more) for f in color range;do python "$f.py"|diff -u "$f.log" -;done ;;
 *) bash "$1/replay.sh" ;;
 esac
}
jobs=()
parts=(proofs main more cap exchange metric photon receiver thermal offset lorentz weyl)
for p in "${parts[@]}";do
 (task "$p"; echo "Verified $p") >"$w/$p.report" 2>&1 &
 jobs+=("$!")
done
rc=0
for j in "${jobs[@]}";do wait "$j" ||rc=1;done
for p in "${parts[@]}";do cat "$w/$p.report";done
test "$rc" -eq 0
sha256sum --quiet -c MANIFEST.sha256
echo 'Verified LAW-0191'
