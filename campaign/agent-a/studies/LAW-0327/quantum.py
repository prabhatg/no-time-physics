"""Two-qubit stress, sharp-energy rivals and coherence budget."""
from source import *
from scipy.linalg import expm,eigvalsh
from scipy.special import xlogy
X=np.eye(2)[::-1];Z=np.diag([1.,-1.]);I=np.eye(2)
def pair(op):return (np.kron(I,op)+np.kron(op,I))/2
J=np.eye(4);L=pair(X);D=np.kron(X,X)
def tr(O,dm):return np.trace(O@dm).real
def source(u):
    _,a,A,b,i,m=fields(u)
    omega=.12/m
    H=J+omega*pair(Z)
    P=a*(J-L)
    G=u*A*J/2+(a+u*(-alpha*u+a*A+b)/2)*(J-L)+u*a*b*(D-L)
    return H,P,G
def S(dm):
    e=eigvalsh(dm).clip(0)
    return -sum(xlogy(e,e))
def run():
    u=.6
    _,a,A,b,_,m=fields(u)
    H,P,G=source(u);om=.12/m
    delta=1e-5
    def E(x,y):return H-x*P-2*y*G
    assert abs((E(-delta,0)-E(delta,0))/(2*delta)-P).max()<1e-10
    assert abs((E(0,-delta)-E(0,delta))/(4*delta)-G).max()<1e-10
    plus=np.ones((4,4))/4
    rec=[]
    for t in 2*pi*np.arange(128)/128:
        U=expm(-1j*H*t/om);state=U@plus@U.conj().T
        x=np.cos(t)
        p=tr(P,state);g=tr(G,state)
        assert max(abs(p-a*(1-x)),abs(g-tang(u,x)),abs(tr(H,state)-1))<1e-10
        rec.append([t,p,g,tr(P@P,state)-p*p,tr(G@G,state)-g*g])
    np.savetxt('pair.dat',rec,fmt='%.14g')
    co=2*abs(np.fft.rfft(np.array(rec)[:,2])/128)
    print('harmonics 1 2 3 energy SD',*co[1:4],np.sqrt(tr(H@H,plus)-1))
    assert abs(co[2]-u*a*b/2)<1e-12
    mixedMean=u*A/2+a+u*(-alpha*u+a*A+b)/2
    for sign in [1,-1]:
        bell=np.array([0.,1.,sign,0.])/np.sqrt(2)
        red=bell.reshape(2,2);assert np.linalg.norm(red@red.T-I/2)<1e-12
        assert np.linalg.norm(H@bell-bell)<1e-12
        print('Bell energy pr pt excess',bell@H@bell,bell@P@bell,bell@G@bell,bell@G@bell-mixedMean)
        assert abs(bell@G@bell-mixedMean-sign*u*a*b)<1e-12
    for name,state in [('endpoints',(plus+np.kron(Z,Z)@plus@np.kron(Z,Z))/2),('uniform',J/4)]:
        print(name,'S, G-mean, pr variance',S(state),tr(G,state)-mixedMean,tr(P@P,state)-tr(P,state)**2)
    # X-basis unsharp binary meter on each spin. At t=0 choose density initially
    # diagonal along X. Read at pi/2 so X and Z components vanish.
    U=expm(-1j*H*pi/(2*om));dm=U@plus@U.conj().T
    for eta in [0,.5,.9,1.]:
        mu=np.sqrt(1-eta**2);p=(1+mu)/2
        out=dm
        for W in [np.kron(X,I),np.kron(I,X)]:
            out=p*out+(1-p)*W@out@W
        late=U@out@U.conj().T
        print('meter strength retained contrast entropy p(pi) mean E',eta,mu,S(out),tr(P,late),tr(H,out))
        assert abs(tr(P,late)-a*(1+mu))<1e-12
    # Degenerate meter copying one binary record to a blank pointer
    for collision in [0,1]:
        v=np.zeros((2,2));v[0,0]=1/np.sqrt(2);v[1,collision]=1/np.sqrt(2)
        print('copy',collision,'entanglement',S(v@v.T),'pointer entropy',S(v.T@v))
if __name__=='__main__':run()
