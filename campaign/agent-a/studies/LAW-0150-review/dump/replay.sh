#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp ../joint/{kernel.hpp,ambient.py,export.py,cubic0111.csv,full.dat,R5.dat,R6.dat,R7.dat} "$work"
cp balanced.txt "$work"
cd "$work"
mode=${1:-certificate}
if [[ $mode == certificate ]];then
    python3 "$base/compare.py" < "$base/columns.log"
    python3 "$base/compare.py" 17 < "$base/balanced.log"
    exit 0
fi
[[ $mode == quick || $mode == full ]]
ulimit -v 2000000
python3 export.py
for x in single read column;do
    g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all -I. "$base/$x.cpp" -o "$x"
done
for family in 17 34;do
    ./single balanced.txt "$family" 2 2 | ./read
done
{
    ./column 12 12 24 24 24 24
    ./column 12 12 24 24 24 24 24
    ./column 12 16 16 16 18 18 24
    ./column 12 16 16 16 18 20 24
} >/dev/null 2>columns.log
diff -u "$base/columns.log" columns.log
python3 "$base/compare.py" <columns.log
if [[ $mode == full ]];then
    ./single balanced.txt 17 7 0 2>balanced.log
    diff -u "$base/balanced.log" balanced.log
    python3 "$base/compare.py" 17 < balanced.log
fi
