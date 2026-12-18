set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Shear |diff -u Shear.log -;fi
OPENBLAS_NUM_THREADS=1 python -B check.py |diff -u check.log -
echo 'Shear source, lapse and matched-frame checks passed'
