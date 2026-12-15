set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
d=$1
sha256sum --quiet -c extension.sha256 perturb.sha256
bash generate.sh "$d" |diff -u generate.sha256 -
bash extra.sh "$d" |diff -u extra.sha256 -
python solve.py |diff -u checks.log -
if [[ ${2:-} == --full ]];then
 bash run.sh "$d" 10 11 20 21 |diff -u rows.sha256 -
 bash run.sh "$d" 30 40 50 60 |diff -u newrows.sha256 -
 bash vary.sh "$d" |diff -u vary.sha256 -
fi
for f in rows.sha256 newrows.sha256 vary.sha256;do (cd "$d" && sha256sum --quiet -c -) < "$f";done
python score.py "$d" |diff -u score.log -
python paired.py "$d" |diff -u paired.log -
echo 'Verified wall-free mobile comparison'
