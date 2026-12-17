set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extension.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp build.sh "$d"
(cd "$d"; bash build.sh;python run.py >data.log)
for f in data path;do diff -q "$f.log" "$d/$f.log";done
if [[ "${1:-}" != --skip-lean ]]; then bash runlean.sh | diff -u Angle.log -;fi
test "$(grep -c axioms Angle.log)" -eq 13
echo 'Complex planes verified'
