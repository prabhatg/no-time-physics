"""Independent periodic bracket verification. No proposal imports."""
import csv,sys
from functools import lru_cache
from flint import arb as R,ctx
ctx.prec=157
Y=10**10
N=8192
T=R(8).sqrt()
@lru_cache(None)
def modes(D,r):
    d=1/R(D)
    assert d*N>3
    a=[]
    for j in range(0,N+1):
        q=d*j
        c=1+r+q*q
        ab=(c*c-4*r*q*q).sqrt()
        s2=2*(c+ab)
        a.append((s2,s2.sqrt()/(ab*(2 if j==0 else 1))))
    # q>3 gives term per site <= 1/(2 q³); pair the two tails.
    return a,1/(2*d**3*N**2)
def bubble(d,r,e):
    assert 0<e and e*e<4+4*r
    a,err=modes(d,r)
    u=e*e
    v=sum(c/(s-u) for s,c in a)
    return v,v+err

def check(raw,y):
    W,L=map(int,[raw['W'],raw['L']])
    d=L//W
    assert L==W*d
    assert all(raw[k]==y[k] for k in 'W L invH X weight cap speedPass'.split())
    def get(k,t):return R(int(raw[k+t]))/Y
    def pair(k):return [get(k,t) for t in ('Lo','Hi')]
    m,n=pair('E0')
    a,b=pair('T2')
    e,f=pair('E2')
    l,h=pair('T0')
    assert 0<m<=n<2
    r=R(y['lower1e11'])/10**11
    s=R(y['upper1e11'])/10**11
    assert r<s and bubble(d,1,r)[1]<bubble(d,0,m)[0] and bubble(d,0,n)[1]<bubble(d,1,s)[0]
    def claim(k,x0,x1,gate=None):
        lo,hi=('lo','hi') if k=='kappaL' else ('Lo','Hi')
        a=R(y[k+lo]); b=R(y[k+hi])
        assert a<x0 and x1<b
        assert x0-a<2e-8 and b-x1<2e-8
        if gate:
            ans='1' if a*100>99 and b*100<101 else ('0' if b*100<99 or a*100>101 else '?')
            assert y[gate]==ans, (y,gate,ans)
    kl=(4-n*n).sqrt()*R.pi()*d
    kh=(4-m*m).sqrt()*R.pi()*d
    claim('kappaL',kl,kh)
    reg=y['regime']
    assert (reg=='finite' and kh<10) or (reg=='localized' and kl>=10)
    B0,B1=a-f,b-e
    D=(4-n*n)/(T+(4+n*n).sqrt())
    U=(4-m*m)/(T+(4+m*m).sqrt())
    p,q=(8-s*s)/(T+s),(8-r*r)/(T+r)
    assert D>0 and p>0 and B0>0
    claim('clockRatio',((l-n)/B1/2).sqrt(),((h-m)/B0/2).sqrt(),'clockPass')
    claim('periodicRatio',B0/q,B1/p,'periodicPass')
    if reg=='finite':
        claim('target',p/U,q/D)
        claim('ratio',B0/q,B1/p,'gapPass')
    else:
        assert y['targetLo']==y['targetHi']=='1.00000000'
        claim('ratio',B0/U,B1/D,'gapPass')

if __name__=='__main__':
    count=0
    for raw,res in zip(csv.DictReader(open(sys.argv[1])),csv.DictReader(open(sys.argv[2])),strict=True):
        check(raw,res)
        count+=1
    assert count>0
    print('periodic comparisons certified',count)
