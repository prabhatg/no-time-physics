#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c MANIFEST.sha256 --quiet
sha256sum -c freeze.sha256 design.sha256
src=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r . "$work/test"
cd "$work/test"
for audit in anomaly wgc survey; do bash "$audit/replay.sh"; echo "VERIFIED $audit"; done
rm precision.svg witness.csv
for f in frame verify hill joint history; do
 python "$f.py" >"$f.log"
 diff -u "$src/$f.log" "$f.log"
 echo "VERIFIED $f"
done
cmp precision.svg "$src/precision.svg"
cmp witness.csv "$src/witness.csv"
test "$(cat anomaly/audit.log wgc/test.log survey/ident.log joint.log|grep -Eic '(^unsat| (un)?sat$)')" -eq 44
lean Ledger.lean |diff -u Ledger.log -
test "$(wc -l <Ledger.log)" -eq 26
if grep -Eq 'sorryAx|ofReduceBool|native' Ledger.log; then exit 1; fi
echo 'VERIFIED LAW-0166. 26 Lean identities, 44 Z3 checks, exact flavor witness, hilltop and distance enclosures. Physical realization unresolved.'
