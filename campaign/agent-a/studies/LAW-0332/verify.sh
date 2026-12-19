#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for f in Response Pole Cycle State;do
 if [[ " $* " != *" --skip-lean "* ]];then
    bash proof.sh "$f" > "$t/$f.log"
    diff -u "$f.log" "$t/$f.log"
    echo "$f Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$f.log";then exit 1;fi
done
test "$(cat Response.log Pole.log Cycle.log State.log|grep -c 'axioms:')" = 41
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 22
test "$(grep -c ' sat$' gates.log)" = 18
test "$(ls smt/*.smt2|wc -l)" = 40
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 22 UNSAT 18 SAT with ground witnesses passed'
cp *.py longest.cpp requirements.txt sky-*.dat numerical.sh "$t/"
# Optional split replay requires identical input bytes for each external job.
if [[ -n "${NUMERIC_REPLAY:-}" ]];then
 for f in cells.py chains.py certify.py spectra.py drive.py bridge.py flux.py release.py motion.py steps.py doubling.py cost.py edges.py figure.py sky.py sky-*.dat numerical.sh requirements.txt;do
   cmp "$f" "$NUMERIC_REPLAY/$f"
 done
 cp "$NUMERIC_REPLAY"/*.log "$NUMERIC_REPLAY/witness.svg" "$t/"
 echo 'Independent mechanical and cosmology replay inputs matched'
else
 (cd "$t";bash numerical.sh;python sky.py >sky.log)
fi
for f in certify spectra drive bridge flux release motion steps doubling cost edges sky;do
 python compare.py "$f.log" "$t/$f.log"
 echo "$f passed"
done
diff -u witness.svg "$t/witness.svg"
if [[ -n "${THERMAL_REPLAY:-}" ]];then
 for f in modular.py area.py longest.cpp requirements.txt;do cmp "$f" "$THERMAL_REPLAY/$f";done
 cp "$THERMAL_REPLAY"/{thermal0.dat,thermal5.dat,thermal10.dat,areas.dat} "$t/"
 echo 'Independent modular replay inputs matched'
else
 (cd "$t";python area.py;for u in 0 .5 1;do python modular.py "$u";done)
fi
(cd "$t";python modcheck.py > modcheck.log)
python compare.py modcheck.log "$t/modcheck.log"
(cd "$t";python odd.py > odd.log)
python compare.py odd.log "$t/odd.log"
(cd "$t";python stats.py > stats.log)
python compare.py stats.log "$t/stats.log"
for f in thermal0.dat thermal5.dat thermal10.dat areas.dat;do python compare.py "$f" "$t/$f";done
echo 'Modular profiles, areas and summary checks passed'
echo 'LAW-0332 verification passed'
