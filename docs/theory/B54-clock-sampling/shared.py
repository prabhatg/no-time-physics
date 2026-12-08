import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def save(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader()
        for row in rows:w.writerow({k:format(v,'.13g') if isinstance(v,float) else v for k,v in row.items()})
def read(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))
