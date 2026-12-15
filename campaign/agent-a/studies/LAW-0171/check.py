"""Exploratory independent formula checks including the common ratio."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from tail import *
from scipy.optimize import root
import numpy as np
from model import y,As
def equations(z):
    phi,mu=z
    e=np.exp(-np.sqrt(2/3)*phi)
    U=.75*mu**2*(1-e)**2
    dU=np.sqrt(1.5)*mu**2*e*(1-e)
    epsilon=.5*(dU/U)**2
    y0=np.exp(np.sqrt(2/3)*phi)
    H=np.sqrt(U/3)
    I=quad(lambda x:(np.exp(np.sqrt(2/3)*x)-1)*np.sqrt(3/8),np.sqrt(1.5)*np.log(1+2/np.sqrt(3)),phi)[0]
    m0=2.435e18
    width=mu**3/(48*np.pi)
    endH=mu/(2+np.sqrt(3))
    temp=(90/(np.pi**2*106.75))**.25*width**.5
    redshift=(width/endH)**(2/3)*(3.91/106.75)**(1/3)*2.7255*8.617333262e-14/(temp*m0)
    pivot0=.05*299792458/3.085677581491367e22
    return [I-np.log(redshift*H*m0/(6.582119569e-25*pivot0)),np.log(U/(24*np.pi**2*epsilon)*1e10)-3.044]
r=root(equations,[5.3,1.3e-5])
assert r.success and abs(r.x[1]/float(mass/M)-1)<1e-9
print('independent potential quadrature and matching phi/M,m/M %.10g %.10g'%tuple(r.x))
assert (q*edge*P/(3*fr)).contains(1)
for p in [A('.003'),A(100)]:
    ne,tr,sh,_,_=spec(p)
    from model import ae
    H=2*P*hb*p*ne.exp()/ae
    for f in map(A,[1000000,17845000]):
        ratio=f*f*shd(f)/(p**3*sh)
        assert (ratio*edge*(2*H/mass)**2*tr/(3*(1-f/edge)**2)).contains(1)
        show('p,f,normalized power ratio s',p,f,ratio)
# Penning symmetric product norms and double commutator sum
v=np.array([1,1j,0])
def st(a,b):
    t=(np.outer(a,b)+np.outer(b,a))/2
    return t-np.trace(t)*np.eye(3)/3
assert np.allclose([np.linalg.norm(st(v,w))**2 for w in (v,v.conj(),[0,0,1])],[4,2/3,1])
E=np.eye(3)
assert np.allclose(sum(st(i,j)@st(i,j) for i in E for j in E),5*E/3)
print('VERIFIED STF norms and contraction')
# Aligned single-pass empty photon mode. SI B^2/mu0 = 2 rho_B
# Convert J per m^3 to GeV^4 and take physical length 1 m.
B2=(hb*C)**3/(A('1.25663706212e-6')*A('1.602176634e-10'))
conv=B2/(2*M*M*(hb*C)**2)
f=A(17845000)
ng=2*P**4*f**3*M**2*hb**2*shd(f)/(2*P*f*hb)**4
show('P and n_gamma per squared T m',conv,conv*ng)
