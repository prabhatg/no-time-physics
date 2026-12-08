import csv,math
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ANGLES={"cos":0.,"sin":math.pi/2}


def read(path):
    with path.open() as f:return list(csv.DictReader(f))


def write(path,data):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n');w.writeheader();w.writerows(data)
