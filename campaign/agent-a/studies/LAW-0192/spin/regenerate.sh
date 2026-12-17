#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=$(realpath "${1:?supply an empty directory}")
test -d "$d" && test -z "$(ls -A "$d")" || exit 1
p=../../LAW-0191/weyl/case1024_68.json.gz
test -f "$p"
for row in '128 24 .95 .98' '256 30 .96 .98' '512 49 .995 .9995' '256 32 .93 .967' '512 64 .92 .959' '1024 128 .90 .949';do
    read -r n k r m <<<"$row"
    python search.py "$d" "$n" "$k" - "$r" "$m" 160
done
python search.py "$d" 1024 68 "$p" .999 .9999 500
python only.py 512 47 .9996 1700 "$d"
python only.py 1024 66 .999 540 "$d"
for pair in 128_23 256_29;do
    python gaugedual.py "cert/dual$pair.json.gz" .01 "$d/field$pair.json" 600
done
for row in '512 46 400 .015' '1024 64 200 .02';do
    read -r n k steps r <<<"$row"
    python altdual.py "$n,$k" .999 "$d/seed" "$((steps+5))"
    gzip -cn "$d/seed$steps" >"$d/seed.gz"
    python gaugedual.py "$d/seed.gz" "$r" "$d/field${n}_$k.json" 1500
done
mkdir "$d/cert"
here=$PWD
(cd "$d"; python "$here/pack.py" case*.json only*.json; for a in field*.json;do gzip -cn "$a" >"cert/$a.gz";done)
