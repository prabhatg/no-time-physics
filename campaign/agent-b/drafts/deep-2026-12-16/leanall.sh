export PATH=/root/.elan/bin:$PATH
cd /home/claude/scratch/deep
: > lean.results
for f in $(find lean -name '*.lean' | sort); do
  if grep -q "^import Mathlib" $f; then echo "MATHLIB $f" >> lean.results; continue; fi
  s=$(date +%s); out=$(cd $(dirname $f) && timeout 600 lean $(basename $f) 2>&1); rc=$?; e=$(( $(date +%s)-s ))
  n=$(grep -cE "^\s*(theorem|lemma)\b" $f)
  if [ $rc -eq 0 ] && ! echo "$out" | grep -qiE "error|sorry"; then echo "OK $e s $n $f" >> lean.results; else echo "FAIL rc=$rc $e s $n $f :: $(echo "$out" | head -3 | tr '\n' ' ')" >> lean.results; fi
done
echo DONE >> lean.results
