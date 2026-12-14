set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared motion.cpp -o motion.so
(
 for i in 7 8 9 2 3 0 1 4 5 6 10 11 12 13 14; do echo "$i 68 12 4 560"; done
 for i in 0 8 6 10; do echo "$i 68 12 8 560"; done
) | xargs -P "${WORKERS:-5}" -n5 python timed.py
