"""Numerical finite-momentum audit. Compute orbital and spin terms directly."""
import numpy as np

def values(W,n,r):
    a=2*np.pi/W
    # Integrate over a period of the squared derivative in each direction.
    t=np.pi*np.arange(n)/n
    p=(np.arange(n//2)+.5)*np.pi/n
    y=np.sin(p[:,None])**2
    z=np.sin(p)**2
    out=np.zeros(7)
    for h in t:
        b=np.sin(h)**2;c=np.cos(h)**2
        E=np.sqrt(1+(b+y+z)/a**2)
        F=np.sqrt(1+(np.sin(h+r*a)**2+y+z)/a**2)
        kb=b*c/(4*a**2*E**5)
        hb=kb*5*y*(1-y)/(a**2*E**2)
        K=c/(2*E**3)
        H=K*(1-y)
        # Full finite-frequency and finite-wavevector products.
        Ct=(b+y+z)/a**2/(E*(4*E**2+r*r))
        Cs=np.cos(h+r*a/2)**2*(y+z)/a**2/(2*E*F*(E+F))
        Cn=np.cos(h+r*a/2)**2/(2*(E+F))
        out+=[v.mean() for v in (kb,hb,K,H,Ct,Cs,Cn)]
    kb,hb,K,H,Ct,Cs,Cn=out/(a**3*n)
    return np.array([np.sqrt(hb/kb),np.sqrt((H-2*hb)/(K-2*kb)),np.sqrt(H/K),Cs,Ct,Cn])
records=open('data.log').read().splitlines()
for W,n in [(8,48),(16,96),(32,160),(64,256)]:
    def get(label):
        row=next(line for line in records if line.startswith(label+' '+str(W)+' '))
        return [np.mean([int(v) for v in pair.split(',')])/1e9 for pair in row.split()[2:]]
    expected=np.array(get('speed')+get("response")[1:3]+get("lapse")[:1])
    a=values(W,n,.02); b=values(W,n,.01)
    rel=lambda r:np.abs(r/expected-1).max()
    print(W,n,'raw',format(rel(a),'.3e'),format(rel(b),'.3e'),'extrapolated',format(rel((4*b-a)/3),'.3e'))
    assert rel((4*b-a)/3)<1e-7 and rel(b)<rel(a)
