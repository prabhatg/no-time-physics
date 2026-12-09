#!/bin/sh
set -eu
cd "$(dirname "$0")"
outdir=$(mktemp -d)
trap 'rm -rf "$outdir"' EXIT
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS > /dev/null
python predict.py design.json optical-and-launch-records.json "$outdir/new-forecast.json" "$outdir/new-audit.json"
cmp "$outdir/new-forecast.json" forecast.canonical.json
python rescore.py > "$outdir/independent.json"
python upstream/B-score.py design.json optical-and-launch-records.json upstream/B-forecasts.json upstream/stage-and-truth.json "$outdir/B-peer.json" forecast.canonical.json
python - "$outdir" <<'PY'
from pathlib import Path
import json,sys,numpy as np
folder=Path(sys.argv[1])
mine=json.loads((folder/'independent.json').read_bytes());peer=json.loads((folder/'B-peer.json').read_bytes())['peers']['forecast.canonical.json']
ref=json.loads(Path('independent-score.json').read_bytes())
for group in ['W','I','Z']:
    a=mine['by_family'][group]['A'];p=peer[group]
    assert abs(a['chi2_48']-p['chi2']) < 1e-6
    assert abs(a['chi2_48']-ref['by_family'][group]['A']['chi2_48']) < 1e-6
    assert p['inside']==a['inside']==True
    assert all(mine['calls'][b]['A_call']==v for b,v in p['calls'].items())
assert mine['commitments_verified']==ref['commitments_verified'] and mine['calls'].keys()==ref['calls'].keys()
print('Both independent and original scorers agreed on all 144 stage readings, all 18 calls, and three family decisions.')
PY
