"""All spectral weights are projected on the L,Lc,N block. f times each derivative."""
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import quad
ctx.prec=180
m=A(1100);n=A('9059.320649');y=A('.02549897756')
f=(A('2.435e18')*A('.938272')).sqrt()
U=y*y*246**2/2
D=((n-m)**2+4*U).sqrt()
d=(D-(n-m))/2
l=m-d;h=n+d
t=d/D
def row(tag,*args): print(tag,*[x.str(11) for x in args])
def beta(s,x):return (1-4*x*x/s).sqrt()
s=n*n
R=3*m*m*beta(s,m)+(m*(1-t)+n*t)**2*beta(s,l)
P=3*m*m*beta(s,m)+(m*(1-t)-n*t)**2*beta(s,l)
control=4*m*m*beta(s,m)
diff=4*m*n*U/D**2*beta(s,l)
assert (R-P).overlaps(diff) and diff>0 and n<h+l
row('U gapMeV mixing',U,1000*d,t)
row('radial angular control diff absolute relative_ppm',R,P,control,diff,10**6*diff/R)
row('GeV widths R P control',*[x*n/(16*A.pi()*f*f) for x in (R,P,control)])
row('fermion scalar split H0',control*n/(16*A.pi()*f*f)*(1-4*m*m/s),control*n/(16*A.pi()*f*f)*4*m*m/s)
row('moment_H0_5_components',5/(96*A.pi()**2*f*f))
B=2*y*y*(m*m+m*n+n*n)/(16*A.pi()**2)
C=B*A(2).log()/2
row('B C fractions_vs7844 C/portal',B,C,B/7844,C/7844,C/A('.0989117643118'))
vac=n**4/(32*A.pi()**2)
row('Majorana scale fraction fraction_double',vac,vac/A('3.85e19'),2*vac/A('3.85e19'))
row('gap_y_0.9_1.1',*[500*(((n-m)**2+4*U*a*a).sqrt()-n+m) for a in (A('.9'),A('1.1'))])
# Dim-5 decay connector chi psi psi H with massless daughters, c=1.
# UV scale illustrative, no claim of EFT control at the unification scale.
for mass in [A(30000),A(100000)]:
    width=mass**3/(1536*A.pi()**3*A('1e10')**2)
    row('single_component_M_width_lifetime_s',mass,width,A('6.582119569e-25')/width)
m,n,y,f=map(float,(m,n,y,f))
r=np.random.default_rng(272)
def matrix(phi,H):
    a,b=H
    F=np.zeros((5,5),complex)
    F[0,3]=m*phi;F[1,2]=-m*phi
    F[:4,4]=y/np.sqrt(2)*np.array([b,-a,a.conjugate(),b.conjugate()])
    F=F+F.T
    F[4,4]=n*phi.conjugate()
    return F
def gram(F):return F.conj().T@F
err=[]
for j in range(200):
    phi=r.normal()+1j*r.normal()
    H=300*(r.normal(size=2)+1j*r.normal(size=2))
    F=matrix(phi,H)
    R0=abs(phi);t0=y*np.linalg.norm(H)
    a0,b0=np.linalg.eigvalsh([[m*R0,t0],[t0,n*R0]])
    ref=np.sort([a0*a0,b0*b0]+[(m*R0)**2]*3)
    w=r.normal()
    V=np.diag(np.exp(1j*w*np.array([0]*4+[2])))
    err.extend([max(abs(np.linalg.eigvalsh(gram(F))-ref))/max(ref),
        np.linalg.norm(gram(matrix(phi*np.exp(2j*w),H))-V@gram(F)@V.conj().T)/max(ref)])
assert max(err)<1e-12
print('backgrounds 200 eigenvalue and PQ covariance error below 1e-12')
H=(0,246/np.sqrt(2));F=matrix(1.,H)
q,V=np.linalg.eigh(F.real)
V=V*np.where(q<0,1j,1)
q=abs(q)
assert np.allclose(V.T@F@V,np.diag(q),atol=1e-9)
G=[matrix(z,(0,0)) for z in (1.,1j)]
g=np.array([V.T@a@V for a in G])
K=gram(F)
k=np.array([V.conj().T@(F.conj().T@a+a.conj().T@F)@V for a in G])
Q=np.diag([1,1,-1,-1,1])
tw=k.copy()
tw[0]+=V.conj().T@(2j*(Q@K-K@Q))@V
assert np.max(abs(k-(q[:,None]*g+q*g.conj())))<1.e-7
plus=(q[:,None]+q)**2
minus=(q[:,None]-q)**2
def weight(s):
    return np.sqrt(np.maximum(0,1-plus/s)*np.maximum(0,1-minus/s))
def cut(s,k):
    w=weight(s)
    def prod(x,v):return np.einsum('aij,bij,ij->ab',x,x.conj(),v).real
    return prod(g.real,w*(1-plus/s))+prod(g.imag,w*(1-minus/s))+prod(k,w/s)
def target(s):return np.einsum('aij,bij,ij->ab',g,g.conj(),weight(s)).real
for s in np.geomspace(4*1099**2,1.e25,129):
    assert np.max(abs(cut(s,k)-target(s)))<1e-9*(4*m*m+n*n)
assert np.allclose(cut(1.e25,k),np.eye(2)*(4*m*m+n*n),rtol=1e-12)
assert np.allclose(cut(n*n,k),np.diag([float(R),float(P)]),rtol=1e-12)
for s in (n*n,9*n*n,1.e25):
    delta=cut(s,tw)-cut(s,k)
    print('sqrt_s baseline_rr baseline_aa twist_rr twist_ra',*[f'{x:.9g}' for x in [np.sqrt(s),*cut(s,k).diagonal(),delta[0,0],delta[0,1]]])
    if s==9*n*n: assert delta[0,0]>1 and abs(delta[0,1])>1
# moment in units of 1/(16 pi^2 f^2), integrate ds/s^2 times the displayed cut
# change variables x=(mi+mj)^2/s. Integrate twist difference directly.
mom=np.zeros((2,2));extra=mom.copy()
for i,j in np.ndindex(5,5):
    a=plus[i,j];b=minus[i,j]
    def integ(p):
        return quad(lambda x:x**p*np.sqrt((1-x)*(1-x*b/a)),0,1,epsabs=1.e-13,epsrel=1.e-13)[0]/a**(p+1)
    def pair(u):
        v=u[:,i,j]
        return np.outer(v,v.conj()).real
    mom+=pair(g)*integ(0)
    extra+=(pair(tw)-pair(k))*integ(1)
assert abs(mom[0,0]-5/6)<.001 and extra[0,0]>0
print('moment rr aa added_rr added_ra',*[f'{v:.10g}' for v in [*mom.diagonal(),extra[0,0],extra[0,1]]])
