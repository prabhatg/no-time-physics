"""Exact prediction by bright/dark chain reduction."""
import csv
from pathlib import Path
import sys
import math
HERE=Path(__file__).resolve().parent
def bench():
    with (HERE.parent/'calibration.csv').open() as f:
        rows=list(csv.DictReader(f))
    return tuple((float(r['upper'])-float(r['lower']))/2 for r in rows)
def run(folder):
    g,h=bench()
    with (Path(folder)/'forecast.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['model','i','cut','receiver','mediator','mean_mediator'])
        for tag,left,right in [('original',g,h),('swapped',h,g),('equal',g,g)]:
            omega=math.hypot(left,right);weight=(left/omega)**2
            for i in range(65):
                u=math.pi*i/64
                r=(left*right/omega**2*(math.cos(u)-1))**2
                m=weight*math.sin(u)**2
                dwell=weight*(.5-math.sin(2*u)/(4*u)) if u else 0
                w.writerow([tag,i,*[format(v,'.15g') for v in (u/omega,r,m,dwell)]])
if __name__=='__main__':run(sys.argv[1])
