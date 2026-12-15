set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256 twist.sha256
lean Color.lean | diff -u Color.log -
for x in guard spectrum paths pairs twist; do python3 -B "$x.py" | diff -u "$x.log" -; done
echo 'Verified LAW-0189 color thresholds'
