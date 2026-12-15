from analysis import *
from scipy.special import beta
from scipy.integrate import solve_ivp

def exact_volume():
    # Matter normalization Hstar=1. s=sqrt(a), dη=2 ds/sqrt(1+L s^6).
    L=(1-om)/om
    def rhs(s,y):
        return 2/np.sqrt(1+L*s**6)*np.array([s**8,y[0],2*y[1],3*y[2]])
    sol=solve_ivp(rhs,[0,1],[0]*4,rtol=1e-12,atol=1e-14,method='DOP853')
    assert sol.success
    return 4*np.pi/3*sol.y[3,-1]
Vref=exact_volume()
B=3*(1-om)/om*np.sqrt(Vref)
a0=.25
def init(a):return np.array([a**4*(2*np.sqrt(a))**(j+1)*beta(9,j+1) for j in range(4)])
def run(width,n=32,N=32768,initial=False,constant=None,seed=185001):
    rng=np.random.default_rng(seed)
    i0,i1,i2,i3=[np.full(N,u) for u in init(a0)]
    V=4*np.pi/3*i3
    S=width*np.sqrt(V)*rng.standard_normal(N)*int(initial)
    a=a0
    coord=np.zeros(N)
    x=np.zeros((N,7));h=x.copy()
    valid=np.ones(N,bool)
    at=[a0,*1/(1+Z[::-1]),1.]
    for j in range(8):
        step=np.log(at[j+1]/at[j])/n
        for k in range(n):
            H2=a**-3+(S/V/3 if constant is None else constant)
            valid&=(H2>0)
            # Continue discarded paths on dust solely to keep array shape.
            e=np.sqrt(np.where(valid,H2,a**-3))
            if j and not k:
                h[:,7-j]=1/e
                x[:,7-j]=coord
            u=step/(a*e)
            b=a*np.exp(step/2)
            r=b**4*u
            # Translate old cone moments and add a midpoint-rule shell.
            i3+=u*(3*i2+u*(3*i1+u*(i0+r/4)))
            i2+=u*(2*i1+u*(i0+r/3))
            i1+=u*(i0+r/2)
            i0+=r
            coord+=u
            a*=np.exp(step)
            new=4*np.pi/3*i3
            assert min(new-V)>=0
            S+=width*np.sqrt(new-V)*rng.standard_normal(N)
            V=new
    assert abs(a-1)<1e-10
    H2=1+(S/V/3 if constant is None else constant)
    valid&=(H2>0)
    d=coord[:,None]-x
    if constant is not None:
        targetD,targetH=vac(om if constant else 1)
        rf=np.sqrt(1+constant)
        err=max(abs(rf*d[0]/targetD-1).max(),abs(rf*h[0]/targetH-1).max())
        print(fmt('check',constant,n,'maxRel',err,'V',V[0]))
        return err,V[0]
    d,h=d[valid],h[valid]
    print(fmt('B steps runs randomInit survive',width,n,N,int(initial),len(d)))
    if not len(d):return
    score=(pull(d[:,1:]/h[:,1:])**2).sum(1)
    p=scale(d,h)[1]
    omega=1-1/H2[valid]
    print(fmt('pass6 pass13 both',np.sum(score<gate),np.sum(p<chi2.ppf(.99,12)),np.sum((p<chi2.ppf(.99,12))&(score<gate)),
        'score6_min_median',min(score),np.median(score),'medianOmega',np.median(omega),'positive',np.sum(omega>0)))
if __name__=='__main__':
    print(fmt('Vref H0^4Vref B alpha',Vref,om**-2*Vref,B,B/(8*np.pi)))
    for n in [8,32,128,512]:
        for c in [0,(1-om)/om]:
            err,v0=run(0,n,1,constant=c)
            if n==512:
                assert err<.0005 and abs(v0/(Vref if c else 4*np.pi/3*init(1)[3])-1)<.002
    for n in [8,32,128]:run(B,n)
    run(B,32,initial=True)
    run(A,32)
    run(B/2,32)
