"""Independent local flights of base, photon and massive shuttle in physical channels."""
from fractions import Fraction as F
from math import isqrt

CLOCKS={'light':(F(3),0,1),'matter':(F(2),3,4)}
ROUTES={'A':[(18,F(2)),(0,F(1,2))],'B':[(24,F(3)),(0,F(1,3))],
        'C':[(18,F(2)),(0,F(1,3))],'D':[(12,F(2)),(6,F(1,2)),(15,F(2)),(0,F(1,2))]}


def base_track(stops):
    U=V=F(0);out=[]
    for wall,lam in stops:
        old=(U,V); x=(V-U)/2
        dU=2*(F(wall)-x)/(lam**2-1)
        assert dU>0
        U+=dU;V+=lam**2*dU
        assert (V-U)/2==wall
        out.append((old,(U,V),lam))
    return out


def fly(legs,spec):
    height,mass,py=spec; E0=F(isqrt(mass**2+py**2));assert E0**2==mass**2+py**2
    y=F(0);sign=1;hits=[]
    for section,(start,end,lam) in enumerate(legs):
        U,V=start;minus,plus=E0/lam,E0*lam
        assert minus*plus==mass**2+py**2
        # Advance to the next surface along the ray's own affine displacement.
        # There is no leg-duration or proper-time clock tick supplied here.
        while (U,V)!=end:
            mirror_y=height if sign>0 else F(0)
            to_mirror=(mirror_y-y)/(sign*py)
            to_switch=(end[0]-U)/minus
            assert to_mirror>0 and to_switch>0 and to_switch==(end[1]-V)/plus
            ds=min(to_mirror,to_switch)
            U+=minus*ds;V+=plus*ds;y+=sign*py*ds
            if ds==to_mirror:
                hits.append((U,V,y,section));sign=-sign
    return hits


def source(budget=90):return [((F(0),F(0)),(F(budget),F(budget)),F(1))]


def impulses(route,spec):
    height,mass,py=spec;E0=F(isqrt(mass**2+py**2));lams=[F(1)]+[lam for _,lam in route]+[F(1)]
    def momentum(lam):return E0*(lam+1/lam)/2,E0*(lam-1/lam)/2
    result=[]
    for i,(left,right) in enumerate(zip(lams,lams[1:])):
        e,p=momentum(left);en,pn=momentum(right)
        result.append((i,left,right,en-e,pn-p))
    assert sum(r[-2] for r in result)==0 and sum(r[-1] for r in result)==0
    return result
