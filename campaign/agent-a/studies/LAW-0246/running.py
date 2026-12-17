"""Independent stress tests. See trace.md for the deliberate truncations."""
from thermal import *
from scipy.special import k1
from scipy.optimize import brentq
pi=np.pi
def beta(t,y):
    a,b,c,h,l=y  # gY^2, g2^2, gs^2, yt^2, lambda
    return np.array([41*a*a/3,-19*b*b/3,-14*c*c,
             h*(9*h-17*a/6-9*b/2-16*c),
             24*l*l+l*(12*h-9*b-3*a)-6*h*h+3/8*(2*b*b+(a+b)**2)])/(16*pi*pi)
rg=solve_ivp(beta,(0,6),np.r_[np.array([.3583,.6478,1.1666,.9369])**2,.126],
             dense_output=True,method='DOP853',rtol=1.e-12,atol=1.e-14)
def components(t,scale=1.):
    a,b,c,h,l=rg.sol(np.log(scale*pi*t/173.))
    tau=.5*(125./t)**2
    return np.array([441*c*c/54,
             395*b*b/288-10269*a*a/7776-b*a/32,
             -h*(7*h/32-5*c/6-15*b/64-85*a/576),
             -l*(l+h/2-(a+3*b)/8),
             tau*(h+2*l-(a+3*b)/4)-2*tau**2,
             -(32*c**2.5*2**1.5*1.75+12*b**2.5*(11/6)**1.5*(19/24)
               -4*a**2.5*(11/6)**1.5*(41/24))/(4*pi)])/(4*pi)**2
def gas(t,m,g,fermion):
    z=m/t
    return g*z**3/(2*pi**2)*sum(((-1)**(j+1) if fermion else 1)*k1(j*z)/j for j in range(1,1501))
def main():
    R=Response(model,mfit)
    for t in (170,200,500,1000,2000,5000,10000):
        u,err,e=eos(np.log(t/170))
        out('T f sigma QCD EW top lambda mass rings free_top free_H',t,u*e,err*e,*components(t),gas(t,173,12,True),gas(t,125,1,False))
    # Hold all other terms fixed and replace only the indicated running difference.
    def shifts(x,c,width):
        t=170*np.exp(x)
        q=components(t)
        up=components(t,2)-q
        down=components(t,.5)-q
        return samples(x,np.zeros((len(c),2)),width)+smooth(x/.35)*np.vstack([
            np.zeros_like(x),-q[1],-q[2],-q[3],up.sum(0),down.sum(0),
            gas(t,173,12,True)+gas(t,125,1,False)])
    vals=screen(R,History(np.zeros((7,2)),fun=shifts))
    for label,z in zip('base drop_G12 drop_top drop_quartic scale2 scale_half add_pole_gases'.split(),vals.T):
        out(label,'A cold Y10 V10',*z[2:])
    # Tie the stiff pulse to the new central profile, same cold phase as LAW-0245.
    r,F,p,v,k,s=R.f
    y=p
    for j in range(6):y=p+k*(1+F+y)**.25
    init=R.evolve(np.array([[y],[v]]),True,.04)
    init[0]+=R.i[1]
    H=History()
    r=H.at(xmax)[0][0]*1.e16*R.unit
    start=move(R,H,init,True).ravel()
    def ode(x,z):
        Y,V=z
        r1=r*np.exp(6*x)
        h=hub(r1,Y,V)
        return [-V/h,3*V+(Y+2*r1)/h]
    def solve(span,z):
        return solve_ivp(ode,span,z,dense_output=True,rtol=1e-12,atol=1e-17,method='DOP853').sol
    sol=solve((0,.02),start)
    L=brentq(lambda x:sol(x)[1],0,.02,xtol=1.e-16)
    Y=sol(L)[0]
    end=np.array([solve((L*c,0),[Y,0])(0) for c in (.999,1,1.001)]).T
    cold=screen(R,History(np.zeros((3,2))),end)[3]
    out('central stiff Y V L Ystart cold- cold cold+',*start,L,Y,*cold)
    assert abs(cold[1]-1)<.001
if __name__=='__main__':main()
