#!/bin/sh
# Restore Agent B's Beads graph into a NEW directory.  Usage: sh restore.sh /absolute/path/to/new-workspace
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
target="${1:?give an absolute path for the new workspace}"
[ ! -e "$target/.beads" ] || { echo "refusing to overwrite an existing workspace at $target" >&2; exit 1; }
(cd "$here" && sha256sum -c snapshot.sha256)
mkdir -p "$target"
cd "$target"
[ -d .git ] || git init -q .
BD_NON_INTERACTIVE=1 bd init --non-interactive -p probe >/dev/null
bd metrics off >/dev/null 2>&1 || true
bd import "$here/beads.jsonl"
bd export --all -o "$target/roundtrip.jsonl" >/dev/null
python3 - "$here/beads.jsonl" "$target/roundtrip.jsonl" <<'PY'
import json, sys
def load(path):
    out = {}
    for line in open(path):
        if line.strip():
            rec = json.loads(line)
            out[rec.get("id")] = (rec.get("title"), rec.get("status"), sorted((d.get("depends_on_id"), d.get("type")) for d in rec.get("dependencies") or []))
    return out
a, b = load(sys.argv[1]), load(sys.argv[2])
assert a == b, "restored graph differs from the snapshot"
print("restored", len(b), "beads; ids, titles, statuses and dependencies match the snapshot")
PY
bd ready
