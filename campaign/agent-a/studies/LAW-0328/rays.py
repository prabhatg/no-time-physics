"""Direct phase, coordinate ray, and projective lift use separate ODEs."""
from source import *
from scipy.integrate import quad
four=np.array([.17,1.23,3.05,4.83])
def cr(w):
    a,b,c,d=np.moveaxis(w,-1,0)
    return np.sin((a-c)/2)*np.sin((b-d)/2)/(np.sin((a-d)/2)*np.sin((b-c)/2))
def spin(q):return np.array([np.sin(q/2),np.cos(q/2)])
def phase(S):return 2*np.arctan2(S[0],S[1])
def lift(om,s):
    def L(u,U):
        f,_,_,b,_,m=fields(u)
        k=s*om*R/(m*np.sqrt(f))
        return (np.array([[-b,k],[-k,b]])@U.reshape(2,2)).ravel()/2
    i=(1-s)/2
    return iv(L,np.eye(2).ravel(),1-i,i)(1-i).reshape(2,2)
def leg(om,s,T,delta=0):
    def ray(u,y):
        f,_,_,b,I,m=fields(u)
        t,j=np.split(y,2)
        return np.r_[rhs(u,t,delta)+s*R*om*np.exp(delta*I)/(m*np.sqrt(f)),-b*(np.cos(t)+delta*np.cos(2*t))]
    i=(1-s)/2
    return np.split(iv(ray,np.r_[T,T*0],1-i,i)(1-i),2)
def coord(om,s,T):
    def ray(u,t):
        return s*R*om/(lapse(u,t)*np.sqrt(fields(u)[0]))
    i=(1-s)/2
    return iv(ray,T,1-i,i)(1-i)
def echo(om,x,d=0):
    a,b=leg(om,-1,x,d)
    c,e=leg(om,1,a,d)
    return a,c,b+e
def test(om):
    W=np.arange(128)*pi/64
    P=np.r_[four,W]
    L=lift(om,-1);U=lift(om,1)@L
    a,t,j=echo(om,P);b,r,k=echo(om,P,.2)
    y=coord(om,-1,P);z=coord(om,1,y)
    assert max(abs(np.cos(a)-cosloc(0,y)).max(),abs(t-z).max())<1e-8
    for V,X,Y in [(L,a,b),(U,t,r)]:
        assert abs(np.linalg.det(V)-1)<1e-9
        assert abs(np.sin((X-phase(V@spin(P)))/2)).max()<1e-9
        assert abs(cr(X[:4])-cr(four))<1e-8
        # The first three pairs fix projective coordinates of the fourth.
        A,B,Cp,D=spin(X[:4]).T
        det=lambda x,y:x[0]*y[1]-x[1]*y[0]
        # det(A,C)*det(B,D) = cr*det(A,D)*det(B,C)
        guess=det(A,Cp)*B-cr(four)*det(B,Cp)*A
        err=abs(det(guess,D))/np.linalg.norm(guess)
        assert err<1e-8
        print('leg',om,cr(four),cr(X[:4]),cr(Y[:4])-cr(four),'held out',err)
    dt=1e-4
    g=(echo(om,P+dt)[1]-echo(om,P-dt)[1])/(2*dt)
    red=np.exp(-j)
    assert max(abs(g*red-1))<1e-7
    assert abs(red-((U@spin(P))**2).sum(0)).max()<1e-9
    def spectrum(q):
        f=np.fft.rfft(q[4:])/128
        return np.r_[f[0].real,2*abs(f[1:4])]
    coeff=spectrum(red)
    assert abs(coeff[0]**2-coeff[1]**2-1)<1e-9 and coeff[2]<1e-9
    radar=(t-P)*np.sqrt(1-C)/(2*om)
    print('echo',om,'radar min max, redshift min max',radar.min(),radar.max(),red.min(),red.max())
    print('harmonics fundamental and rival',*coeff,*spectrum(np.exp(-k)))
    print('echo phase excursion relative to fixed delay',np.ptp(t-P))
    return np.c_[P,a,t,red,b,r,np.exp(-k),radar]
def sample(data):
    rng=np.random.default_rng(32701)
    def run(z,eff,vis):
        # independently prepared X and Y shots for each phase
        q=np.stack([np.cos(z),np.sin(z)])*vis
        n=rng.binomial(2**20,eff,size=(256,2,4))
        m=rng.binomial(n,(1+q)/2)
        w=2*m/n-1
        theta=np.arctan2(w[:,1],w[:,0])
        return cr(theta),np.c_[n.reshape(256,8),m.reshape(256,8)]
    raw=[]
    for j in [2,5]:
        z=data[:4,j]
        for E,V in [(.5,1),(.49,1),(.5,.8)]:
            q,r=run(z,E,V);raw.append(r)
            print('readout',j,E,V,'mean-ideal SD SE difference in SE',q.mean()-cr(z),q.std(ddof=1),q.std(ddof=1)/16,(q.mean()-cr(four))/(q.std(ddof=1)/16))
    np.savetxt('readout.dat',np.vstack(raw),fmt='%d')
if __name__=='__main__':
    print('proper length',quad(lambda u:R/np.sqrt(fields(u)[0]),0,1)[0])
    D=[test(x) for x in [.12,.37,1.1]]
    np.savetxt('rays.dat',np.vstack(D),fmt='%.13g')
    sample(D[0])
