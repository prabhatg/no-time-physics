set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(
 for i in {0..13};do echo "$i 320 360 260";done
 echo "1 320 320 230"
 echo "1 320 400 290"
) | xargs -P "${WORKERS:-5}" -n4 python waves.py
