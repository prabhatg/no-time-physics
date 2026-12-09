"""Adapt the reader identifier spelling after verifying both originally committed bytes."""
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
RECEIPTS = {
    'one': 'b721ee0212f3023891654bf70e8f57ae6b282b0ac5f64f288c6bcb9da238dced',
    'two': '80a7379ee5cc75132ad2efca809a7a4fb13c7dccccb821f78283c68fd77beb0a',
}
for reader, receipt in RECEIPTS.items():
    folder = BASE / 'readers' / reader
    original = (folder / 'reader.json').read_bytes()
    if hashlib.sha256(original).hexdigest() != receipt or original.count(b'"reader_id":') != 1:
        raise ValueError('unexpected reader bytes or identifier')
    adjusted = original.replace(b'"reader_id":', b'"reader":', 1)
    before, after = map(json.loads, (original, adjusted))
    if 'reader' in before or before.pop('reader_id') != after.pop('reader') or before != after:
        raise ValueError('adapter may change only the identifier key')
    (folder / 'score-input.json').write_bytes(adjusted)
