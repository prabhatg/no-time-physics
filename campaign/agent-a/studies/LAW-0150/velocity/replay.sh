#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$tmp"
cp "$here"/*.{py,cpp,hpp,csv,dat} "$tmp/"
cd "$tmp"
check(){
 python "$1.py" > "$2.log"
 diff -u "$here/$2.log" "$2.log"
}
check export export
check init init
check sixprep prep
check nil nil
check pure pure
case ${1:-certificate} in
full)
 check top top
 for n in jet normal4 passive;do
   g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$n.cpp" -o "$n"
 done
 ./passive >passive.log
 diff -u "$here/passive.log" passive.log
 ./normal4 >normal.dat
 ./jet 5 >five.dat
 ./jet 6 dual >dual.dat
 ./jet 6 >six.dat
 for n in normal five dual six;do cmp "$here/$n.dat" "$n.dat";done ;;
certificate) ;;
*) exit 2 ;;
esac
check five five
check normal normal
check scalar scalar
check rival rival
echo "Velocity ${1:-certificate} matched"
