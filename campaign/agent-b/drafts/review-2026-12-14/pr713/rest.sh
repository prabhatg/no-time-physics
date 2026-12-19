# Agent B: verify.sh with only the figure step removed. figure.py needs matplotlib, which is not
# installed here; installing it needs the user's yes. All figure data files are still compared.
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Layer >"$d/Layer.log"
  diff -u Layer.log "$d/Layer.log"
  echo 'Lean 31 theorems checked'
else echo 'Lean log only, fresh build skipped';fi
if grep -E 'sorryAx|warning|error:' Layer.log;then exit 1;fi
test "$(wc -l <Layer.log)" = 31
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 25
test "$(grep -c ' sat$' gates.log)" = 15
test "$(ls smt/*.smt2|wc -l)" = 40
for f in smt/*.smt2;do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log;done
echo 'Z3 25 UNSAT and 15 SAT with ground witnesses passed'
cp *.py *.cpp fix-{zero,mass}.dat "$d/"
if [[ -n "${FIX_REPLAY:-}" ]];then
 for f in ar.py ar_links.cpp response.cpp fix.py fix-zero.dat fix-mass.dat;do cmp "$f" "$FIX_REPLAY/$f";done
 cp "$FIX_REPLAY"/fix.{dat,log} "$d/"
 echo 'Verified inputs for separate fixed-space runs'
else
 (cd "$d";python fix.py >fix.log)
fi
if [[ -n "${CONTROL_REPLAY:-}" ]];then
 for f in ar.py ar_links.cpp hosts.cpp hosts.py layers.py improve.py stable.py tensor.py trace.py flux.cpp flux.py fix-zero.dat clock.py clock_stats.py;do cmp "$f" "$CONTROL_REPLAY/$f";done
 cp "$CONTROL_REPLAY"/{hosts,clock,flux}.{dat,log} "$d/"
 echo 'Verified inputs for separate host, clock and flux runs'
else
 (cd "$d";python hosts.py >hosts.log;python clock.py >clock.dat;python clock_stats.py >clock.log;python flux.py >flux.log)
fi
if [[ -n "${RESERVE_REPLAY:-}" ]];then
 for f in tensor.py stable.py trace.py improve.py layers.py reserve.py;do cmp "$f" "$RESERVE_REPLAY/$f";done
 cp "$RESERVE_REPLAY"/{reserve,layers}.{dat,log} "$RESERVE_REPLAY"/{improve.log,layers.rat,shapes.dat} "$d/"
 echo 'Verified inputs for separate moment and held-wavelength runs'
else
 (cd "$d";python layers.py >layers.log;python reserve.py >reserve.log;python improve.py >improve.log)
fi
if [[ -n "${POST_REPLAY:-}" ]];then
 for f in ar.py ar_links.cpp response.cpp fix.py ladder.py match.py match_stats.py;do cmp "$f" "$POST_REPLAY/$f";done
 cp "$POST_REPLAY"/{match,ladder}.{dat,log} "$d/"
 echo 'Verified inputs for separate rank and moment reruns'
else
 (cd "$d";python ladder.py >ladder.log;python match.py >match.dat;python match_stats.py >match.log)
fi
(cd "$d";for f in tensor stable trace trace_limit mellin lat lat_diag steps edge;do python "$f.py" >"$f.log";done)
exact=yes
for f in *.dat *.log layers.rat;do
 case "$f" in gates.log|Layer.log|*-failure.log|reserve-first.log)continue;;esac
 if ! cmp -s "$f" "$d/$f";then
   [[ "$f" != layers.rat ]]
   python compare.py "$f" "$d/$f"
   exact=no
 fi
done
echo "Data replay passed without the figure. Byte-identical $exact."
