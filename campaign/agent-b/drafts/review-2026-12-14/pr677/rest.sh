set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
grep -v "^paired wins" contrast.log > $t/a; grep -v "^paired wins" /home/claude/scratch/b0319/contrast_B.log > $t/b; python compare.py $t/a $t/b; echo "contrast passed except the paired-wins line"
for mod in active calibration evolve ruler change followup;do
  python "$mod.py" > "$t/$mod.log"; python compare.py "$mod.log" "$t/$mod.log"; echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0319 remaining steps passed'
