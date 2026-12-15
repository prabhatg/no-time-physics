set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
bash exact.sh "$tmp" |diff -u exact.sha256 -
bash temper.sh "$tmp" >"$tmp/list" 2>"$tmp/report"
diff -u temper.log "$tmp/report"
diff -u temper.sha256 "$tmp/list"
python -B analyze.py "$tmp" "$tmp" |diff -u scan.log -
echo 'Verified determinant and tempering'
