#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Feedback.lean |diff -u lean.log -
for f in geometry guards scales ring;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified scalar feedback, grounded curl, Ward, charged gap constants, reverse-loop cost and ring'
