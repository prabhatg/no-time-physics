"""Finite-volume contact target for rail energies. Floating proposal only, Arb acceptance."""
from functools import lru_cache
import csv,sys
import numpy as np
from scipy.optimize import brentq
from flint import arb,ctx
ctx.prec=124
T=arb(8).sqrt()
S=10**10
U=10**11
K=4096

def proposal(d,m):
    q=np.arange(K+1)*d
    def f(p):
        a=np.sqrt(1+(q+p)**2)
        b=np.sqrt(1+(q-p)**2)
        u=a+b
        v=u/(a*b)
        v[0]/=2
        return lambda E: np.sum(v/(u*u-E*E))
    y=f(0)(m)
    g=f(1)
    return round(brentq(lambda e:g(e)-y,0,8**.5-1e-10)*U)

@lru_cache(maxsize=24)
def table(W,L,p):
    d=arb(W)/L
    assert K*d>=2
    rows=[]
    for j in range(K+1):
        q=j*d
        a=(1+(q+p)**2).sqrt()
        b=(1+(q-p)**2).sqrt()
        u=a+b
        rows.append((u/(a*b*(1 if j else 2)),u**2))
    tail=2/(3*d**3*K**2)
    return rows,arb(tail/2,tail/2)

def bubble(W,L,p,E):
    assert E>0 and E*E<4*(1+p*p)
    rows,err=table(W,L,p)
    z=E**2
    return sum(x/(y-z) for x,y in rows)+err

def endpoint(W,L,m):
    assert 0<m<2*S
    center=proposal(W/L,m/S)
    goal=bubble(W,L,0,arb(m)/S)
    for n in range(32):
        lo,hi=center-2**n,center+2**n
        if bubble(W,L,1,arb(lo)/U)<goal<bubble(W,L,1,arb(hi)/U):
            return lo,hi
    raise ValueError('no bracket')

def decimal(x,hi=False):
    v=x*10**8
    y=int((v.upper().ceil() if hi else v.lower().floor()).unique_fmpz())
    a,b=divmod(y,10**8)
    return f'{a}.{b:08}'

def cert(row):
    W,L,j,x,b,c=(int(row[k]) for k in ('W','L','invH','X','weight','cap'))
    assert L%W==0 and W in (8,16)
    def get(k,l):
        return arb(int(row[k+l]))/S
    r0,r1=(int(row['E0'+l]) for l in ('Lo','Hi'))
    m,n=arb(r0)/S,arb(r1)/S
    z0,z1=endpoint(W,L,r0)[0],endpoint(W,L,r1)[1]
    a,beta=T-arb(z1)/U,T-arb(z0)/U
    l=2*arb.pi()*L/W
    kl,kh=(1-n*n/4).sqrt()*l,(1-m*m/4).sqrt()*l
    dl,dh=T-(4+n*n).sqrt(),T-(4+m*m).sqrt()
    localized=kl>=10
    assert localized or kh<10
    turn='localized' if localized else 'finite'
    A=get('T2','Lo')-get('E2','Hi')
    B=get('T2','Hi')-get('E2','Lo')
    g0,g1=get('T0','Lo')-n,get('T0','Hi')-m
    assert 0<A and 0<a and 0<g0
    tl,th=(arb(1),arb(1)) if localized else (a/dh,beta/dl)
    rl,rh=(A/dh,B/dl) if localized else (A/beta,B/a)
    gl,gh=(g0/(2*B)).sqrt(),(g1/(2*A)).sqrt()
    def gate(lo,hi):
        if lo*100>=99 and hi*100<=101:return '1'
        if lo*100>101 or hi*100<99:return '0'
        return '?'
    def pair(u,v):
        assert not v<u
        return decimal(u),decimal(v,True)
    return [W,L,j,x,b,c,turn,*pair(kl,kh),*pair(tl,th),*pair(rl,rh),*pair(gl,gh),row['speedPass'],gate(rl,rh),gate(gl,gh),*pair(A/beta,B/a),gate(A/beta,B/a),z0,z1]

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('W L invH X weight cap regime kappaLlo kappaLhi targetLo targetHi ratioLo ratioHi clockRatioLo clockRatioHi speedPass gapPass clockPass periodicRatioLo periodicRatioHi periodicPass lower1e11 upper1e11'.split())
    for row in csv.DictReader(open(sys.argv[1])):
        out.writerow(cert(row))
