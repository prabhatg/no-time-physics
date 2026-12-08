import csv,gzip,io,json
from pathlib import Path
import numpy as np
LABELS=("A","B","exchange")
STATES=("home","null","bypass")

def write_csv(name,rows):
    if not rows: raise ValueError(name)
    buf=io.StringIO(newline="")
    writer=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator="\n")
    writer.writeheader()
    for record in rows:
        writer.writerow({k:format(v,'.13g') if isinstance(v,(float,np.floating)) else v for k,v in record.items()})
    raw=buf.getvalue().encode()
    if name.endswith(".gz"): raw=gzip.compress(raw,mtime=0)
    Path(name).write_bytes(raw)

def read_csv(name):
    raw=Path(name).read_bytes()
    if name.endswith(".gz"): raw=gzip.decompress(raw)
    return list(csv.DictReader(io.StringIO(raw.decode())))

def cases(exp):
    if exp=='T123':return ('first','second')
    if exp=='T124':return ('as_built','erased')
    return ('as_built',)

def models(exp):
    if exp=='T122':return ('markov','iid','lag2')
    if exp=='T124':return ('markov','triple')
    return ('markov','lag2')

def format_row(route,det,t,out,phase,missed,visits,ledger):
    row=dict(route=route,detector=det,end=t/2)
    row.update(zip(("home","bypass","blank","timeout"),out))
    for key,z in zip(LABELS,phase):
        row[key+"_x_mass"]=z.real;row[key+"_y_mass"]=z.imag
    row.update(missed_launch=missed,missed_entries=visits)
    row.update(zip(("arm","reads","up","down","reset_pointer","reset_latch","read_work","capture_work"),ledger))
    return row

def load(name):return json.loads(Path(name).read_text())
