"""Post-exposure inference. The projected input contains only opaque IDs and local pickup channels."""
from model import *
from itertools import groupby
def angle(a,f,dense):
    n=f["bins"];base=(int(a["end"])-int(a["begin"]))%n
    if not dense:return base*TAU/n
    # The exact phase lies within one quadrant of (number_of_crossings)*pi/2.
    # Distinct candidate positive turns are separated by an entire revolution.
    options=[base*TAU/n+TAU*j for j in range(3)]
    return min(options,key=lambda v:abs(v-len(a["edges"])*TAU/4))
def main():
    f=fits();rows=[]
    for sid,items in groupby(read("blind-pickup.csv.gz"),key=lambda q:q["sid"]):
        rec=list(items)
        for aperture in ("dense","endpoint"):
            for material_law in ("live","reversed","alloy"):
                s=(0.,1.,0.,0.);g=0;travel=0.;theta=0.
                for a in rec:
                    d=angle(a,f,aperture=="dense");kind=a["kind"]
                    distance=(int(a["d1"])-int(a["d0"]))/f["encoder"]
                    if kind=="slider":kind="out" if distance>0 else "back"
                    travel+=abs(distance);theta+=d
                    s=evolve(s,kind,d,int(a["impulse"]),f,material_law,a["material"])
                    if kind=="grant":
                        g+=1;ph,b,sz,e,h=channels(s)
                        rows.append(dict(sid=sid,aperture=aperture,law=material_law,grant=g,ax=ph.real,ay=ph.imag,
                            bx=b.real,by=b.imag,bz=sz.real,ex=e.real,ey=e.imag,hx=h.real,hy=h.imag,travel=travel,turns=theta/TAU))
    table("conditional.csv.gz",rows)
if __name__=="__main__":main()
