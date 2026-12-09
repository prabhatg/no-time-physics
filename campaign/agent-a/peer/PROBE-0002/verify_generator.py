"""Regenerate the disclosed source's full optical and stage output at its exact seed and salt."""
import json
import runpy
import tempfile
from pathlib import Path
from unittest.mock import patch

here=Path(__file__).resolve().parent
origin=here/"revealed/upstream"
sealed=origin/"reveal/sealed-truth-and-stage.json"
truth=json.loads(sealed.read_text())
source=runpy.run_path(str(origin/"reveal/sealed-source/make_specimens.py"))
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/"optics.json"; stages=Path(tmp)/"stages.json"
    with patch("secrets.randbits",return_value=int(truth["seed"])),patch("secrets.token_hex",return_value=truth["salt"]):
        source["main"](origin/"design.json",out,stages,False)
    if out.read_bytes()!=(here/"inputs/optical-records.json").read_bytes():raise ValueError("optical generator replay differs from public input")
    if stages.read_bytes()!=sealed.read_bytes():raise ValueError("stage generator replay differs from disclosed data")
print("Unmodified committed generator reproduced the original public optical JSON and sealed-stage JSON byte for byte using disclosed random draws.")
