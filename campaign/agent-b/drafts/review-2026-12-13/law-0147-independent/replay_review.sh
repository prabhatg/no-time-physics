#!/usr/bin/env bash
cd /home/claude/scratch/r323c/audit
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD"
PY=/home/claude/scratch/z3v/bin/python
run(){ log=$1; shift; s=$(date +%s); "$PY" "$@" > /tmp/rr_$$.log 2>/tmp/rr_err_$$.log; rc=$?; if diff -q "$log" /tmp/rr_$$.log >/dev/null; then r=MATCH; else r=DIFF; fi; echo "$log rc=$rc $r $(( $(date +%s)-s ))s"; [ $r = DIFF ] && diff "$log" /tmp/rr_$$.log | head -20; tail -3 /tmp/rr_err_$$.log; }
run polar.log polar.py
run quadratic6.log quadratic6.py
run cross6.log cross6.py
run linear6.log linear6.py 1 2 12 11
run reciprocal.log reciprocal.py
run branches/axes.log branches/axes.py
run mass2.log mass2.py
run reduce6.log reduce6.py
run certificate.log certificate.py
sha256sum -c --quiet MANIFEST.sha256 && echo manifest-ok
echo ALLDONE
