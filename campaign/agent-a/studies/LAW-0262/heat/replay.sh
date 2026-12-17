set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256 singlet.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py kernel.cpp build.sh "$d"
(cd "$d" && bash build.sh && python -Werror heat.py >heat.log)
diff -u heat.log "$d/heat.log"
echo 'Verified doublet transfer stresses'
