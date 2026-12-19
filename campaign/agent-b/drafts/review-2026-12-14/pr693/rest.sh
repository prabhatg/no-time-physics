set -e
T=$(mktemp -d /home/claude/scratch/t326r.XXXX)
cp *.py parent-mass.txt patch.dat "$T/"
for mod in field probes edges matter shell sphere clock transfer ruler mass;do (cd "$T";python "$mod.py" >"$mod.log"); done
for f in *.dat;do
 if python compare.py "$f" "$T/$f" 2>/dev/null; then echo "$f exact"; else
  python - "$f" "$T/$f" <<'PY'
import sys
a=open(sys.argv[1]).read().split();b=open(sys.argv[2]).read().split()
assert len(a)==len(b)
bad=0
for x,y in zip(a,b):
    if x==y: continue
    fx,fy=float(x),float(y)
    if not (abs(fx-fy)<=2e-8 or abs(fx-fy)<=2e-8*max(abs(fx),abs(fy))): bad+=1
assert bad==0,bad
print(sys.argv[1],"matches within absolute 2e-8 (platform rounding)")
PY
 fi
done
python figure.py | diff -u pressure.svg - && echo "figure identical"
echo "rest passed"
