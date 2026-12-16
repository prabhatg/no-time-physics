set -uo pipefail
export PATH="/home/claude/scratch/fakelean:/home/claude/scratch/z3v/bin:$PATH" MATHLIB_ROOT=/nonexistent
S=/home/claude/scratch/w480/campaign/agent-a/studies
for L in LAW-0222 LAW-0221; do echo "== $L"; ( time bash $S/$L/replay.sh ) > /home/claude/scratch/b468/replay-${L}.out 2>&1; echo "rc=$?" >> /home/claude/scratch/b468/replay-${L}.out; done
