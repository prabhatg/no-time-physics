from states import *
from numpy.polynomial import Chebyshev

def soft(q,h=.05,L=32):
    r,u,z,w,E=state(q,'A',h,L)
    d=4*pi*h
    lam,psi=eigh_tridiagonal(2/h**2+1-(u/r)**2,-np.ones(len(r)-1)/h**2,select='i',select_range=(0,0))
    P=psi[:,0]/sqrt(d)
    J=u*(P/r)**2
    bare=d*sum(P**4/r**2)/12
    D=lap(len(u),h)+sp.diags(1.5-6*(u/r)**2+7.5*(u/r)**4-w*w)
    U=spsolve(D,u)
    B=spsolve(D,J)
    y=B-U*(4*w*w*(u@B)/(u@u+4*w*w*(u@U)))
    return lam[0],bare,.5*d*(J@y)-bare

def chord(q,a,b):
    r,u,z,w,E=a
    def at(t):
        x=u+t*(b[1]-u)
        y=z+t*(b[2]-z)
        return (x@x)/(u@u)*(energy(x,y,r[0],q)-E)
    D=Chebyshev.interpolate(lambda t:np.array([at(s) for s in t]),8,domain=(0,1))
    return max([at(0),at(1)]+[at(t.real) for t in D.deriv().roots() if abs(t.imag)<1e-6 and 0<t.real<1])

if __name__=='__main__':
    out('control lambda',soft(1277.456)[0])
    for q in [2153.8051,3000,10000]:
        for h,L in [(.2,28),(.1,32),(.05,32),(.05,35)]:
            A,C,B=[state(q,k,h,L) for k in 'ACB']
            out(q,h,L,'energies barriers',A[-1],C[-1],B[-1],C[-1]-A[-1],C[-1]-B[-1])
            if h==.1:
                for k,s in zip('ACB',[A,C,B]):
                    out(k,'l0 pair l1 l2',*[v for l in [0,1,2] for v in
                        eigh(Hessian(s,l).toarray(),subset_by_index=[0,int(l==0)],eigvals_only=True)])
                out('chords under C',chord(q,C,A)<1e-7,chord(q,C,B)<1e-7)
        for k in 'AB':
            _,e,w,sol=initial(q,k)
            R=brentq(lambda x:sol.sol(x)[0]-sol.sol(.001)[0]/sqrt(2),.01,26)
            out(q,k,'E w Rhalf',q*e,w,R)
        out('beat period',2*pi/abs(initial(q,'A')[2]-initial(q,'B')[2]))
    for q in [3000,10000,13000,14000,14500,14624.44]:
        h,L=(.02,35) if q>14600 else (.05,32)
        l,bare,b=soft(q,h,L)
        out(q,'lambda bare b',l,bare,b)
        if q>14600:continue
        D=state(q,'C',h,L)[-1]-state(q,'A',h,L)[-1]
        out('barrier actual quartic ratio bounce estimate',D,l*l/(16*b),16*b*D/l**2,l**1.5/(3*b))
