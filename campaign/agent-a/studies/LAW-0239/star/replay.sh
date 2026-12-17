#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c repair.sha256
for x in checks star repair
do
  python "$x.py" | python ../compare.py "$x.log"
done
echo 'Verified fluid constraints, TOV, fixed-current nuclear response and weak repair controls'
