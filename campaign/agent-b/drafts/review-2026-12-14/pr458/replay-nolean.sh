# Agent B: replay of LAW-0211 with every Lean (Mathlib) step removed; all Python and hash steps unchanged.
set -euo pipefail
export PATH="/home/claude/scratch/z3v/bin:$PATH"
cd /home/claude/scratch/c458/wt/campaign/agent-a/studies/LAW-0211
strip() { grep -vE '(^|;| )lean |MATHLIB|LEAN_PATH' "$1"; }
for f in */replay.sh; do strip $f > ${f%.sh}-nolean.sh; done
strip replay.sh | sed 's#/replay.sh#/replay-nolean.sh#g' > replay-nolean.sh
bash replay-nolean.sh
rm -f replay-nolean.sh */replay-nolean.sh
