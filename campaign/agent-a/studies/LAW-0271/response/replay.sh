set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp *.sh "$d/"
(
cd "$d"
export TMPDIR="$d" OUT="$d/results"
bash build.sh
python prepare.py
bash compile.sh
python probe.py
python work.py
cp results/*.{par,trace} .
)
python compare.py "$d"
(cd "$d";export TMPDIR="$d";python replicate.py)
for f in *.rep; do cmp "$f" "$d/$f";done
