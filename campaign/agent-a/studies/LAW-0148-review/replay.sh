#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root=$PWD
mode=${1:-certificate}
case "$mode" in full|direct|certificate) ;; *) echo "usage: bash replay.sh [certificate|direct|full]" >&2;exit 2 ;; esac
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet MANIFEST.sha256
echo "Manifest matched"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r inputs boundary "$tmp/"
bash atiyah/run.sh inputs inputs "${mode/direct/full}"
bash charged/replay.sh
cd "$tmp/boundary"
export PYTHONPATH="$PWD"
check() {
  local name=$1
  python "$name.py" > "$name.log"
  diff -u "$root/boundary/$name.log" "$name.log"
  echo "$name matched"
}
if [[ "$mode" != certificate ]];then
  check export
  for bin in sample tree;do
    g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$bin.cpp" -o "$bin"
  done
  ./sample >sample.log
  diff -u "$root/boundary/sample.log" sample.log
fi
if [[ "$mode" == full ]];then
  for n in 5 6 7;do
    rm "R$n.dat"
    ./tree "$n"
    cmp "$root/boundary/R$n.dat" "R$n.dat"
    echo "R$n matched"
  done
fi
pids=()
for name in exchange verify6 audit7 project7 normal;do
  check "$name" >"$tmp/$name.result" &
  pids+=($!)
done
failed=0
for pid in "${pids[@]}";do wait "$pid" || failed=1;done
cat "$tmp"/*.result
test "$failed" = 0
lean Exceptional.lean >Exceptional.log
diff -u "$root/boundary/Exceptional.log" Exceptional.log
echo "Lean exceptional identities matched"
echo "Response $mode matched"
