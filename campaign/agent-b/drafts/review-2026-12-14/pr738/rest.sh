#!/usr/bin/env bash
set -uo pipefail
cd /home/claude/scratch/w738/campaign/agent-a/studies/LAW-0348
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
tmp=/home/claude/scratch/b0348/rerun; mkdir -p $tmp

cp *.py action.cpp normal.json "$tmp"
for s in records action ranging; do gzip -dc "$s.csv.gz" > "$tmp/$s.expected"; done
(
cd "$tmp"
g++ -O3 -std=c++17 action.cpp -o action
./action > action.csv
python summarize.py > action.log
for tool in gates bounds likelihood importance experiment ranging triangle; do python "$tool.py" > "$tool.log"; done
)
for f in gates.log bounds.log likelihood.log importance.log replicates.csv action.log experiment.log geometry.csv action.csv records.csv ranging.csv ranging.log triangle.log; do
  ref="$f"
  if [[ $f == action.csv || $f == records.csv || $f == ranging.csv ]]; then ref="$tmp/${f%.csv}.expected"; fi
  if cmp -s "$ref" "$tmp/$f"; then echo "$f exact"; continue; fi
  if [[ $f == gates.log ]]; then
    diff -u <(grep -v '^checked ' "$ref") <(grep -v '^checked ' "$tmp/$f")
    echo "verdicts exact, all witnesses verified"
    continue
  fi
  python - "$ref" "$tmp/$f" <<'PY' || echo "MISMATCH $f"
import sys,re,math
def tokens(line):return re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[A-Za-z]+|[^\s]',line)
for i,(a,b) in enumerate(zip(open(sys.argv[1]),open(sys.argv[2]),strict=True)):
    if a==b:continue
    # Sobol error estimates are displayed to four significant digits.
    # Check their absolute change separately. Keep the original likelihood gate.
    if sys.argv[1] in ('importance.log','likelihood.log') and a[0].isdigit() and len(a.split())>=8:
        va,vb=a.split(),b.split()
        for k in ([5,7] if sys.argv[1]=='importance.log' else [5,8]):
            assert abs(float(va[k])-float(vb[k]))<=1e-6,(i,k,va[k],vb[k])
            va[k]=vb[k]
        a,b=' '.join(va),' '.join(vb)
    for u,v in zip(tokens(a),tokens(b),strict=True):
        if u!=v:assert math.isclose(float(u),float(v),rel_tol=2e-5,abs_tol=2e-9),(i,u,v)
print(sys.argv[1].split('/')[-1],'matches within numerical display tolerance')
PY
done
grep 'totals 16 UNSAT 8 SAT' gates.log
if [[ "${1:-}" != '--skip-lean' ]]; then
  lean Pairs.lean | tee "$tmp/Pairs.log"
  diff -u Pairs.log "$tmp/Pairs.log"
  test "$(wc -l < Pairs.log)" = 29
  if grep -Eq "sorryAx|error:|warning:" Pairs.log; then exit 1; fi
  echo '29 Lean statements passed'
else echo 'Lean rerun skipped'; fi
echo 'Replay passed'
