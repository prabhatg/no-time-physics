"""Launch budget for simultaneous binwise tomography under an ideal counting model."""
from pathlib import Path
import csv
import gzip
import math
import sys

def report(paths):
    exposures = []
    for path in paths:
        reader = gzip.open if path.suffix == ".gz" else open
        with reader(path,"rt") as handle:
            for row in csv.DictReader(handle):
                mass = float(row["home"])
                key = row["route"], row["detector"]
                if mass >= 1e-6:
                    exposures.append((key,float(row["end"]),mass))
    assert len(exposures) == len({(key,end) for key,end,_ in exposures})
    nscalar = 6*len(exposures)
    precision = 0.01
    scalar_precision = precision/math.sqrt(2)
    captures = math.ceil(2*math.log(2*nscalar/.025)/scalar_precision**2)
    a = math.log(nscalar/.025)
    minimum_mean = captures+a+math.sqrt(a*a+2*captures*a)
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(["route","detector","eligible_bins","rarest_end","rarest_home_mass","required_captures_per_bin_axis","sufficient_launches_all_six_settings"])
    for key in sorted({item[0] for item in exposures}):
        group = [(p,end) for k,end,p in exposures if k==key]
        mass,end=min(group)
        writer.writerow([*key,len(group),end,format(mass,".13g"),captures,6*math.ceil(minimum_mean/mass)])
if __name__ == "__main__":
    report([Path(x) for x in sys.argv[1:]])
