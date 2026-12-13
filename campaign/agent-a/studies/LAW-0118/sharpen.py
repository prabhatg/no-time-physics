"""Retrospective interval tightening, retaining the original broad enclosures."""
from two import binof,a,e,k,delta
from observer import I
import json,gzip
from experiment import table
def refined(x,y,b):
    def ratios(p,q):
        r=e*(a+e)*p/(a*q*(p+q))
        return r,(1+k/e)*r-k/q
    r0,j0=ratios(x.l,y.h)
    r1,j1=ratios(x.h,y.l)
    assert r0>1 and j0>0
    D=I(r0,r1).sqrt()
    # g=(D+1/D)/2. Use monotonicity on D>1.
    g=I((D.l+1/D.l)/2,(D.h+1/D.h)/2)
    s=delta*(I(r0,r1)-e/y)/(2*e*D)
    assert s.l>0
    def beat(t,u):
        return (2+t)/(1+I(1+(2*t+t*t)/(u*u)).sqrt())
    z=D*I(beat(s.l,g.l).l,beat(s.h,g.h).h)
    def L(r,j,B):return 4*(B*j-k/(1+r))/(1+j)
    return dict(r=I(r0,r1),D=D,beat=z,F=b*I(j0,j1),mem=I(L(r0,j0,b.l),L(r1,j1,b.h)))
def run():
    data=json.load(gzip.open('two.json.gz'))
    for r in data:
        bounds=refined(*[binof(r[k]) for k in ['x','y','B']])
        for k,v in bounds.items():
            lo,hi=v.endpoints()
            assert lo>=r[k+'Lo']-1e-12 and hi<=r[k+'Hi']+1e-12
            if not r['loss']:assert lo<=r[k]<=hi
            r[k+'NewLo']=lo;r[k+'NewHi']=hi
    out=[]
    for loss in [0,.003]:
        for k in ['r','D','beat','F','mem']:
            rs=[r for r in data if r['loss']==loss]
            out.append(dict(loss=loss,field=k,tests=len(rs),
                broad=sum(not r[k+'Lo']<=r[k]<=r[k+'Hi'] for r in rs),
                narrow=sum(not r[k+'NewLo']<=r[k]<=r[k+'NewHi'] for r in rs),
                maxOld=max(r[k+'Hi']-r[k+'Lo'] for r in rs),maxNew=max(r[k+'NewHi']-r[k+'NewLo'] for r in rs)))
    table('sensitivity',out)
if __name__=='__main__':run()
