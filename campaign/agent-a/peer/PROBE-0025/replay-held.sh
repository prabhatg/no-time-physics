#!/bin/sh
# From a repository checkout, run sh campaign/agent-a/peer/PROBE-0025/replay-held.sh
set -eu
audit=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ref=f47724501329f5ee9ee238fb1cd0df0cc4766862
base=campaign/agent-b/probes/PROBE-0025
if ! git cat-file -e "$ref^{commit}" 2>/dev/null; then
    git fetch --filter=blob:none --depth=1 origin "$ref"
fi
git archive -o "$tmp/source.tar" "$ref:$base" commissioning/units.csv held/public.csv held/calls.csv held/calls-summary.json held/seeds.json reveal/ledger.csv reveal/seed-b.txt reveal/hidden.json reveal/escrow-key.txt escrow/sealed-escrow.tar.enc
tar xf "$tmp/source.tar" -C "$tmp"
python3 -B "$audit/recount.py" "$tmp" > "$tmp/report"
diff -u "$audit/recount.txt" "$tmp/report"
cat "$tmp/report"
