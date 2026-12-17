#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 volume.sha256 soft.sha256 light.sha256
lean Rival.lean | diff -u Rival.log -
python identities.py | diff -u identities.log -
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
python propose.py > "$d/fresh"
diff -u boxes.csv "$d/fresh"
python check.py "$d/fresh" | diff -u check.log -
# A positive control on rejection. Corrupt the first proposed rest root.
sed '2s/12888911,12888913/12890000,12890002/' "$d/fresh" >"$d/bad"
if python check.py "$d/bad" >"$d/reject" 2>&1;then exit 1;fi
grep -q 'assert l.*>0 and h.*<0' "$d/reject"
echo "Verified hypercubic rival, moving gaps and corrupted-box rejection"
