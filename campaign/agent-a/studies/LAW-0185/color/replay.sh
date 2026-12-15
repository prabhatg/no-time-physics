set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=..
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256 late.sha256 rows.sha256
lean Center.lean | diff -u Center.log -
python3 -B guards.py |diff -u guards.log -
python3 -B sample.py |diff -u sample.log -
if [[ ${1:-} == --full ]];then
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  bash mc.sh "$tmp" |cmp - mc.dat
  python3 -B late.py "$tmp/step.so" |cmp - late.dat
fi
python3 -B score.py |diff -u score.log -
python3 -B late_score.py |diff -u late_score.log -
echo 'Verified SU3 coverage, loops and center challenge'
