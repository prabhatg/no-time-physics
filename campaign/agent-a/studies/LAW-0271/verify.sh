set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
bash core.sh "$@"
(cd long;sha256sum --quiet -c *.sha256;for k in kicksfit summary posterior;do python "$k.py"|diff -u "$k.log" -;done)
python draw.py|diff -u counts.svg -
