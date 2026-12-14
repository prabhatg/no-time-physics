#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.cpp *.inc *.hpp *.csv *.dat "$tmp"
cd "$tmp"
export PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
check() {
  python "$1.py" >"$1.log"
  diff -u "$here/$1.log" "$1.log"
}
check jet
case ${1:-certificate} in
  full)
    check export
    check top
    for n in shape shift;do
      g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$n.cpp" -o "$n"
      "./$n" >"$n.log"
      diff -u "$here/$n.log" "$n.log"
    done ;;
  certificate) cp "$here"/{shape,shift}.log . ;;
  *) exit 2 ;;
esac
check audit
echo "balanced ${1:-certificate} matched"
