import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from itertools import combinations
from hot import *
# Unit-area compact polynomial and primitive
def bump(x,w):
    t=np.clip(x/w,-1.,1.)
    z=(1-t*t)
    return np.array([.5+(35/32)*t*(1-t*t+t**4*.6-t**6/7),
                     (35/32)*z**3/w,-(105/16)*t*z*z/w**2])
def bath(x,arr,peaks):
    e,f,d=fluid(x,1.)
    D=bump(x-.29,.26)
    P,B,C=sum(ai*(bump(x-p,.145)-D) for ai,p in zip(arr,peaks))
    g=(d-1)*(4*e-f)
    E=e+3*P+B
    F=f+B
    return E,F,1+(g+4*B+C)/(4*E-F)
def calc(m):
    R=Response(model,m)
    goal=initial(R)[:,0]
    top=np.log(10000/T0)
    def evolve(z,arr,peaks,forward=False):
        def fun(x,y):
            Y,V=y
            e,f,d=bath(x,arr,peaks)
            c=R.unit*(T0*np.exp(x))**4
            h=hub(c*e,Y,V)
            return [-d*V/h,d*((Y-c*f)/h+3*V)]
        sol=solve_ivp(fun,(top,0) if forward else (0,top),z,rtol=2e-11,atol=1e-17,method='DOP853',max_step=.025)
        assert sol.success
        return sol.y[:,-1]
    e,f,d=fluid(top,1.)
    scale=np.array([1,np.sqrt(R.unit*1.e16*e)])
    def obj(area,peaks):return evolve(goal,area,peaks)/scale
    base=obj([0],[1.])
    grid=np.arange(.65,3.91,.1)
    slope=[(obj([.0005],[p])-base)/.0005 for p in grid]
    candidates=[]
    for i,j in combinations(range(len(grid)),2):
        a,b=np.linalg.solve(np.array([slope[i],slope[j]]).T,-base)
        if a>0 and b>0:candidates.append((a+b,i,j,a,b))
    cost,i,j,a,b=min(candidates)
    peaks=grid[[i,j]]
    res=root(obj,[a,b],args=(peaks,),tol=1.e-9)
    out('m centers area linear fitted mismatch',m,*peaks,a,b,*res.x,*res.fun)
    assert max(abs(res.fun))<1.e-10
    x=np.linspace(0,top,10001)
    e,f,d=bath(x,res.x,peaks)
    ef,ff,_=fluid(x,1.)
    out('minTraceRatio minCs2 maxCs2 maxDeltaRhoFraction maxDeltaEntropyFraction',min(f/e),min(1/(3*d)),max(1/(3*d)),max(abs(e/ef-1)),max(abs((4*e-f)/(4*ef-ff)-1)))
    z=evolve([0,0],res.x,peaks,True)
    z[0]-=R.i[1]
    def score(z):return R.energy(R.evolve(z.reshape(2,1),False,.04),R.f)[0]
    val=score(z)
    out('cold from rest',val)
    for ratio in [.999,1.001]:
        z=evolve([0,0],ratio*res.x,peaks,True)
        z[0]-=R.i[1]
        out('scale cold',ratio,score(z))
    return val,min(f/e),min(d)
if __name__=='__main__':
    rows=[calc(m) for m in (mfit,20.)]
    for v,f,d in rows:assert abs(v-1)<.001 and f>0 and d>1/3
