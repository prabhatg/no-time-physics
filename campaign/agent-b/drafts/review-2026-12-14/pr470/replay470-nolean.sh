set -uo pipefail
export PATH="/home/claude/scratch/z3v/bin:$PATH"
cd "${1:-/home/claude/scratch/w470/campaign/agent-a/studies/LAW-0217}"
strip() { grep -vE '(^|;| )lean |MATHLIB|LEAN_PATH' "$1"; }
for f in */replay.sh; do strip $f > ${f%.sh}-nolean.sh; done
sed -E 's/^\( for f in [A-Za-z ]+; ?do lean .*/(/' replay.sh | grep -vE "(^|;| )lean |MATHLIB|LEAN_PATH" | sed "s|/replay.sh|/replay-nolean.sh|g" > replay-nolean.sh
time bash replay-nolean.sh; rc=$?
rm -f replay-nolean.sh */replay-nolean.sh
exit $rc
