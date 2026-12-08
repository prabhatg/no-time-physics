"""Run a fresh prediction lock and coordinate-free endpoint simulations."""
from pathlib import Path
import hashlib
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
for fn in ("protocol.sha256","lock.sha256"):
    for line in (ROOT/fn).read_text().splitlines():
        h,name=line.split()
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h
with tempfile.TemporaryDirectory() as dest:
    for args in (["predict","--out",dest],["score","--lock",dest,"--out",dest]):
        subprocess.run([sys.executable,str(ROOT/"run.py"),*args],check=True)
    for p in Path(dest).iterdir():
        if p.suffix==".svg":
            assert ET.parse(p).getroot().tag.endswith("svg")
        else:
            assert (ROOT/p.name).read_bytes()==p.read_bytes(),p.name
    print("Exact tables reproduced; byte-identical products:",
          all(p.read_bytes()==(ROOT/p.name).read_bytes() for p in Path(dest).iterdir()))
