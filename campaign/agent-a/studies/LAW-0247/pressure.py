"""Matched variations of the six-flavour pressure. mu = pi*T*2**s."""
from thermal import *
from running import rg
from scipy.special import zeta
pi=np.pi
n=6
z=zeta(3.)
b=np.array([11-2*n/3,102-38*n/3,2857/2-5033*n/18+325*n**2/54,
 149753/6+3564*z-(1078361/162+6508*z/27)*n+(50065/162+6472*z/81)*n*n+1093*n**3/729])
def beta(t,a):
    r=a/4
    return -8*r*r*np.polynomial.polynomial.polyval(r,b)
flow=solve_ivp(beta,(0,6),[(1.1666/(2*pi))**2],dense_output=True,rtol=1.e-13,atol=1.e-16,method='DOP853')
def strong(a,s,q):
    L=(s-1)*np.log(2.)
    t=1+n/6
    k=1-2*n/33
    h=1+5*n/12
    p4=237.2+15.96*n-.415*n*n+67.5*t*np.log(a*t)-165/8*h*k*L
    p5=t**.5*(-799.1-21.96*n-1.926*n*n+247.5*t*k*L)
    p6=((-659.2-65.89*n-7.653*n*n+742.5*t*k*L)*np.log(a*t)-475.6*np.log(a)
     -1815/16*h*k*k*L*L+(2932.9+42.83*n-16.48*n*n+.2767*n**3)*L+5000*q)
    return 8*pi*pi/45*(1+21*n/32-3.75*h*a+30*(t*a)**1.5+p4*a*a+p5*a**2.5+p6*a**3)
def terms(T,s,q):
    t=np.log(pi*T/173)+s*np.log(2.)
    assert t.min()>=0 and t.max()<=6
    shape=t.shape
    a=flow.sol(t.ravel())[0].reshape(shape)
    g,w,_,y,l=rg.sol(t.ravel()).reshape((5,)+shape)
    c=4*pi*pi*a
    # Complex step to differentiate in a at fixed mu/T.
    D=strong(a+1.e-20j,s,q).imag*1.e20*beta(0,a)
    tau=.5*(125/T)**2
    ew=(395*w*w/288-10269*g*g/7776-w*g/32
        -y*(7*y/32-5*c/6-15*w/64-85*g/576)-l*(l+y/2-(g+3*w)/8)
        +tau*(y+2*l-(g+3*w)/4)-2*tau**2
        -(12*w**2.5*(11/6)**1.5*(19/24)-4*g**2.5*(11/6)**1.5*(41/24))/(4*pi))/(4*pi)**2
    return D,ew
def generate(x,c,width):
    s,q=c.T[:,:,None]
    T=170*np.exp(x)
    D,E=terms(T,s,q)
    A,B=terms(T,0,0)
    return samples(x,0*c,width)+smooth(x/width)*(D-A+E-B)
def fluid(c,n=32,width=.12):return History(c,n,width,fun=generate)
def errors(H):
    sel=(xdata>0)&(xdata<xmax)
    x=xdata[sel]
    e,f,d=H.at(x)
    def gap(calc,c,err):return np.max(abs(calc-c[sel,None])/err[sel,None],axis=0)
    return np.vstack([gap(f/e,1-3*w,3*dw),gap(e*30/pi**2,gr,dgr),gap((4*e-f)*7.5/pi**2,gs,dgs),
           np.min(f/e,axis=0),np.min(d,axis=0),np.max(d,axis=0)])
def main():
    for t in [170,200,500,1000,2000,5000,10000]:
        a,e=terms(np.array(float(t)),0,0)
        out('T D6 EW qshift down up',t,a,e,terms(np.array(float(t)),0,1)[0]-a,*[sum(terms(np.array(float(t)),i,0))-e-a for i in [-1,1]])
    for m in [mfit,20.]:
        R=Response(model,m)
        C=np.array([[s,q] for s in np.linspace(-1,1,17) for q in np.linspace(-1,1,81)])
        H=fluid(C)
        e=errors(H)
        a=screen(R,H)
        allowed=(e[:3].max(0)<1)&(e[4]>1/3)
        pos=allowed&(e[3]>0)
        out('m total table positive',m,len(C),allowed.sum(),pos.sum())
        for label,mask in [('all',np.ones_like(pos)),('table',allowed),('positive',pos)]:
            for j in [2,3]:
                i=np.argmin(np.where(mask,a[j],np.inf))
                out(label,'minimize',j,'s q A C Y V errors u_min D',*C[i],*a[2:,i],*e[:,i])
        for sign in [-1,0,1]:
            for q in [-1,0,1]:
                i=np.flatnonzero((C[:,0]==sign)&(C[:,1]==q))[0]
                out('corner s q A cold u_min maxerror',sign,q,a[2,i],a[3,i],e[3,i],max(e[:3,i]))
        for step in [.0002,.0001]:
            trial=screen(R,fluid(np.vstack((step*np.eye(2),-step*np.eye(2)))))
            J=(np.log(trial[2:4,:2])-np.log(trial[2:4,2:]))/(2*step)
            out('step J',step,*J.ravel())
            for r in [-.9,0,.9]:
                G=J@np.array([[1,r],[r,1]])@J.T
                out('rho cov11 cov12 cov22',r,G[0,0],G[0,1],G[1,1])
if __name__=='__main__':main()
