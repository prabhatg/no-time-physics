"""Independent evaluator enumerating address wheel and orientation alternatives."""
from functools import lru_cache
from collections import Counter,defaultdict
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from tables import load
@lru_cache(None)
def dev():return load('device.json')
def contacts(v):return sum(v[i]==v[i+1]==1 for i in range(len(v)-1))
@lru_cache(None)
def transitions(s,b,edges,pump,mode,fire):
    store=[b%2,b//2]
    W=0
    if pump>=0:W=pump-store[0];store[0]=pump
    events=Counter()
    for j in edges:
        for addresses in range(5):
            slot=(j if addresses<4 else j+1)%2
            for orient in range(5):
                new=list(s);cells=store[:];new[j],new[j+1]=new[j+1],new[j]
                d=contacts(new)-contacts(s);blocked_hi=blocked_lo=wrong=heat=0
                fails=d!=0 and ((d==1 and cells[slot]) or (d==-1 and not cells[slot]))
                if fails:
                    if d==1 and all(cells):blocked_hi=1
                    elif d==-1 and not any(cells):blocked_lo=1
                    else:wrong=1
                if fails or (d==-1 and orient>=3):new=list(s)
                elif d:cells[slot]+=d;heat=d
                arrival=int(fire and j==len(s)-2 and s[-1]==0 and new[-1]==1)
                hit=int(arrival and cells[0]);cells[0]-=hit
                bp=cells[0]+2*cells[1]
                assert sum(cells)-contacts(new)==b.bit_count()-contacts(s)+W-hit
                events[tuple(new),bp,W,heat,blocked_hi,blocked_lo,wrong,arrival,hit,hit,0]+=1
    return [(m/(25*len(edges)),*key) for key,m in events.items()]

def clock_specs(s,b):
    h=dev();m=len(s)//2-1;tr=s[m-1]*s[m]*s[m+1];c=b%2
    return h['osc']@np.array([1,c,s[m],tr]),h['spin_x']@np.array([1,s[m]]),h['spin_z']@np.array([1,c,tr])
@lru_cache(None)
def _integrated(w,x,z,dt):
    H=np.array([[z,x],[x,-z]])/2
    D=np.array([[0,1],[-w*w,0]])
    def flow(t,v):
        return np.r_[(D@v[:4].reshape(2,2)).ravel(),(-1j*H@v[4:].reshape(2,2)).ravel()]
    v=solve_ivp(flow,(0,dt),np.tile(np.eye(2,dtype=complex).ravel(),2),method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1]
    M=v[:4].real.reshape(2,2);U=v[4:].reshape(2,2)
    S=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    R=np.array([[.5*np.trace(a@U@b@U.conj().T).real for b in S] for a in S])
    assert np.max(abs(R.T@R-np.eye(3)))<1e-10 and abs(np.linalg.det(M)-1)<1e-10
    return M,R
@lru_cache(None)
def clock(s,b):return _integrated(*clock_specs(s,b),load('design.json')['dt'])
@lru_cache(None)
def length_data(s,world,mode,F):
    h=dev();n=len(s);D=np.eye(n)-np.eye(n,k=-1);u=np.array(s)
    rest=[];k=[];l=[]
    for i,e in enumerate(s):
        pair=int(i>=1 and e*s[i-1]);tri=int(i>=2 and pair*s[i-2]);quart=int(i>=3 and tri*s[i-3])
        mid=int(0<i<n-1 and s[i-1]*e*s[i+1]);rest.append(1+h['alpha']*e+h['beta']*pair+h['gamma']*tri+h['delta'][world]*quart)
        k.append(h['spring'][e]);l.append(h['hard'][e]+h['trimer_hard']*mid)
    k=np.array(k);l=np.array(l);rest=np.array(rest);external=np.eye(n)[-1]*F
    def grad(x):
        z=D@x-rest;return D.T@(k*z+l*z**3)-external
    def hessian(x):
        z=D@x-rest;return D.T@np.diag(k+3*l*z*z)@D
    x=root(grad,np.cumsum(rest+F/k),jac=hessian,tol=1e-11).x;z=D@x-rest
    assert max(abs(grad(x)))<2e-9
    return x[-1],sum(k*z*z/2+l*z**4/4),np.linalg.solve(hessian(x),np.eye(n)[-1])[-1]
@lru_cache(None)
def echo(s):
    # Opposite terminal signs isolate the first wall-dependent home wave.
    def send(sign):
        queue=defaultdict(lambda:defaultdict(float));queue[1+s[0]][0,1]=1.;out=np.zeros(4*len(s)+3)
        for tick in range(1,len(out)):
            for (j,d),a in queue[tick].items():
                l=j+d
                if l<0:out[tick]+=a;continue
                if l==len(s):queue[tick+1+s[j]][j,-d]+=a*sign;continue
                za,zb=1/(1+s[j]),1/(1+s[l]);r=(zb-za)/(zb+za);t=2*np.sqrt(za*zb)/(za+zb)
                queue[tick+1+s[j]][j,-d]+=r*a;queue[tick+1+s[l]][l,d]+=t*a
        return out
    return float(np.flatnonzero(abs(send(1)-send(-1))>1e-10)[0])
