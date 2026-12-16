from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from fit import A,a,b,s,t,p,fmt,g
from math import pi
import numpy as np
from scipy.linalg import eigh
def profile(z,d,r):
    x=z.sqrt()*d
    y=z.sqrt()*r
    return x*x.bessel_k(1)*(2*y.bessel_i(1)/y if r>0 else 1)
def nr(z,d):
    x=z.sqrt()*d
    return (1+x)*(-x).exp()
def force(d,sign=-1):return 1+A(4)/3*(sign*a*nr(s,d)+b*nr(t,d))
print('impact, null direct cross, uniform disk direct cross (R=b/4), massive direct cross')
for y in ['.01','.1','.25','.5','1','2','4','8','20']:
    d=A(y)
    vals=[]
    for R in [A(0),d/4]:
        o=a*profile(s,d,R)
        e=b*profile(t,d,R)
        assert 0<1-o+e<1
        vals.extend([1+o+e,1-o+e])
    print(y,fmt(*vals,force(d,1),force(d)))
l,h=A(0),A(2)
for i in range(85):
    m=(l+h)/2
    if force(m)<0:l=m
    else:h=m
assert force(l)<0<force(h)
print('static zero in linear approximation',fmt(l,h))
GN=2*A.pi()/(8*A(2).log()/3)
for G in [GN,A('1e-12')]:
    M=1/(8*A.pi()*G).sqrt()
    print('G, Mbar, leaf scale, m_odd/leaf scale, nominal Λ3',(fmt(G,M,M*p.sqrt(),s.sqrt()/(M*p.sqrt()),(s*M*p.sqrt())**(A(1)/3))))
# Direct solution of the symmetric positive generalized mass matrix.
P=float(p);S=float(s)
D=np.diag([P,1-2*P,P])
L=S*P*np.array([[1,-1,0],[-1,2,-1],[0,-1,1]])
u,V=eigh(L,D)
assert np.max(np.abs(V.T@D@V-np.eye(3)))<1e-12
print('masses and left times right overlaps',fmt(*u,*(V[0]*V[2])))
for q in [.01,.1,1,10,100]:
    Z=np.linalg.inv(q*D+L)
    assert abs(q*Z[0,2]-float(s*t/((q+s)*(q+t))))<1e-11
    assert np.max(abs(q*D.diagonal()@Z-1))<1e-10
# Twin split of first site, incident link retained on site 0. One heavy mode.
for k in [1,100,1e4,1e6]:
    d=np.diag([P/2,1-2*P,P,P/2])
    l4=np.zeros((4,4));l4[:3,:3]=L
    e=np.array([1,0,0,-1])
    l4+=k*np.outer(e,e)
    # stable Schur comparison with original port
    error=[]
    for q in np.geomspace(1e-4,100,181):
        B=np.linalg.inv(q*D+L)[0,0]
        z=q*P/2
        B1=B/(1-B*z*z/(k+z))
        B2=B1*k/(k+z)
        B3=1/(k+z)+B2*k/(k+z)
        error.extend(abs(i/B-1) for i in [B1,B2,B3])
        if k<=100 and q>=.1:
            X=np.linalg.inv(q*d+l4)
            assert abs(X[0,3]/B2-1)<1e-10
    print('split spring, grid max error, full-band bound',fmt(k,max(error),5*100*P/(2*k)) if k>=100 else fmt(k,max(error)))
# Massless pole broadening and contact errors in the four-reading strategy
for e in ['.001','.0001']:
    for z in [A(1),A('.00189014247736816'),A('.648398428411')/4096]:
        print('fraction, signal, sufficient n',e,fmt(z),int(float(2*A(160).log()/(A(e)*z)**2))+1)
