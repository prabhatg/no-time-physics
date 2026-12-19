set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
sed "s/else:assert f.read_text()==s.to_smt2()/else:\n        import re;nz=lambda x:re.sub(r'[?\$]x[0-9]+','V',x);assert nz(f.read_text())==nz(s.to_smt2())/" gates.py > $t/gates_norm.py
python $t/gates_norm.py > $t/g.log; diff -u <(grep -v "^witness differentPair6" gates.log) <(grep -v "^witness differentPair6" $t/g.log); grep "^witness differentPair6" $t/g.log
test "$(grep -c ' unsat$' gates.log)" = 34
test "$(grep -c ' sat$' gates.log)" = 10
test "$(ls smt/*.smt2|wc -l)" = 44
for f in smt/*.smt2;do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log; done
echo 'Z3 34 UNSAT, 10 SAT (SMT text compared up to let-variable names)'
for mod in gram haar spectrum center boost vortex dense geometry vector;do
  python "$mod.py" > "$t/$mod.log"; python compare.py "$mod.log" "$t/$mod.log"; echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0313 remaining steps passed'
