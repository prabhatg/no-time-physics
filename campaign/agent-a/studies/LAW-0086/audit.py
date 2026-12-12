from fractions import Fraction as R
from itertools import product
from math import cos,sin
import json
import numpy as np
from lab import prepare
from closure import contact,words

def load(p):
    return json.load(open(p+'.json'))

primary=load('results')
assert [v[:6] for v in primary['fail']]==[[23,3,'scalar','split',k,k] for k in range(2)]
assert not load('closure-score')['fail']
assert len(load('targets'))==192 and len(load('closure-targets'))==120
print('Original scalar split failures retained',primary['fail'])
def shell(n,p,m):
    assert 0<=n<=9
    x,y=R(p,2)+1,R(p,2)-1
    internal=8*n+10-R(p*p+4,4*m)
    assert internal>=0 and x+y==p
    return internal+(x*x+y*y)/(2*m)

shells=routes=local=0
for (start,m),o,g in product(((6,5),(3,7)),(-1,1),(1,2)):
    for n in range(g,10):
        p=o*(n-start)
        assert shell(n,p,m)==shell(n-g,p-o*g,m)+8*g
        shells+=1
for o,j,k,l,sent,click in product((-1,1),range(3),range(2),range(2),range(2),range(2)):
    if 3+j-k-l+2*sent<2 and click:continue
    a,b,h=6-j-2*sent,3+j-k-l+2*sent-2*click,k+l+2*click
    pa,pb=o*(a-6),o*(b-3)
    assert shell(a,pa,5)+shell(b,pb,7)+8*h+1==93
    assert pa+pb+o*h==0
    routes+=1
for o,Q,j in product((-1,1),(3,4,5),(0,1,2,2,2)):
    # Auxiliary materials carry a pair in place of the carrier.
    p=o*(Q-j-3)
    assert shell(Q-j,p,7)+8*j==8*Q+10 and p+o*j==o*(Q-3)
    local+=1
print('Oriented shells, free paths, local contact basis states',shells,routes,local)
for n,ledger in primary['trials'].items():
    runs=[x for x in load('locked') if x['power']==int(n)]
    heat=sum(sum(x['lost']) for x in runs)
    assert heat==ledger['failed'] and heat+ledger['success']==ledger['attempts']
    print('Main N exponent, pump input, latches, heat, failed reference settings',n,ledger['attempts'],ledger['success'],heat,ledger['failedReference'])
    print('Test return and unused port totals',np.sum([x['test'] for x in runs],axis=0).tolist())
    for name,indices in [('common',[0,1,2,10,11,12,13]),('occupied',[7]),('unit',[8])]:
        print(name,'attempts',sum(sum((1<<int(n))+x['lost'][j] for j in indices) for x in runs))
cl=load('closure-score')
assert sum(sum(x['lost']) for x in load('closure-lock'))==cl['lost']
print('Second pump input, latches, heat',cl['success']+cl['lost'],cl['success'],cl['lost'])
# Additional diagnostic. Apply independent basis changes to all path and material
# sectors. A complete state, channel and effect rephasing must preserve probabilities.
from lab import split,settings
err=0
for row in load('locked'):
    i,m=row['i'],row['mode']
    L=4*row['pilot']/2**row['power']-2
    w,r,s,d,J,pair,old=prepare(i,m)
    U=split(L)
    ctrl=np.eye(24,dtype=complex)
    ctrl[16:,16:]=J.T.conj()
    V=np.kron(U.T,np.eye(8))@ctrl
    T=np.concatenate([y*v for y,v in zip(U[:,0],(w,-r,s))])
    phase=np.exp(.17j*np.arange(24)*(1+i))
    M=phase[:,None]*V*phase.conj()[None,:]
    err=max(err,float(np.max(abs(abs(M@(phase*T))**2-abs(V@T)**2))))
assert err<1e-10
print('Retrospective path basis consistency',err)
# Read three pair cosines, operational unit rod, independently sum links.
for i in range(6):
    a=.49+.061*i
    b=(-1)**i*(.26+.093*i)
    dirs=(0,a,a+b)
    read=3+2*(cos(a)+cos(b)+cos(a+b))
    def endpoint(o):
        X=Y=area=0
        for t in dirs:
            dx,dy=cos(t),o*sin(t)
            area+=(X*dy-Y*dx)/2
            X+=dx
            Y+=dy
        assert abs(X**2+Y**2-read)<1e-10
        return area
    s=endpoint(1)
    assert abs(s)>1e-10 and abs(s+endpoint(-1))<1e-10
    print('Rod case, squared span, signed areas',i,read,s,-s)
