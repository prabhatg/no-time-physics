"""Cross-check the paper's Table 2 using independent PDF-layout and article-HTML parsers."""
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

class Table2(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active=False
        self.row=None
        self.cell=None
        self.rows=[]
        self.direction=None
    def handle_starttag(self, tag, attrs):
        p=dict(attrs)
        if tag=="table" and p.get("id")=="S3.T2.2":
            self.active=True
        if not self.active:
            return
        if tag=="tr": self.row=[]
        if tag=="td": self.cell=[]
        if tag=="math" and "downarrow" in p.get("alttext",""): self.direction="down"
        if tag=="math" and "uparrow" in p.get("alttext",""): self.direction="up"
    def handle_data(self,data):
        if self.active and self.cell is not None:
            self.cell.append(data)
    def handle_endtag(self,tag):
        if not self.active: return
        if tag=="td":
            self.row.append("".join(self.cell).strip().replace("−","-")); self.cell=None
        elif tag=="tr":
            if len(self.row)==6 and re.fullmatch(r"6\d{3}(?:-\d+)?", self.row[0]):
                self.rows.append((self.direction,*self.row))
            self.row=None
        elif tag=="table": self.active=False


def pdf_rows(pdf):
    s=subprocess.check_output(["pdftotext","-layout",str(pdf),"-"],text=True,stderr=subprocess.PIPE)
    s=s.split("Table 2: Key data for each run",1)[1]
    rows=[]
    field=None
    for line in s.splitlines():
        if re.match(r"^\s*B0 ↓\s*",line): field="down"
        if re.match(r"^\s*B0 ↑\s*",line): field="up"
        m=re.match(r"^\s*(6\d{3}(?:-\d+)?)\s+(0\.\d+)\s+(3\.\d+)\s+(\d+\.\d+)\s+([+-]?\d+)\s+(\d+\.\d+)\b",line)
        if m: rows.append((field,*m.groups()))
    return rows

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

if __name__=="__main__":
    args=argparse.ArgumentParser()
    args.add_argument("--pdf",type=Path,required=True)
    args.add_argument("--html",type=Path,required=True)
    args.add_argument("--out",type=Path,default=Path("table2.csv"))
    a=args.parse_args()
    parser=Table2(); parser.feed(a.html.read_text())
    rows=pdf_rows(a.pdf)
    if rows!=parser.rows:
        raise ValueError("Independent transcriptions differ")
    if [r[0] for r in rows] != ["down"]*7+["up"]*9:
        raise ValueError("Field labels or number of retained runs differ")
    cols=["direction","run","visibility","R_n_over_Hg","B_Hg_nT","g_z_pT_per_cm","mean_Bt2_nT2"]
    with a.out.open("w") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(cols);w.writerows(rows)
    print(json.dumps({"source_pdf_sha256":digest(a.pdf),"source_html_sha256":digest(a.html),
        "table2_sha256":digest(a.out),"compared_entry_cells":len(rows)*6,"n_down":7,"n_up":9,
        "paired_run_labels":["6027-8","6040-1"]},indent=2))
