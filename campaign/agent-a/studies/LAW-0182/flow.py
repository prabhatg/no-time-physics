from score import *
from scipy.optimize import brentq
def face(m,l=1):
    d=m*m+1+l
    return 1/((d*d-1-l*l)**2/(2*l*l)-2)
for m in [.1,.10652,.2,.23,.33,.4]:
    b=1+1/face(m)
    r=b-np.sqrt(b*b-1)
    print('face',m,'K,a1Boson,a1Grass',fmt([face(m),r,-.5/b]))
    # single flux on grounded link, or odd winding on a 3-cycle
    assert (-.5/b)**3<0 and (-.5/b)**4>0
print('quadratic root %.10f'%brentq(lambda m:4*np.pi*(face(m)+.04229090345)-137.036,.08,.13))
for lam in [.5,1]:
    for theta in [0,.7,1.2,np.pi]:
        l=np.array([1,lam,1,lam])*np.exp(1j*theta/4)
        A=np.diag(l)@np.roll(np.eye(4),-1,axis=1)
        d=1+lam+.10652**2
        assert abs(np.linalg.det(d*np.eye(4)-A-A.conj().T)-2*lam**2*(1+1/face(.10652,lam)-np.cos(theta)))<1e-12
print('mode L hs ht v err cold hot moves')
for mode in [0,1,2]:
    for L in [4,6,8]:
        a=[np.loadtxt(Path(sys.argv[1])/('g%d%d%d'%(mode,L,h))) for h in (0,1)]
        x=np.vstack(a)[:,2:4]
        f=lambda y:np.sqrt(y[0]/y[1])
        mu,err=jk(x,np.ones(len(x)),f,60)
        print(mode,L,fmt([*x.mean(0),mu,err,*[f(y.mean(0)[2:4]) for y in a]]),int(sum(y[-1,1] for y in a)))
def pol(eta,temporal,n,m=.1):
    # External x component. q in y, exchanged with t for temporal response.
    nodes,w=np.polynomial.legendre.leggauss(n)
    h=np.arcsinh(np.pi/m)
    a=(1+nodes)*h/2
    k=m*np.sinh(a)
    w=w*m*np.cosh(a)*h/(2*np.pi)
    y,z,t=np.meshgrid(k,k,k,indexing='ij',sparse=True)
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    r,tau=(1,eta) if temporal else (eta,1)
    sy,cy=np.sin(y),np.cos(y)
    ans=np.zeros(6)
    for x,d in zip(k,w):
        sx,cx=np.sin(x),np.cos(x)
        B=m+3*eta+1-eta*(cx+np.cos(z))-tau*np.cos(t)
        M=B-r*cy
        G=eta**2*(sx*sx+np.sin(z)**2)+tau**2*np.sin(t)**2
        R=G+(r*sy)**2+M*M
        p=sx*(eta*cx+M)
        u=2*p*p-R
        avg=lambda X: d*np.sum(W*X)
        ans[0]+=4*avg(eta**2*u/R**2-eta*(cx*M-eta*sx*sx)/R)
        for i,q in enumerate([1.,.5,.125,.03125,.00390625]):
            c,s=np.cos(q/2),np.sin(q/2)
            U=B-r*cy*c
            P=(r*sy*s)**2
            num=2*sx*sx*((eta*cx+U)**2-P)-(G+r*r*(sy*sy-s*s)+U*U-P)
            den=(R+2*r*B*cy*(1-c))**2-(2*r*B*sy*s)**2
            ans[i+1]+=avg(eta**2*(num/den-u/R**2))/s**2
    return ans
for eta in [1.,.8]:
    for n in [22,32,40]:
        S,T=[pol(eta,t,n) for t in [False,True]]
        print('eta n Ward residue and pol S,T',eta,n,fmt(S),fmt(T))
    assert max(abs(S[0]),abs(T[0]))<1e-9
    if eta==1:assert abs(S[-1]-.04229090345)<4e-6 and abs(S-T).max()<1e-9
    q=np.array([1.,.5,.125,.03125,.00390625])
    A=.1+eta*(1-np.cos(q))
    E=np.arccosh(1+((eta*np.sin(q))**2+A*A)/(2*(1+A)))
    h=np.log(1.1)
    print('carrier',eta,fmt(np.sqrt(E**2-h*h)/q),'limit %.8f'%np.sqrt(h*(eta**2/np.sinh(h)+eta)*np.exp(-h)))
    for m in [.1,.10652]:
        for l,K in [(1,0),(.5,0),(.5,1)]:
            v=np.sqrt((face(m)+K+S[1:])/(face(m,l)+K/.81+T[1:]))
            print('m lambda K v',m,l,K,fmt(v))
