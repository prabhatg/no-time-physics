"""Public B53 preparations, measured channels and CSV interchange."""
import csv,json
from pathlib import Path
ID=Path("id.txt").read_text().strip()
WORLDS={"T157":("live","isolated"),"T158":("live","reversed"),"T159":("live","cold_only","third"),
        "G221":("live","isolated"),"G222":("live","reversed")}[ID]
# Each lane gives two port paths plus one short-circuit terminal (address 4).
ROUTES={"mica":(5,2,(((0,1),(2,)),((0,),(1,2))),
                  ((-1,1,-1,1,1),(1,-1,1,-1,-1))),
        "basalt":(7,3,(((1,2,3),(0,2)),((0,1),(2,3))),
                  ((1,-1,1,-1,-1),(-1,1,-1,1,1)))}
HORIZON=7
FIELDS="home bypass blank timeout ax ay bx by bz ex ey hx hy entries missed missed_launches armed read one spin_work switch_work retained switch_heat rod out_hits back_hits".split()
TOL=.01

def read_json(p):return json.loads(Path(p).read_text())
def write_json(p,v):Path(p).write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
def table(p,rows):
    with Path(p).open("w",newline="") as f:
        w=csv.DictWriter(f,rows[0],lineterminator="\n");w.writeheader()
        for row in rows:w.writerow({k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()})
def csvrows(p):
    with Path(p).open() as f:return list(csv.DictReader(f))
def digits(i,n):return tuple((i>>j)&1 for j in range(n))
