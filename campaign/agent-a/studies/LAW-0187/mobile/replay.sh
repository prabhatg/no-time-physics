set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c --quiet design.sha256 extend.sha256 measurement.sha256 shell.sha256
here=$PWD
tmp=$(mktemp -d "$PWD/.run.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
g++ -std=c++17 -O3 -fcx-limited-range -ffp-contract=off -Wno-return-type validate.cpp -o "$tmp/check"
"$tmp/check" | diff -u validate.log -
data=$(realpath "$1")
for b in 2 4;do
 (cd "$data/b$b";sha256sum --quiet -c "$here/raw$b.sha256")
 (cd "$data/s$b";sha256sum --quiet -c "$here/s$b.sha256")
 if [[ ${2:-} == --full ]];then
  if [[ $b == 2 ]];then gen=generate; expected=streams;else gen=extend;expected=streamsb;fi
  bash "$gen.sh" "$tmp/g$b" | diff -u "$expected.sha256" -
  bash measure.sh "$tmp/g$b" "$tmp/b$b" | diff -u "raw$b.sha256" -
  bash shell.sh "$tmp/g$b" "$tmp/s$b" | diff -u "s$b.sha256" -
  echo "Reproduced beta $b streams and every measurement"
 fi
done
cd "$tmp"
python "$here/score.py" "$data" | diff -u "$here/score.log" -
cmp scores.csv "$here/scores.csv"
python "$here/splits.py" "$data" | diff -u "$here/splits.log" -
echo 'Verified neutral matrix, shells and photons'
