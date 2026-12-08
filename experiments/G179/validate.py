import numpy as np
import csv
from core import write_table
with open("observations.csv") as f:
    rows={(int(r["contacts"]),r["setting"],r["reading"]):float(r["actual_re"]) for r in csv.DictReader(f)}
out=[]
for n in (3,6,10):
    a,b=np.exp(n*(.26j-.17)),np.exp(n*(-.26j-.02))
    for k,exact in (("initial_flavour",abs((a+b)/2)**2),("converted",abs((a-b)/2)**2)):
        d=abs(rows[n,"vacuum",k]-exact)
        assert d<1e-9
        out.append((n,k,d,rows[n,"medium",k]-exact))
write_table("controls.csv",["contacts","reading","vacuum_formula_error","signed_medium_response"],out)
