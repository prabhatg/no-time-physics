# Lean-free replay of LAW-0220: a stand-in `lean` echoes each committed .log, so every Python, Z3, Arb
# and checksum step runs for real while the Lean proofs themselves are not re-checked.
set -uo pipefail
export PATH="/home/claude/scratch/fakelean:/home/claude/scratch/z3v/bin:$PATH" MATHLIB_ROOT=/nonexistent
time bash "${1:-/home/claude/scratch/w475/campaign/agent-a/studies/LAW-0220}/replay.sh"
