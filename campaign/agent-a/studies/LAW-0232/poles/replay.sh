set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python pole.py | diff -u pole.log -
echo "Verified pole exposures, signed Gaussian comparison and blur degeneracy"
