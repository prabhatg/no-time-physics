#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python "$here/freeze/predict.py"
(cd "$here/freeze" && python -m unittest -v test_score_roots.py)
python "$here/direct-extraction/extract_roots.py" "$here/inputs/zero_crossing_DSSP_data.txt" >/dev/null
python "$here/raw-fit/verify_raw_fit.py" "$here/inputs/EMM_shifts.txt"
python "$here/freeze/score_roots.py" "$here/direct-extraction/observed-roots.json"
(cd "$here" && sha256sum -c SHA256SUMS)
