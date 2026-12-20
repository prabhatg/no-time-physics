#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py "$tmp"
export PYTHONDONTWRITEBYTECODE=1
for test in past spectrum vacuum gates growth diagnostics; do
  (cd "$tmp"; python "$test.py") > "$tmp/$test.log"
  diff -u "$test.log" "$tmp/$test.log"
  echo "$test.log exact"
done
cmp orders.csv "$tmp/orders.csv"
echo 'orders.csv exact'
grep '^totals 19 UNSAT 9 SAT$' gates.log
if [[ "${1:-}" != "--skip-lean" ]]; then
  lean Spectrum.lean | tee "$tmp/Spectrum.log"
  diff -u Spectrum.log "$tmp/Spectrum.log"
  test "$(wc -l < Spectrum.log)" = 23
  if grep -Eq 'sorryAx|error:|warning:' Spectrum.log; then exit 1; fi
  echo '23 Lean statements matched'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
