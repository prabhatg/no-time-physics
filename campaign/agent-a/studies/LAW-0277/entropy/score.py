import likelihood as lk
from predict import *
from scipy.special import logsumexp
def run(a,b,lo,hi,strict):
    x,v=roots_legendre(360 if strict else 220)
    o=a+(x+1)*(b-a)/2
    E,D,*_=lk.solve(o,0*o,strict)
    logs=np.array([lk.loss(E,D,k,i,lo,hi) for k,i in [(5,0),(6,0),(6,1),(6,2)]])
    def nums(p):
        w=v*p/2
        return logsumexp(logs,b=w/w.sum(),axis=1)
    ref=nums(1)
    out={}
    for name,tau in cases.items():
        p=(1+R)*density(1-(1+R)*o,tau,*basis(320 if strict else 160))
        mass=v@p*(b-a)/2
        assert abs(mass-(cdf(1-(1+R)*a,tau)-cdf(1-(1+R)*b,tau)))<.0001
        r=nums(p)-ref
        out[name]=[mass,*r,r[1]-r[0],r[-1]+np.log(mass)]
        if name=='central':
            out['logL in box']=nums(p/Lof(1-(1+R)*o))-ref
            out['flat L alone']=nums(o**(-2))-ref
    return {'U':ref,**out}
for p in [(.15,.50,20,40),(.1,.6,15,45)]:
    print('box',p,'mass train all SN joint reserve joint_censored / U and alternate bases train all SN joint only')
    co=run(*p,False);fi=run(*p,True)
    for name,vals in fi.items():print(name,*['%.6f'%x for x in vals])
    err=max(np.max(abs(np.array(fi[k])-co[k])) for k in fi)
    assert err<.002
    print('refinement %.2g'%err)
