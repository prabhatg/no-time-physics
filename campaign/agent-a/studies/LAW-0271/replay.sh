set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash verify.sh "$@"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir "$d/response" "$d/long"
cp response/*.{py,cpp,sh} "$d/response/"
cp long/*.{py,cpp,sh} "$d/long/"
export TMPDIR="$d" OUT="$d/results"
(
cd "$d/response"
bash build.sh
python prepare.py
bash compile.sh
python probe.py
python work.py
cp results/*.{par,trace} .
python replicate.py
cp tangent ../long/
)
(cd response;python compare.py "$d/response")
for f in response/*.rep;do cmp "$f" "$d/$f";done
(cd "$d/long";bash go.sh;bash extra.sh;python kicks.py)
for f in long/*.{data,kick};do cmp "$f" "$d/$f";done
echo 'Impulse records, control grids and long evolutions passed'
