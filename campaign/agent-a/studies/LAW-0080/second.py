import cmath, math, json
from itertools import product
E=lambda t: cmath.rect(1,t)
def build():
    for k,r,offset in product([1,2],[1/4,2/3,7/8],[0,-.12,.12]):
        v=1/16+9*r*E(2*math.pi*k/3)/16
        t=cmath.phase(1j*(v-1).conjugate())+offset
        z=E(t)
        h=12/13
        yield dict(case=[-.43,t+.43,h,'bath',k,r,0,9],offset=offset,
          X=[(1-u.real)/2 for u in (z,z*v)],Y=[(1-u.imag)/2 for u in (z,z*v)],
          B=[h*h*z*z*w for w in (v,v.conjugate())])
if __name__=='__main__':
    print(json.dumps(list(build()),default=lambda x:[x.real,x.imag],indent=1))
