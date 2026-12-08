import csv,json
from pathlib import Path
def load(name):
    return json.loads(Path(name).read_text())
def save(name,obj):
    Path(name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def table(name,rows):
    if not rows: raise ValueError(name)
    with open(name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n'); w.writeheader()
        for row in rows:
            w.writerow({k:format(float(v),'.12g') if type(v).__module__.startswith('numpy') or isinstance(v,float) else v for k,v in row.items()})
def read(name):
    with open(name,newline='') as f:return list(csv.DictReader(f))
def decode(s):return tuple(map(int,s))
def word(s):return ''.join(map(str,s))
def make_row(case,world,model,observable,value):
    z=complex(value)
    return dict(case=case,world=world,model=model,observable=observable,real=z.real,imag=z.imag)
