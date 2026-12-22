"""Independent RC100 local design check. No galaxy outcomes."""
import numpy as np
from scipy.special import i0,k0,i1,k1,ndtr
from hashlib import sha256
a=np.genfromtxt('rc100.tsv', names=True,dtype=None,encoding='utf-8',delimiter='\t')
c=299792458*67400/3.085677581491367e22*.685**.5/(2*np.pi)
u=.84
Q=4*u**3*(i0(u)*k0(u)-i1(u)*k1(u))
n=len(a)
use=np.array(sorted(range(n),key=lambda i:sha256(b'LAW-0404/'+a['id'][i].encode('ascii')).digest()))
z=a['z']
k=(.315*(1+z)**3+.685)**.5
ratio=10**(.06-.41*(a['logstar']-10.7)-3.33*(np.log10(1+z)-.65)**2+.51*a['dlogsfr'])
f=1/(1+ratio)
w=1-f
y=1.3271244e20*10**a['logstar']*Q/(a['re_kpc']*3.085677581491367e19)**2/(f*c)
fv=np.log1p((a['e_vc']/a['vc_kms'])**2)
fr=np.log1p((a['e_re']/a['re_kpc'])**2)
p=3.36*(a['sigma_kms']/a['vc_kms'])**2
press=p*np.sqrt(np.log1p((a['e_sigma']/a['sigma_kms'])**2))
assert all(press[p<=1]<np.sqrt(fv[p<=1]))
def power(d):
    return ndtr(d-1.95996398454)+ndtr(-d-1.95996398454)
print('a* SI, coefficient and median y %.9g %.8f %.6f'%(c,Q,np.median(y)))
print('common dex, vc factor, median log gap, median sigma, D_inc, P_inc P_inc_diffvar P_test P_all')
for h,g in [(.10,1),(0,1),(.15,1),(.20,1),(.10,.5),(.10,0)]:
    # First derivative of log speed wrt log M is A, wrt log R is 1/2 - 2A.
    covM=np.log(10)**2*(np.outer(f,f)+np.outer(w,w))*((.20**2-h**2)*np.eye(n)+h**2)
    def forecast(x):
        A=.5-.25*x/(np.exp(x)-1)
        return np.diag(g*g*fv+(.5-2*A)**2*fr)+covM*np.outer(A,A)
    x=np.sqrt(y)
    xh=x/np.sqrt(k)
    b=.5*(np.log1p(-np.exp(-x))-np.log1p(-np.exp(-xh)))
    C=forecast(x)
    H=forecast(xh)
    S=(C+H)/2
    def solve(i):
        v=np.zeros(n)
        v[i]=np.linalg.solve(S[np.ix_(i,i)],b[i])
        return v
    va=solve(use)
    vc=solve(use[50:])
    vt=solve(use[:50])
    v=va-vc
    D=(b@v)**.5
    assert abs(b@v-v@S@v)<1.e-10
    threshold=1.95996398454*(v@C@v)**.5
    s1=(v@H@v)**.5
    print(' '.join('%.5f'%i for i in (h,g,np.median(b),np.median(np.diag(S)**.5),D,power(D),ndtr((D**2-threshold)/s1)+ndtr((-D**2-threshold)/s1),power((b@vt)**.5),power((b@va)**.5))))
