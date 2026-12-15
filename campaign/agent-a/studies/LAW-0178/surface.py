import numpy as np
from scipy.special import exp1
from scipy.optimize import brentq
from math import pi
def grid(L):
    k=np.arange(L)*2*pi/L
    d=4*np.sin(k/2)**2
    planar=d[:,None]+d[None,:]
    normal=np.zeros_like(planar)
    var=np.zeros_like(planar)
    thermal=np.zeros_like(planar)
    holds=np.array([0,1,2,4,8,16])
    raw=np.zeros((3,len(holds)))
    for i in range(L):
        t=(planar+d[i])/16
        if i==0:t[0,0]=.25
        h=np.sqrt(t*(1-t))
        w=2*np.arcsin(np.sqrt(t))
        v=planar/(2*h)
        normal+=v/(16*L)
        var+=v/L**3
        thermal+=v/(L**3*np.tanh(w/.4))
        if L==128:
            for j,n in enumerate(holds):
                raw[:,j]+=[np.sum(v*(1-np.cos(n*w)))/L**3,
                           np.sum(2*v*h*(1-np.cos(n*w)))/L**3,
                           np.sum(v*np.sin(n*w))/L**3]
    assert abs(normal.mean()-var.sum()/16)<1e-12
    x=normal[normal>0]
    assert len(x)==L**2-1
    def ledger(scale):
        a=x*scale/(4*pi)
        return np.exp(-a).sum()/L**2,-.5*exp1(a).sum()/L**2
    fit=brentq(lambda c:ledger(c)[1]+.5,.01,100)
    print('L',L,'rank',len(x),'mean %.9f differential entropy density %.9f'%(normal.mean(),.5*np.log(2*pi*np.e*x).sum()/L**2))
    for c in [1.,8.,fit]:
        D,C=ledger(c)
        print('scale %.8f D %.8f C %.8f W %.8f'%(c,D,C,2+12*C))
        assert abs(C+.5)>.005 or abs(D-1)>.01
    if L==128:
        for n,(V,E,S) in zip(holds,raw.T):
            print('delay',n,'visibility %.10g excess H %.10g sine %.10g'%(np.exp(-V),E,S))
        assert raw[:,0].max()==0 and raw[0,1]>0 and raw[1,1]>0
        for n in [1,2,4,8,16]:
            filt=abs(np.exp(1j*k[:,None]*np.arange(n)).sum(axis=1))**2
            F=filt[:,None]*filt[None,:]
            g=(var*F).sum()/2
            gt=(thermal*F).sum()/2
            print('side',n,'-logV %.10f per perimeter %.8f per area %.8f thermal %.9f'%(g,g/(4*n),g/n**2,gt))
            assert abs(np.exp(-4*g)-np.exp(-g)**4)<1e-12 and gt>g
for L in (32,64,128):grid(L)
