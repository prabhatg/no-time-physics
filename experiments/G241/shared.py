import csv,gzip,io,json,math,hashlib
from pathlib import Path
ID=Path("id.txt").read_text().strip()
WORLDS={"T177":("live","clear"),"T178":("live","clear"),"T179":("live","reversed","alloy"),
        "G241":("live","isolated"),"G242":("live","clear")}[ID]
# Rod lengths of outbound/return legs for two valves on two independent guides
ROUTES={"cedar":(5,2,(((2,3),(3,2)),((2,2),(4,2))),((-2,1),(1,-2))),
        "shale":(7,3,(((3,4),(2,3)),((4,2),(2,4))),((1,-2),(-1,2)))}
MASS={"A":1.,"B":1.44,"C":.81}
LABELS="home bypass blank timeout ax ay bx by bz ex ey hx hy missed missed_launches hold turns travel stroke_work retained heat rod extension samples".split()
H=8;TAU=2*math.pi
def readj(p):return json.loads(Path(p).read_text())
def writej(p,obj):Path(p).write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
def link():
    p=Path("piston-short.json")
    assert hashlib.sha256(p.read_bytes()).hexdigest()=="a59695196d2aaf2537f862dac3b5232f3f1e8e8a0bd703997a0b6cac8fe95a57"
    return readj(p)
def table(path,rows):
    output=io.StringIO(newline="");w=csv.DictWriter(output,rows[0],lineterminator="\n");w.writeheader()
    for row in rows:w.writerow({k:(format(v,".12g") if isinstance(v,float) else v) for k,v in row.items()})
    b=output.getvalue().encode()
    Path(path).write_bytes(gzip.compress(b,mtime=0) if path.endswith(".gz") else b)
def read(path):
    b=Path(path).read_bytes()
    return list(csv.DictReader(io.StringIO((gzip.decompress(b) if path.endswith(".gz") else b).decode())))
def bits(seed):return [(seed>>i)&1 for i in range(4)]
def init(seed):
    a,b,c,d=bits(seed)
    return [1+a,-1-b],(1 if c else -1),bool(d)
def seed_weight(seed,f):
    return math.prod(p if b else 1-p for b,p in zip(bits(seed),f))
