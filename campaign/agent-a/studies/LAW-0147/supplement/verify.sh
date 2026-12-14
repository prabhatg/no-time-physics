#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
(cd .. && sha256sum -c MANIFEST.sha256)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ../*.py ../*.csv ../observer.log ./*.lean ./*.py "$tmp/"
export MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
cd "$tmp"
lean First.lean >First.log
test "$(grep -c "^'" First.log)" = 5
python figure.py
python exchange.py >exchange.log
python fourth.py >fourth.log
for k in First.log forecast.png exchange.log fourth.log; do cmp "$OLDPWD/$k" "$k"; echo "$k matches"; done
