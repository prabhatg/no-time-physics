"""Recover the frozen four-vector and its marginal covariance from the exact author PDF."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import fitz
import numpy as np

SOURCE = "c952e64bcb052d6658958e0d353f779239106ea9f8f2fb51510de01573dc1a6d"
NUM = r"-?\d+(?:\.\d+)?"

def poppler_table(pdf, page):
    return subprocess.check_output(
        ["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(pdf), "-"],
        text=True).replace("−", "-")

def matrix(rows):
    a = np.eye(4)
    for i,row in enumerate(rows):
        assert len(row) == i+1 and row[-1] == 1
        a[i,:i+1] = row
        a[:i+1,i] = row
    return a.tolist()

def poppler_read(pdf):
    tab = poppler_table(pdf,13).split("Table 3:")[1].split("are the set")[0]
    data = []
    for i in range(1,5):
        row = re.search(rf"^\s*{i}\s+[^\n]*±[^\n]*$",tab,re.M)[0]
        data.append([float(v) for v in re.findall(NUM,row)[-3:]])
    tab = poppler_table(pdf,18)
    def widths(label):
        row = re.search(rf"^{label}\s+[^\n]*$",tab,re.M)[0]
        return [float(v)/100 for v in re.findall(NUM,row)[-4:]]
    stat, syst = widths("Statistical"), widths("Total systematic")
    t10,t11 = poppler_table(pdf,27).split("Table 11:")
    def lower(text):
        rows=[]
        for line in text.splitlines():
            match = re.match(r"^\s*\(κy\s*′\s*\)([1-4])\s+(.*)",line)
            if match:
                i=int(match[1])
                rows.append([float(x) for x in re.findall(NUM,match[2])][-i:])
        assert len(rows)==4
        return matrix(rows)
    return data,stat,syst,lower(t10),lower(t11)

def coordinate_read(pdf):
    doc=fitz.open(pdf)
    def words(page,y,lower_x):
        toks = sorted((w for w in doc[page-1].get_text("words")
                       if abs(w[1]-y)<2 and w[0]>lower_x),key=lambda w:w[0])
        return [float(w[4].replace("−","-")) for w in toks
                if re.fullmatch(NUM,w[4].replace("−","-"))]
    data=[words(13,y,400) for y in [520,538,555,572]]
    widths=[[x/100 for x in words(18,y,390)] for y in [291,277]]
    stat=matrix([words(27,y,354) for y in [334,351,368,386]])
    syst=matrix([words(27,y,354) for y in [679,696,713,731]])
    return data,*widths,stat,syst

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    assert hashlib.sha256(args.pdf.read_bytes()).hexdigest()==SOURCE
    original=poppler_read(args.pdf)
    independent=coordinate_read(args.pdf)
    assert original==independent, (original,independent)
    data,stat,syst,cs,cy=original
    c,e1,e2=np.asarray(data).T
    assert np.array_equal(e1,stat) and np.array_equal(e2,syst)
    v1=np.outer(e1,e1)*cs
    v2=np.outer(e2,e2)*cy
    assert np.all(np.linalg.eigvalsh(v1)>0) and np.all(np.linalg.eigvalsh(v2)>0)
    result=dict(central=c.tolist(),stat_cov=v1.tolist(),syst_cov=v2.tolist(),stat_per_mille=stat,
                syst_per_mille=syst,stat_corr=cs,syst_corr=cy,bin_order=[1,2,3,4],
                quantity="kappa*yprime, not the derivative -r*kappa*yprime",
                units="central and widths per mille; covariance per mille squared",
                arxiv="https://arxiv.org/pdf/2510.04963v1",source_sha256=SOURCE,
                doi="10.1007/JHEP12(2025)153",physical_pdf_pages=[13,18,27],
                source_tables=["3 binned normalized slopes","6 last four statistical and total systematic widths",
                               "10 binned last four normalized coordinates","11 binned last four normalized coordinates"],
                extraction="Poppler layout parser matched independent PyMuPDF geometric parser cell by cell; Table 3 widths matched Table 6 after multiplying Table 6 values by 0.01",
                rounding="Use displayed precisions. Covariances formed from published correlation matrices and separate component widths, without re-rounding or refitting.")
    args.output.write_text(json.dumps(result,indent=2)+"\n")

if __name__=="__main__":
    main()
