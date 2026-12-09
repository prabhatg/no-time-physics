"""Verify primary PDFs if supplied locally; no network is needed for standard replay."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

here=Path(__file__).parent
x=json.loads((here/"extraction.json").read_text())
if len(sys.argv)!=3:
    raise SystemExit("usage: python3 audit_sources.py VAUGHAN_PDF SILJEG_PDF")
for path,key,checks in [(sys.argv[1],"xray_source",[
    r"0\.53\s*±\s*0\.04",r"0\.51\s*±\s*0\.05",r"90% confidence intervals",
    r"10 contiguous time intervals lasting 5780",r"second peak moved from ∼ 160 to",r"∼ 270",
    r"04:09:29",r"22:01:28"
]),(sys.argv[2],"map_source",[r"031203\s+880\s+870\s+\(52\)",r"1375\s+1360",r"elongated"])]:
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()==x[key]["sha256"], "unexpected primary PDF revision"
    txt=subprocess.check_output(["pdftotext","-layout",path,"-"],text=True)
    for pattern in checks:
        assert re.search(pattern,txt), f"{key}: source value failed verification: {pattern}"
    print(key,"SHA-256 verified;",len(checks),"source-field checks passed")
