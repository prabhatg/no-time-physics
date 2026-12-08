import csv
from pathlib import Path

TRIALS=131072
CASES=('short','amber_loop','amber_chord','violet_loop','violet_chord','biased_loop','soft_chord')
def write(name,rows):
    with Path(name).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader()
        for r in rows:writer.writerow({k:(f'{v:.12g}' if isinstance(v,float) else v) for k,v in r.items()})
def read(name):
    with open(name) as f:return list(csv.DictReader(f))
