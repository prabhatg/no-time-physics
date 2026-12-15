import numpy as np
from moments import a as stencil
def run():
    rng=np.random.default_rng(185609)
    N=32768
    def point():
        v=rng.normal(size=(3,N))
        s=(rng.random(N)**.25)/2
        v*=s*rng.random(N)**(1/3)/np.linalg.norm(v,axis=0)
        return np.where(rng.random(N)<.5,s,1-s)-.5,v
    def apart(u,v):
        return (u[0]-v[0])**2<np.sum((u[1]-v[1])**2,axis=0)
    rows=[]
    for i in range(128):
        A=point();B=point()
        x,a=A;y,b=B
        aa=(a*a).sum(0);bb=(b*b).sum(0);ab=(a*b).sum(0)
        C=(aa+bb-2*ab)/4
        D=((x*x*aa+y*y*bb-2*x*y*ab)+(3*(aa*aa+bb*bb-2*ab*ab)-(aa-bb)**2)/10)/4
        ok=apart(A,B)
        out=[]
        for n in range(2,6):
            if n>2:
                P=point()
                ok&=apart(A,P)&apart(B,P)
            out.append([n*(n-1)/2*(ok*g).mean() for g in [C,D]])
        rows.append(out)
    r=np.array(rows)
    assert abs(np.loadtxt('calibration.dat')-r[:64,:,0]).max()<1e-10
    def f(v):
        coeff=v[:,1]/v[:,0]
        return np.r_[coeff,stencil@coeff]
    est=f(r.mean(0))
    err=np.std([f(q) for q in (r.sum(0)-r)/(len(r)-1)],axis=0)*np.sqrt(len(r)-1)
    for tag,data in [('ratio and stencil',est),('error',err)]:print(tag,*('%.9g'%x for x in data))
run()
