from pathlib import Path
import cmath,csv,math

ROOT=Path(__file__).resolve().parent
GAUGES=("base","changed")
ANGLES={"cos":0.,"sin":math.pi/2}


def read(p):
    with p.open() as f:return list(csv.DictReader(f))


def save(p,rows):
    with p.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(rows)


def splitter():
    h=next(r for r in read(ROOT/"T28_calibration.csv") if r['material']=='H')
    return float(h['cos']),float(h['sin'])


def chi(x,y,gauge):
    return .7*x+.6*y+.25*x*y if gauge=="changed" else 0.


def transport(cells,gauge,delta):
    """Lattice simulator. No plaquette, flux-sum, or closed-form fringe calculation."""
    w=len(cells); c,s=splitter()
    p=[[complex(c),(0,0)],[complex(0,-s),(0,0)]]
    destinations=[[(x,0) for x in range(1,w+1)]+[(w,1)],[(0,1)]+[(x,1) for x in range(1,w+1)]]
    for arm in (0,1):
        for end in destinations[arm]:
            x,y=p[arm][1];xx,yy=end
            a=cells[x] if y==0 and yy==0 else 0.
            a+=chi(xx,yy,gauge)-chi(x,y,gauge)
            p[arm][0]*=cmath.exp(1j*.8*a);p[arm][1]=end
    a,b=p[0][0],p[1][0]
    analyzed=b*cmath.exp(1j*delta)
    output=(c*a+1j*s*analyzed,1j*s*a+c*analyzed)
    return a,b,abs(output[0])**2,abs(output[1])**2
