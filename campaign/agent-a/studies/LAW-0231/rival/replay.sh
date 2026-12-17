set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
d=$(mktemp)
trap 'rm -f "$d"' EXIT
python check.py >"$d"
diff -u check.log "$d"
echo "Verified passive receiver, cross phase, positive-axis and bridge checks"
