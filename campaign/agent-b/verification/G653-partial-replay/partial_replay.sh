#!/bin/sh
# Agent B: partial replay of LAW-0047 (G653). Everything in replay.sh except the Lean and Z3 steps, which this workspace cannot run.
set -eu
cd "$1"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c FROZEN.sha256 | tail -1
sha256sum -c SHA256SUMS | grep -vc ": OK$" || true
tmp=$(mktemp -d)
git clone -q -b main history.bundle "$tmp/history"
test "$(git -C "$tmp/history" rev-parse 'HEAD~1^{tree}')" = 466d0f2bc79c051b7eab39f6d425c47c6fe1f713 && echo "history: freeze tree matches"
test "$(git -C "$tmp/history" rev-parse 'HEAD^{tree}')" = 952730fc940ff4cd591e8165d3e124bbc52138b7 && echo "history: score tree matches"
git -C "$tmp/history" ls-files | while read -r f;do cmp "$f" "$tmp/history/$f";done && echo "history: every tracked file equals the archive's"
python --version
python predict.py
sha256sum -c FROZEN.sha256 | grep -c ": OK$"
python apparatus.py
python score.py
python audit.py
python balance.py
python figure.py
echo "SKIPPED: lean Ports.lean; z3 support.smt2 (neither tool is installed here)"
sha256sum -c SHA256SUMS | grep -c ": OK$"
sha256sum -c SHA256SUMS | grep -v ": OK$" || echo "every file in SHA256SUMS matches after regeneration"
echo "LAW-0047 partial replay finished: Python forecast, apparatus, score, audit, balance and figure"
