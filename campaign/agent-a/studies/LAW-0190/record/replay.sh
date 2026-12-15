set -euo pipefail
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 extension.sha256 challenge.sha256
lean Port.lean |diff -u Port.log -
python guard.py |diff -u guard.log -
python receiver.py >"$w/receiver.log"
python check_rank.py >"$w/check_rank.log"
python compare.py check_rank.log "$w/check_rank.log"
python compare.py receiver.log "$w/receiver.log"
echo 'Verified resonant receiver'
