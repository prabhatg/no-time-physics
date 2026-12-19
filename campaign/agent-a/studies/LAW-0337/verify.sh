#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Exchange >"$d/Exchange.log"
  diff -u Exchange.log "$d/Exchange.log"
  echo 'Lean 41 theorems checked'
else echo 'Lean log only, fresh build skipped';fi
if grep -E 'sorryAx|warning|error:' Exchange.log;then exit 1;fi
test "$(wc -l <Exchange.log)" = 41
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 30
test "$(grep -c ' sat$' gates.log)" = 18
test "$(ls smt/*.smt2|wc -l)" = 48
for f in smt/*.smt2;do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log;done
echo 'Z3 30 UNSAT and 18 SAT with ground witnesses passed'
cp *.py *.cpp repeat.sh mc.sh direct.sh rival-input.dat "$d/"
if [[ -n "${GRID_REPLAY:-}" ]];then
 for f in layers.py tensor.py trace.py stable.py improve.py scalar.py refine.py exchange.py windows.py repeat.sh;do cmp "$f" "$GRID_REPLAY/$f";done
 cp "$GRID_REPLAY"/{exchange.log,windows.log,matrix680.dat,matrix792.dat,low256.dat,low384.dat} "$d/"
 echo 'Separate grid rerun inputs verified'
else (cd "$d";bash repeat.sh);fi
if [[ -n "${MC_REPLAY:-}" ]];then
 for f in phase.cpp mc.sh;do cmp "$f" "$MC_REPLAY/$f";done
 cp "$MC_REPLAY"/{phase.log,orders.dat,blocks.dat,chains.dat} "$d/"
 echo 'Separate ladder rerun inputs verified'
else (cd "$d";bash mc.sh);fi
if [[ -n "${DIRECT_REPLAY:-}" ]];then
 for f in direct.cpp direct.sh;do cmp "$f" "$DIRECT_REPLAY/$f";done
 cp "$DIRECT_REPLAY/direct.dat" "$d/"
 echo 'Separate field ladder inputs verified'
else (cd "$d";bash direct.sh);fi
(cd "$d"
 g++ -std=c++17 -O3 content.cpp -o ./content
 ./content >content.dat
 for s in content odds extension degree direct kinetic;do python "$s.py" >"$s.log";done
 python scalar.py >surfaces.log
 python exploratory.py >boundary.log
 for s in refine symbol rival sources stress phase_stats induce induce_exact halo halo_growth bath bath_gravity;do python "$s.py" >"$s.log";done
 python probe.py >probe.dat
 python probe_grid.py >probe_grid.dat
 python probe_stats.py >probe.log
 if [[ " $* " != *" --skip-figure "* ]];then python figure.py;fi)
exact=yes
for f in *.dat *.log;do
 case "$f" in gates.log|Exchange.log|first512.dat|first680.dat|grids-first.log|first-refinement.log)continue;;esac
 if ! cmp -s "$f" "$d/$f";then
   [[ "$f" != orders.dat && "$f" != chains.dat && "$f" != content.dat && "$f" != direct.dat && "$f" != blocks.dat ]]
   python compare.py "$f" "$d/$f"
   exact=no
 fi
done
if [[ " $* " == *" --skip-figure "* ]];then echo 'Figure regeneration skipped'
elif ! cmp -s results.svg "$d/results.svg";then echo 'Rendering changed. Figure data compared above.'; exact=no;fi
echo "Replay passed. Byte-identical $exact. Historical first grids checked by hash only."
