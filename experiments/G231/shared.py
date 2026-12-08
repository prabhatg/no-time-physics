"""Public builds, units and benchmark schemas. Each archive runs independently."""
from pathlib import Path
import csv,json,math
ID=Path("id.txt").read_text().strip()
WORLDS={"T167":("live","jammed"),"T168":("live","fifo"),"T169":("live","silent","crowded"),
        "G231":("live","coarse","jammed"),"G232":("live","fifo")}[ID]
# n, target, outward/inward lengths per route choice, stored momenta of three terminals in each lane.
ROUTES={"flint":(6,3,(((4,6),(8,2),(2,2)),((6,4),(2,6),(2,4))),((-2,1,2),(1,-2,-1))),
        "slate":(8,4,(((8,6),(4,4),(2,2)),((2,6),(8,4),(2,4))),((1,-2,-1),(-2,1,2)))}
NGRANT=8;BATH=6;EXC=2
FIELDS="home bypass blank timeout ax ay bx by bz ex ey hx hy entries missed missed_launches armed read one waitP crowdedP spinsource rain teeth spring retained spill contention rod compliance".split()
def table(p,rows):
    with Path(p).open("w",newline="") as f:
        w=csv.DictWriter(f,rows[0],lineterminator="\n");w.writeheader()
        for row in rows:w.writerow({k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()})
def readcsv(p):
    with Path(p).open() as f:return list(csv.DictReader(f))
def writejson(p,v):Path(p).write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
def readjson(p):return json.loads(Path(p).read_text())
def seed_bits(i):return [(i>>j)&1 for j in range(5)]
def pose(i):
    b=seed_bits(i)
    return [1+b[0],-(1+b[1])],[b[2],b[3]],(1 if b[4] else -1)
