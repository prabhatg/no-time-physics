set -eu
out=$1
mkdir -p "$out"
python -B extra.py >"$out/extended.py"
sed 's/\.2 \.33/.2 .23 .33/;s@python -B exact.py@PYTHONPATH=. python -B "$out/extended.py"@' exact.sh |bash -s "$out"
