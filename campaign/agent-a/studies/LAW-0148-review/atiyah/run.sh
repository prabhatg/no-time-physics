#!/usr/bin/env bash
set -euo pipefail
L148=$(cd "${1:?supply LAW-0148 directory}" && pwd)
L149=$(cd "${2:?supply LAW-0149 directory}" && pwd)
export L148 L149 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$L149:$L149/inputs"
unset PYTHONOPTIMIZE
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py Image.lean response7.cpp "$L149"/cochain.hpp "$tmp"
cd "$tmp"
case "${3:-full}" in
 full)
  python "$L149/export.py"
  python columns.py
  g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all response7.cpp -o response7
  ./response7 >response7.log
  diff -u "$here/response7.log" response7.log ;;
 certificate) cp "$here"/response7.log . ;;
 *) exit 2 ;;
esac
python image.py >image.log
diff -u "$here/image.log" image.log
lean Image.lean >Image.log
diff -u "$here/Image.log" Image.log
echo "Atiyah ${3:-full} matched"
