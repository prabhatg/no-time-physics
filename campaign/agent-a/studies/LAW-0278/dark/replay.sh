set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 budget.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Flow |diff -u Flow.log -; fi
python -B checks.py |diff -u checks.log -
echo 'Continuum production and radiation budget controls passed'
