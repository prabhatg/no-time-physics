"""Profile fits and rigorous form of the independent-data penalty. Diagnostic, no neutrino data."""
from data import interp
import numpy as np
from scipy.optimize import differential_evolution
from math import sqrt,atan2,pi,log,exp,expm1,acos,sin,cos
m,s=interp(513974356.2636227)
ids=[[0,3,5],[1,2,4],[10,11,12]]
ck=m[6:10]
print('MI inputs u d s c b t theta12 theta23 theta13 delta e mu tau')
for x in (m,s): print(*('%.8g'%p for p in x))
def J(v):
    a,b,c,d=v
    return sin(a)*cos(a)*sin(b)*cos(b)*sin(c)*cos(c)**2*sin(d)
print('J centre, lower over five-error box (monotone factors) %.9g %.9g'%(J(ck),J(ck-5*s[6:10])))
def eigen(x):
    a,b=exp(-4*x),exp(-9*x)
    r=sqrt(a*a+8*b*b)
    # cancellation-free smaller even eigenvalue via determinant / larger
    high=1+(a+r)/2
    return np.array([-expm1(-4*x),(expm1(-4*x)-2*expm1(-18*x))/high,high]),atan2(sqrt(8)*b,a)/2
def fit(xs,printout=False):
    est=np.zeros(13)
    ang=[]
    for x,I in zip(xs,ids):
        q,beta=eigen(x)
        ang.append(beta)
        v=q/s[I]
        g=np.clip((m[I]/s[I])@v/(v@v),1e-8,1)
        est[I]=g*q
        if printout: print('lambda %.7g g %.7g beta %.7g'%(x,g,beta))
    # extreme theta23 at opposite phases, <= pi/2
    a,b=ang[:2]
    est[7]=np.clip(ck[1],abs(a-b),min(a+b,pi-a-b))
    est[9]=ck[3] # representative at singular stratum
    res=(m-est)/s
    if printout:
        if abs(est[7]-abs(a-b))<1e-12:phi=0.
        elif abs(est[7]-min(a+b,pi-a-b))<1e-12:phi=pi
        else: phi=acos(np.clip((cos(2*est[7])-cos(2*a)*cos(2*b))/(sin(2*a)*sin(2*b)),-1,1))
        print('phase witness %.6f'%phi)
        print('model',*('%.6g'%x for x in est))
        print('residuals',*('%.3f'%x for x in res))
        print('chi2 %.5f'%(res@res))
        for x in xs:
            q,beta=eigen(x)
            A,B=exp(-4*x),exp(-9*x)
            assert max(abs(np.linalg.eigvalsh([[1,A,B],[A,1,B],[B,B,1]])-q))<1e-12
    return res@res
print('primary')
primary=fit([log(3)/4]*3,True)
print('three-width stress (representative numerical minimum)')
opt=differential_evolution(lambda x:fit(np.exp(x)),[(log(1e-7),log(10))]*3,seed=413,popsize=22,tol=1e-11,maxiter=600)
stress=fit(np.exp(opt.x),True)
# Universal chi-square bound, independent of optimizer. Profile out unobservable delta.
bound=sum((m[k]/s[k])**2 for k in [6,8])
for i,j,_ in ids:
    bound+=max(0,m[j]-8*m[i]/3)**2/(s[j]**2+(8*s[i]/3)**2)
assert primary>=stress>=bound
# Independent saturated prior mass inside +-one sigma, likelihood >= exp(-13/2) there.
lp=0
for k in range(13):
    assert m[k]>s[k]
    if 6<=k<=9:
        width=2*pi if k==9 else pi/2
        assert m[k]+s[k]<width
        lp+=log(2*s[k]/width)
    else:
        assert m[k]-s[k]>1e-8 and m[k]+s[k]<1
        lp+=log(log((m[k]+s[k])/(m[k]-s[k]))/log(1e8))
print('chi2 floor %.6f, log prior one-error box %.5f, log10 BF vs free upper %.2f'%(bound,lp,(-bound/2-lp+6.5)/log(10)))
