#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Delay.lean | diff -u lean.log -
for f in guards model window meter precision sparse;do
 python "$f.py" | diff -u "$f.log" -
done
python independent.py
echo 'Verified positive transfer rivals, all four doubled windows, exact sparse dual and discrimination budgets'
