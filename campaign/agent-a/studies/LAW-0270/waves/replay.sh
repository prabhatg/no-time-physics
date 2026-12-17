set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir "$d/waves" "$d/seed" "$d/tmp"
cp *.py *.cpp build.sh "$d/waves/"
cp ../seed/loops.py "$d/seed/"
(
cd "$d/waves"
export TMPDIR="$d/tmp"
bash build.sh
python repeat.py
python count.py
python extend.py
python late.py
)
python check.py "$d/waves"
