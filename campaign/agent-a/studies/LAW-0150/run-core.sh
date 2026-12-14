#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:-certificate}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
case "$mode" in
 full) bash alternate/replay.sh >"$tmp/alt" & ;;
 certificate) (
   cd alternate
   for f in check eta_check;do python "$f.py" >"$tmp/$f.log"; diff -u "$f.log" "$tmp/$f.log";done
   echo "Alternate contraction logs verified"
 ) >"$tmp/alt" & ;;
 *) exit 2 ;;
esac
a=$!
bash balanced/run.sh "$mode" >"$tmp/bal" &
b=$!
bash velocity/replay.sh "$mode" >"$tmp/vel" &
c=$!
fail=0
for i in "$a" "$b" "$c";do wait "$i" || fail=1;done
cat "$tmp"/{alt,bal,vel}
test "$fail" = 0
