"""Exploratory, for the two charged interpolation witnesses only.
In a left-row convention for Dirac Y, L^dagger Y R is positive diagonal.
The left-handed conjugate rotation in the gauge vertex is R*.
"""
import numpy as np
from portal import point
from repair import newfields,resid
from data import interp,ckm
from scipy.special import ndtr,ndtri
from scipy.stats import binom
import fit
def rot(Y):
    L,m,W=np.linalg.svd(Y)
    return L[:,::-1],W.T[:,::-1]
def widths(u,uc,d,dc,e,ec):
    a,b,c,g,V=uc.conj().T@u,ec.conj().T@d,dc.conj().T@e,dc.conj().T@d,u.conj().T@d
    row=(a@V@g.conj().T@c)[0]
    cr=a[0,0]*b[:,0]+(a@V)[0,0]*(b@V.conj().T)[:,0]
    cl=a[0,0]*c[0]+(g@V.conj().T)[0,0]*row
    # Sum over an orthonormal light neutrino basis. PMNS drops out.
    nu=(a@V)[0,0]*c[0]+g[0,0]*row
    w=(abs(cr)**2+abs(cl)**2)/2
    v=np.linalg.norm(nu)**2*((1-(.13957/.938272)**2)/(1-(.134977/.938272)**2))**2
    return np.array([w[0],v,w[1]])
def events(p0,p1):
    if p1<p0:p0,p1=1-p0,1-p1
    # Exact binomial test at a stated successful budget, not a claim of optimality.
    n=10
    while True:
        k=int(binom.isf(.05,n,p0))+1
        p=binom.sf(k-1,n,p1)
        if p>=.9:
            assert binom.sf(k-1,n,p0)<=.05+1e-12
            return n,k,p
        n=int(1.05*n+1)
fit.fields=newfields
mi,mu,w,_=point()
x=mu/2.435e18
v,sd=interp(mi)
I=np.eye(3)
u=.974
s=np.sqrt(1-u*u)
V=np.array([[u,s,0],[-s,u,0],[0,0,1.]])
a=widths(I,I,V,V,V,V)
assert np.allclose(a/a[0],[1,1.0098615,.0128221],atol=1e-7)
print('aligned',*(round(float(t),7) for t in a/a[0]))
fractions=[]
for row in (4,8):
    z=np.loadtxt('repair.txt')[row-1]
    assert np.linalg.norm(resid(z,v,sd,x))<1e-6
    U,D,E=newfields(z,x)
    L,C,R,K,F,G=(*rot(U),*rot(D),*rot(E))
    rates=widths(L,C,R,K,F,G)
    # Rephase mass eigenfields and compare independently simplified contractions
    B=np.diag(np.exp(1j*np.array([.37,.2,.1])))
    assert np.allclose(rates,widths(L@B,C@B.conj(),R,K,F@B,G@B.conj()))
    a1=C[:,0].conj()@L[:,0]; a2=C[:,0].conj()@R[:,0]
    b1=K[:,0].conj()@L[:,0]; b2=K[:,0].conj()@R[:,0]
    p1=G.conj().T@(a1*R[:,0]+a2*L[:,0])
    p2=(a1*K[:,0].conj()+b1*C[:,0].conj())@F
    p3=a2*K[:,0].conj()+b2*C[:,0].conj()
    assert np.allclose((abs(p1[:2])**2+abs(p2[:2])**2)/2,rates[[0,2]])
    assert np.isclose(np.linalg.norm(p3)**2*((1-(.13957/.938272)**2)/(1-(.134977/.938272)**2))**2,rates[1])
    years=3.8859554e-33*w*w*mu**4/(.159*2.726)**2*(1+.974**2)**2/rates[0]
    print('row',row,'relative',*(round(float(t),7) for t in rates/rates[0]),'fractions',*(round(float(t),7) for t in rates/rates.sum()))
    print('central e lifetime %.6g HK e signal %.6g'%(years,1.87*3.345e35*.381/years))
    # parity-invariant phase with theta_QCD explicitly set to zero for illustration
    print('arg det UD %.6f'%np.angle(np.linalg.det(U@D)))
    fractions.append(rates/rates.sum())
for p0,p1 in [(fractions[0][2],fractions[1][2]),(fractions[1][2],fractions[0][2])]:
    n,k,p=events(p0,p1)
    print('mu fraction, n k power',n,k,round(float(p),6))
def proxy(obs,sds):
    print('signal',obs,'sigma90 %.7g'%(obs/(ndtri(.95)+ndtri(.9))),'proxy SD,power',
          [(s,round(float(ndtr(obs/s-ndtri(.95))),5)) for s in sds])
proxy(30,[25,15,10])
proxy(.04,[.02,.015,.01])
proxy(.02,[.02,.01,.005])
proxy(.01**2,[.01**2,.005**2])
print('x and x^2 %.8g %.8g'%(x,x*x))
for s in [10,100]:
    print('energy/M',s,'exchange/contact magnitude %.9g'%(1/(s*s-1)))
