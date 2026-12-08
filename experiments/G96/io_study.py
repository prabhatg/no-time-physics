from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parent
def write(out,name,rows):
    out.mkdir(parents=True,exist_ok=True)
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:format(v,'.17g') if isinstance(v,float) else v for k,v in row.items()})
def read(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))
def checking(rows,name,value,limit,relation='<='):
    ok=value<=limit if relation=='<=' else value>limit
    rows.append({'test':name,'value':value,'relation':relation,'limit':limit,'pass':int(ok)})
