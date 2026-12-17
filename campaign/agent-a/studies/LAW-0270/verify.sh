set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c *.sha256
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash core.sh "$@"
python summary.py|diff -u summary.log -
python draw.py|diff -u waves.svg -
