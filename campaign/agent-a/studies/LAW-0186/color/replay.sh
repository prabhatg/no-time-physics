set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 split.sha256 improved.sha256
lean Transfer.lean|diff -u Transfer.log -
for x in guards obstruction model split;do python3 -B "$x.py"|diff -u "$x.log" -;done
echo 'Verified LAW-0186 color transfer'
