#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
input=""
if [[ -n ${1:-} ]]; then input=$(realpath "$1"); fi
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256 --quiet
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp/work"
cd "$tmp/work"
unzip -qo tables.zip
mkdir ../ref
unzip -qo tables.zip -d ../ref
if [[ -n "$input" ]]; then
  python extract.py "$input" | diff -u extract.log -
  cmp charges.csv "$src/charges.csv"
  python gut.py "$input" | diff -u gut.log -
  python refine.py "$input" | diff -u refine.log -
  python followups/crosswalk.py "$input" | diff -u followups/crosswalk.log -
  file="$input/sms202.m"
  if [[ ! -f "$file" ]]; then file="$file.gz"; fi
  python independent/cuts.py "$file" | diff -u independent/cuts.log -
  echo VERIFIED raw sources, indices, independent cuts and crosswalk
else
  echo 'CONDITIONAL using pinned extracted charges and index inputs. See README for raw replay.'
fi
for f in scan envelope link audit publish tetra physical reciprocal/reciprocal independent/overlaps followups/mixed5273;do
 python "$f.py" | diff -u "$f.log" -
 echo VERIFIED "$f"
done
for f in ../ref/*;do cmp "$f" "$(basename "$f")";done
for f in decision.csv finite.csv survivors.csv weak.csv unresolved-gut.csv singlet.csv mix.csv;do cmp "$f" "$src/$f";done
python figure.py | diff -u screen.svg -
(cd terminal;python bound.py | diff -u bound.log -)
lean Selection.lean | diff -u Selection.log -
(cd reciprocal;lean Reciprocal.lean | diff -u lean.log -)
(cd independent;lean Kernel.lean | diff -u lean.log -)
echo VERIFIED Lean, bounded support certificate, tables, figure and LAW-0152
