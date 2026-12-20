"""Pair-cut normalization. Real shears and currents, explicit on-shell spinors."""
import numpy as np
from math import pi,sqrt
from numpy.polynomial.legendre import leggauss
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
g0=np.diag([1.,1,-1,-1])
gamma=np.array([g0]+[np.kron([[0,1],[-1,0]],t) for t in sig])
eta=np.diag([1.,-1,-1,-1])
i4=np.eye(4)
for i in range(4):
    for j in range(4):
        assert np.allclose(gamma[i]@gamma[j]+gamma[j]@gamma[i],2*eta[i,j]*i4)
def slash(p):return np.einsum('i,ijk->jk',eta@p,gamma)
def outer(a,b):return np.outer(a,b)
def elements(p,k,m,q,spin):
    P=p+k
    if not spin:
        J=q*(p-k)
        T=-outer(p,k)-outer(k,p)+eta*(p@eta@k+m*m)
        # conserved improvement drops from xy in rest frame
        imp=(outer(P,P)-eta*(P@eta@P))*.789
        assert np.max(abs(P@eta@imp))<1e-10 and imp[1,2]==0
        yield J,T+imp
        return
    # columns of U and V are the two free u(p) and v(k) solutions
    U=np.vstack([np.eye(2)*(p[0]+m),np.einsum('i,ijk->jk',p[1:],sig)])/sqrt(p[0]+m)
    V=np.vstack([np.einsum('i,ijk->jk',k[1:],sig),np.eye(2)*(k[0]+m)])/sqrt(k[0]+m)
    assert np.max(abs((slash(p)-m*i4)@U))<1e-10 and np.max(abs((slash(k)+m*i4)@V))<1e-10
    assert np.max(abs(U@U.conj().T@g0-slash(p)-m*i4))<1e-10
    assert np.max(abs(V@V.conj().T@g0-slash(k)+m*i4))<1e-10
    # derivative terms on each leg of symmetric stress separately
    for u in U.T:
        for v in V.T:
            bar=u.conj()@g0
            curr=bar@gamma@v
            raw=np.array([[bar@(gm*p[j]-gm*k[j])@v for j in range(4)] for gm in gamma])/4
            yield q*curr,raw+raw.T
def event(E,m,q,spin,n):
    p=np.r_[E/2,sqrt(E*E/4-m*m)*n]
    k=p.copy();k[1:]*=-1
    r=p-k;P=p+k
    out=np.zeros(6)
    for J,T in elements(p,k,m,q,spin):
        assert abs((eta@P)@J)<1e-10 and np.max(abs((eta@P)@T))<1e-10
        a,b=r[1]*J[2]/(4*q),r[2]*J[1]/(4*q)
        tt=abs(T[1,2])**2; jj=abs(J[1])**2
        assert abs(tt-abs(a+b)**2)<1e-10
        out+=np.array([jj,tt,abs(a+b)**2,abs(a)**2+abs(b)**2,
             (r[1:]@r[1:])*(1+n[0]**2)*jj/(32*q*q),(r[1:]@r[1:])*jj/(24*q*q)])
    return out
def grid(d):
    mu,w=leggauss(d)
    for x,y in zip(mu,w):
        for phase in np.arange(2*d)*pi/d:
            a=sqrt(1-x*x)
            yield np.array([x,a*np.cos(phase),a*np.sin(phase)]),y/(4*d)
def run(E,m,q,spin,d):
    if E<=2*m:return np.zeros(6)
    s=E*E
    v=sqrt(1-4*m*m/s)
    j,t=(2*v*(3-v*v),v**3*(5-2*v*v)) if spin else (v**3,v**5)
    val=sum(w*event(E,m,q,spin,n) for n,w in grid(d))*v/(8*pi)
    assert abs(val[0]*24*pi/(s*q*q)-j)<1e-10
    assert abs(val[1]*480*pi/s**2-t)<1e-10
    assert np.max(abs(val[[2,4]]-val[1]))<1e-10
    return val
assert event(5,1,1,False,np.array([0.,0.,1.]))[1]==0
print('E species Jxx Txyxy two-polarization-plus-cross omit-cross one-fixed-axis flat-reweight')
for E in (1.5,2,2.5,3.4,3.5,5,10):
    total=np.zeros(6)
    for spin,m,q,name in [(False,1.,1.,'S'),(True,1.7,-1.,'D')]:
        val=run(E,m,q,spin,4)
        fine=run(E,m,-q,spin,8)
        assert np.max(abs(val-fine))<1e-10
        total+=val
        print(E,name,*('%.10g'%u for u in val))
    print(E,'sum',*('%.10g'%u for u in total))
S=4*run(5,0,1,False,8);D=run(5,0,1,True,8)
assert abs(S[0]-D[0])<1e-12 and abs(D[1]/S[1]-.75)<1e-12
print('4 massless complex scalars vs 1 Dirac, common Jxx, ratio T_D/T_4S',round(S[0],9),round(D[1]/S[1],9))
# acceptance cap: only positive weights allowed to transport to full sphere
print('accepted interval |nx|, bin weights multiplied by 24, response to isotropic and n_x^2')
for upper in [1,.8,.6]:
    bins=np.array([[0.,upper/2],[upper/2,upper]])
    A=np.array([np.diff(bins,axis=1).ravel(),np.diff(bins**3,axis=1).ravel()/3])
    g=np.linalg.solve(A,[1,.4])
    assert np.max(abs(A@g-[1,.4]))<1e-12
    print(upper,*('%.7f'%j for j in (*g,*(A@g))))
# Exploratory reduction. Integrate over the actual angular gate without conditioning.
a=(sqrt(1.8)-1)/2
print('binary threshold, maximum rescaled weight',round(a,10),round(1/(1-a),10))
def gate(E,m,q,spin,edge):
    if E<=2*m:return 0.
    v=sqrt(1-4*m*m/E**2)
    acc=0
    mu,w=leggauss(4)
    for x,W in zip((mu+1)*(1-edge)/2+edge,w*(1-edge)/2):
        for sign in [-1,1]:
            n=np.array([sign*x,sqrt(1-x*x),0.])
            acc+=W/2*event(E,m,q,spin,n)[0]
    return acc*v/(8*pi)*(E*v)**2/(24*q*q*(1-a))
for E in (2.5,3.5,5,10):
    vals=[]
    for edge in (a-.005,a,a+.005):
        vals.append(gate(E,1,1,False,edge)+gate(E,1.7,-1,True,edge))
    true=run(E,1,1,False,4)[1]+run(E,1.7,-1,True,4)[1]
    assert abs(vals[1]-true)<1e-10
    print('gate, E, shear, relative bias at -0.005,+0.005',E,*(f'{t:.10g}' for t in [vals[1],vals[0]/true-1,vals[2]/true-1]))
for name,primitive in [('scalar',lambda t:t**3/3),('massless Dirac',lambda t:t-t**3/3)]:
    print(name,'fraction retained and relative response to displaced edges',
          round((primitive(1)-primitive(a))/primitive(1),9),
          *(round((primitive(a)-primitive(b))/(primitive(1)-primitive(a)),9)
            for b in (a-.005,a+.005)))
