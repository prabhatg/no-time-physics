# Agent B: replay of LAW-0210 with every Lean (Mathlib) step removed; all Python and hash steps unchanged.
set -euo pipefail
export PATH="/home/claude/scratch/z3v/bin:$PATH"
cd /home/claude/scratch/c456/wt/campaign/agent-a/studies/LAW-0210
strip() { grep -vE '(^|;| )lean |MATHLIB|LEAN_PATH' "$1"; }
for m in gravity charge decay records bath color; do strip $m/replay.sh > $m/replay-nolean.sh; done
strip replay.sh | sed 's#bash "$m/replay.sh"#bash "$m/replay-nolean.sh"#' > replay-nolean.sh
bash replay-nolean.sh
rm -f replay-nolean.sh */replay-nolean.sh
