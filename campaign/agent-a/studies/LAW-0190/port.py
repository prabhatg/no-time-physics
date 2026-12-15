from pathlib import Path
import sys,csv
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'orders'))
from field import smeared, inverse
from shared import get,volume,phase
from common import intervals
from kernel import extend
from shape import split,distort,geometry
n=512
rho=n/volume(4)
eps=n**(-1/3)
a=4*np.sqrt(eps*rho/6)
scale=rho*a*eps/(a+1)**2
vlist=[0,-.18,.18]
def setup(r):
    P,R=get(4,n,r)
    inside=split(P)[0]<.7
    active=inside.copy()
    good=np.outer(inside,inside)
    related=np.eye(n,dtype=bool)
    data=[]
    for v in vlist:
        Q,T=distort(P,0,v) if v else (P,R)
        assert np.array_equal(split(Q)[0]<.7,inside)
        h=intervals(T)
        L=(h==0)&T
        good&=L
        related|=T|T.T
        G=inverse(T*smeared(4,eps,n)[h]*extend(L,np.exp(1j*phase(Q))),a,rho)
        C=1j*(G-G.conj().T)/scale
        assert np.max(abs(abs(C[L])-1))<1e-10
        data.append((C,T,L))
    ports=[]
    for i,j in zip(*np.where(good)):
        if active[i] and active[j]:
            ports.extend([i,j])
            active&=~(related[i]|related[j])
            if len(ports)==8:break
    return ports,data
def S(C,W):
    assert abs(C@C-np.eye(len(C))).max()<1e-8
    # C^{-1} = C on the uncut restricted detector, W and W-C positive
    x=np.linalg.eigvals(C@W)
    assert max(abs(x.imag))<1e-8
    x=x.real
    assert np.all((x<=1e-7)|(x>=1-1e-7))
    return (x*np.log(np.maximum(abs(x),1e-20))).sum()
table=[]
for r in range(12):
    p,hist=setup(r)
    print('history',r,'ports',*p)
    if len(p)!=8:continue
    sl=np.ix_(p,p)
    for v,(C,T,L) in zip(vlist,hist):
        h,V=np.linalg.eigh(C)
        ids=np.argsort(-abs(h))
        good=~(T|T.T|np.eye(n,dtype=bool))
        for cap in [106,318,n]:
            j=ids[:cap]
            U=V[:,j]
            D=(U*h[j])@U.conj().T
            W=(U[ p ]*np.maximum(h[j],0))@U[p].conj().T
            diff=np.max(abs(D[sl]-C[sl]))
            leak=np.sqrt(np.mean(abs(D[good])**2))
            rel=np.sqrt(np.mean(abs(D[L]-C[L])**2))
            assert cap<n or max(diff,rel,leak)<1e-8
            s,b=[S(C[sl],W+q*np.eye(8)) for q in (0,1)] if cap==n else (np.nan,np.nan)
            table.append([r,v,cap,leak,rel,diff,s,b])
np.savetxt('port.csv',table,delimiter=',',header='history,v,cap,leak,link_error,port_error,S,S_plus_noise',comments='',fmt='%.9g')
x=np.array(table)
for cap in [106,318,n]:
    rows=x[x[:,2]==cap]
    print('budget',cap,'rows',len(rows),'pass leakage',sum(rows[:,3]<.01),'max leakage,edge error,port defect',*('%.6g'%t for t in np.max(rows[:,3:6],axis=0)))
tar=(geometry(0,.18)[0]-geometry(0,-.18)[0])/.36
print('area slope %.8f'%tar)
for u in (6,7):
    v=rows[:,u].reshape(-1,3)
    t=(v[:,2]-v[:,1])/(.36*v[:,0])
    avg=t.mean();se=t.std(ddof=1)/np.sqrt(len(t))
    print('state',u,'S0 %.7f mean %.7f se %.7f'%(v[:,0].mean(),avg,se),'pass',abs(avg-tar)+2*se<.1*abs(tar))
