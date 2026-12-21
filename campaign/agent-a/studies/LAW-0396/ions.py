"""Conditional diagonal Gaussian fit to published coefficients, not a shot likelihood."""
from scipy.io import loadmat
from scipy.stats import norm, chi2
from flint import arb as A,ctx
import numpy as np
ctx.prec=192
pi=A.pi()
def exact(v): return A(float(v))
def dec(x):
    assert x.rad()<A('1e-28'), x
    return '%.8f'%float(x)
def fit(y,s,x,width):
    w=sum((u/r)**2 for u,r in zip(x,s))
    t=sum(v*u/r**2 for v,u,r in zip(y,x,s))/w
    e=1/w.sqrt()
    c=sum(a*a for a in ((v-u*t)/r for v,u,r in zip(y,x,s)))
    # integral over [0,width] with normalized prior
    F=((t/e/A(2).sqrt()).erf()+((width-t)/e/A(2).sqrt()).erf())/2
    return t,e,c,-c/2+(F*e*(2*pi).sqrt()/width).log()
def score(state,L,frac=0,wide=1):
    blocks=loadmat(state+'StateBetas.mat',simplify_cells=True)['databulk']
    d,=[b for b in blocks if b.shape==(L+1,4)]
    assert np.array_equal(d[:,0],np.arange(L+1)+17) and not d[[0,-1],1:].any()
    g=d[1:-1]
    if state=='Excited':
        assert np.allclose(g[:,1:],g[::-1,1:])
        g=g[:L//2]
    assert np.allclose(g[:,2],g[:,3]) and min(g[:,2])>0
    j=g[:,0]-17
    y=list(map(exact,g[:,1]))
    x=[2*int(i)*(L-int(i))/pi/L for i in j]
    s=[(exact(v)**2+(A(str(frac))*b)**2).sqrt() for v,b in zip(g[:,2],y)]
    W=A(4*L)*wide
    t,e,c,l=fit(y,s,x,4*pi*wide)
    f=fit(y,s,[A(1)]*len(x),W)
    z=sum(fit([b],[r],[A(1)],W)[3] for b,r in zip(y,s))
    r=[(b-2*pi*a)/h for a,b,h in zip(x,y,s)]
    fixed=sum(v*v for v in r)
    common=-sum((h*(2*pi).sqrt()).log() for h in s)
    print(state,L,frac,wide,*(dec(a) for a in (t,e,fixed,c,max(map(abs,r)),common-fixed/2,common+l,common+f[3],common+z)))
    if L!=12 or state!='Ground' or frac or wide!=1:return
    print('free shape p %.8g'%chi2.sf(float(c),len(x)-1))
    h=np.array(list(map(float,x)))
    y=g[:,1]; s=g[:,2]
    print('center y,se %.8f %.8f'%(y[5],s[5]))
    b=norm.isf(.025/len(h))
    print('simultaneous multiplier, max lower, min upper, worst slope SE',
          '%.7f %.7f %.7f %.7f'%(b,max((y-b*s)/h),min((y+b*s)/h),sum(h/s)/sum((h/s)**2)))
    for rho in [-.08,.2,.5,.9]:
        P=np.linalg.inv(rho*np.outer(s,s)+(1-rho)*np.diag(s*s))
        t=h@P@y/(h@P@h)
        u=y-t*h
        print('rho slope se free_chi2 %.2f %.6f %.6f %.6f'%(rho,t,(h@P@h)**(-.5),u@P@u))
print('state L fractional_floor prior_factor slope se chi2_fixed chi2_free max_abs_z logZ_fixed logZ_free logZ_constant logZ_independent')
for L in (6,8,10,12):score('Ground',L)
score('Excited',12)
for r in (.1,.2):score('Ground',12,r)
score('Ground',12,wide=2)
# Kokail et al. 2009.09000 Fig 5b at 4 ms, y pixels. Use deliberately wide radii.
print('quench 4ms base +2 +4 (central, conservative error)')
for yc,rad in [(339,14),(303,18),(265,20)]:
    print(dec(1-(A(yc)-222.5)/214),dec(A(rad)/214))
