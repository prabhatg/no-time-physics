#!/usr/bin/env bash
# Rerun the a16 check. Agent A's LAW-0146 files at f31dfd09 are copied in unchanged and hash-checked.
set -euo pipefail
cd "$(dirname "$0")"
for f in ambient.py cup.py obstruction.py couplings.csv; do git show f31dfd09:campaign/agent-a/studies/LAW-0146/$f > $f; done
sha256sum -c agentA_inputs.sha256
(python3 q1_twist.py 0111 16 1,-2/3,7/5; for s in 12,13,16,17 18,19,22,23; do python3 q1_twist.py 0111 $s 1,-2/3; done
 for s in 12,13,15,16 17,18,20,21; do python3 q1_twist.py 1110 $s 1,-2/3; done) 2>&1 | grep -v '^End\|^TX' | diff -u q1_twist.out -
(for s in 16 12,13,16,17 18,19,22,23; do python3 q2_pin.py 0111 $s; done
 for s in 12,13,15,16 17,18,20,21; do python3 q2_pin.py 1110 $s; done) 2>&1 | grep -v '^End\|^TX' | diff -u q2_pin.out -
(python3 q3_control.py 0111; python3 q3_control.py 1110) 2>&1 | grep -v '^End\|^TX' | diff -u q3_control.out -
rm -f ambient.py cup.py obstruction.py couplings.csv
echo 'a16 check reproduced'
