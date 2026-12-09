"""Extract numerical data from pdftotext -layout output of arXiv:2505.06763."""
import csv
from pathlib import Path
import re
import sys
import unicodedata

text=unicodedata.normalize("NFKC",Path(sys.argv[1]).read_text()).replace("−","-")
def save(name, header, rows):
    with Path(name).open("w") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
table=text.split("No.   Frequency ratio with total",1)[1].split("receiver.",1)[0]
rows=[]
for line in table.splitlines():
    m=re.match(r'^\s*(\d+)\s+([\d\. ]+?)\((\d+)\)\s+([0-9.]+)\s*×\s*10\s*(-\d+)\s+(Local|Fiber|GNSS)\s+(.+?)\s{2,}(.+?)\s*$',line)
    if m:
        n,ratio,lsd,u,exponent,method,top,bottom=m.groups()
        rows.append((int(n),top,bottom,method,ratio.replace(" ",""),lsd,f"{u}e{exponent}"))
assert [r[0] for r in rows]==list(range(1,39))
s=text.split("Table S3. Correlation coefficients for the measurements",1)[1].split('References',1)[0]
corr=[(int(a),int(b),v) for a,b,v in re.findall(r'r\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*=\s*(-?\d\.\d{3})',s)]
assert len(set((a,b) for a,b,_ in corr))==len(corr) and len(corr)>190
save("ratios.csv",["id","numerator","denominator","method","ratio","uncertainty_last_digits","fractional_u"],rows)
save("correlation.csv",["left","right","rho"],corr)
