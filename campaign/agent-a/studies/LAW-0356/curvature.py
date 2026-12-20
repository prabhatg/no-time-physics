"""Local BD layers on all possible active orders, with Poisson edit tests."""
from math import pi, exp, sqrt, log
import numpy as np
from scipy.integrate import quad
# Cardinality of each open interval from the strict transitive closure.
o=np.array([[0,1,1,1],[0,0,0,1],[0,0,0,1],[0,0,0,0]])
def bd(m):
    L=np.array([1,-9,16,-8])
    return 1-(m*L[m@m]).sum(0)
a=bd(o)
b=a*np.array([0,1,1,0])
c=np.r_[0,bd(o[1:3,1:3]),0]
assert list(a)==[1,0,0,-17] and list(b)==[0,0,0,0] and list(c)==[0,1,1,0]
scale=8/sqrt(6)
print('ell^2 R divided by 8/sqrt(6)',a,b,c)
print('all-site positivity interval',*['%.10g'%(x/scale) for x in sorted(np.roots([153,336,-45]))])
print('interior without tips positivity above','%.10g'%(-5/3/scale))
q=exp(-1)/2
p=1-quad(lambda r:(1-r)**2*(4*pi*r*r-6*pi*r**3+8*r**4-r**5),0,1)[0]
eta=-29/21/p
P=q*p
def matrix(h,u):
    m=np.diag(3+h).astype(complex)
    m[0,1]=-np.exp(1j*u)
    m[0,2]=m[1,3]=m[2,3]=-1
    return m+np.triu(m,1).conj().T
def check(xi,name,mask,ok):
    h=xi*scale*mask
    x,u,v,y=3+h
    z=x*u*v*y-(x+y)*(u+v)
    mats=[matrix(h,t) for t in [0,pi/2]]
    for i,m in enumerate(mats):
        assert abs(np.linalg.det(m)-(z+2*i))<1e-10
    eig=min(np.linalg.eigvalsh(m)[0] for m in mats)
    assert abs(eig)>1.e-10 and (eig>0)==ok
    if not ok:
        print(name,'%.7g %.8g invalid'%(xi,eig))
        return
    g=log(1+2/z)
    print(name,*('%.9g'%k for k in [xi,eig,g,2/(z+2),P*g*g*4,P*g*g*(4+1.5*eta)]))
print('rule xi minimumEigenvalue Gamma phaseDerivative D-minus-averagedInsert variance gaps for trace and density')
for xi in (-.1,0,.02,1/6):
    t=scale*xi
    check(xi,'all',a,45-336*t-153*t*t>0)
    check(xi,'interior',b,True)
    check(xi,'cut',c,t>-5/3)
z=eta/4
bound=P*(2+2*p+6*z)
assert bound>.16 and 0<3+6*z<9
print('P eta lowerGap',*['%.10g'%u for u in [P,eta,bound]])
def spacelike(a,b):
    v=a-b
    return (v[:,0]**2<np.sum(v[:,1:]**2,1)).astype(float)
rng=np.random.default_rng(3561023)
print('side means score insertion deletion, volume times window variances same order, mean paired square gap, 95pct half width and 1-power log upper bound')
for L,batch in [(4,256),(8,32),(16,2)]:
    V=L**4
    out=[]
    for step in range(256//batch):
        n=rng.poisson(1,batch*V)
        I=np.zeros(len(n))
        A=I.copy()
        D=I.copy()
        n1=n==1
        X,Y=rng.random((2,n1.sum(),4))
        A[n1]=spacelike(X,Y)
        n2=n==2
        X,Y=rng.random((2,n2.sum(),4))
        I[n2]=spacelike(X,Y)
        A[n2]=-I[n2]
        D[n2]=2*I[n2]
        n3=n==3
        X,Y,Z=rng.random((3,n3.sum(),4))
        D[n3]=-(spacelike(X,Y)+spacelike(X,Z)+spacelike(Y,Z))
        # The coordinates of the inserted event cannot alter activation outside n=1.
        W,A,D=[F+z*I for F in (I,A,D)]
        out.append(np.array([W,A,D,D**2-A**2]).reshape(4,batch,V).mean(axis=2))
    data=np.concatenate(out,axis=1)
    N=V*256
    width=10*sqrt(log(40)/(2*N))
    logalpha=-2*N*(max(.16-width,0)/10)**2
    print(L,*('%.8g'%k for k in [*data[:3].mean(1),*np.var(data[:3],axis=1,ddof=1)*V,data[3].mean(),width,logalpha]))
    if L==16:assert logalpha<log(.2) and data[3].mean()>width
