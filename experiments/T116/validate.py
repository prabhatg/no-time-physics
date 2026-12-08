import csv
from core import write_table
with open("observations.csv") as f:
    rows={(int(r["contacts"]),r["setting"],r["reading"]):complex(float(r["actual_re"]),float(r["actual_im"])) for r in csv.DictReader(f)}
out=[]
for n in (3,6,10):
    for k in ("mark_mass","marked_fringe","unconditional_fringe"):
        d=abs(rows[n,"zero-phase",k]-rows[n,"pi-phase",k])
        if k=="mark_mass": assert d<1e-9
        out.append((n,k,d))
write_table("controls.csv",["contacts","reading","difference_between_pointer_phases"],out)
