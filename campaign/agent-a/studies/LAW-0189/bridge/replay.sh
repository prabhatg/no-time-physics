set -euo pipefail
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256
lean Bound.lean | diff -u Bound.log -
python check.py | diff -u check.log -
python bulk.py > "$w/bulk"
python compare.py bulk.log "$w/bulk"
