set -euo pipefail
cd "$(dirname "$0")"
python scan.py |diff -u scan.log -
echo 'Continuum, integrated weight bounds and conditional force passed'
