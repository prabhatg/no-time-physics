"""Reintegrate in annulus coordinate time with gravitating probe and unchanged material."""
from mechanics import *
from math import exp
def add(m,R,u):
    return m+u*sqrt(1-2*m/R)-u*u/(2*R)
def init(e,ci,co,q=.1):
    d=e-e*e/4
    early=add(d,a,A0);M1=add(early,b,B0)
    EA=q/s(a,m0)
    packet=EA*s(a,early)
    mid=early-packet
    EB=packet/s(b,early)
    U=sqrt(A0*A0-2*EA*A0);V=sqrt(B0*B0+2*EB*B0)
    I=(a,U,ci,equilibrium(a,0,m0-q),d,mid,-EA*s(a,d)/U)
    O=(b,V,co,equilibrium(b,m0-q,M),mid,M1,EB*s(b,M1)/V)
    return early,M1,mid,packet,I,O
def shell_orbit(P,mid):
    R,u,c,w,mi,mo,v0=P
    def material(r):
        A=u*(1+w)/(1+c)*(R/r)**(2*c)
        B=u*(c-w)/(1+c)*(r/R)**2
        return A+B,(c*A-B)/(A+B)
    def rate(t,y):
        r,v=y;mu,omega=material(r)
        l=sqrt(f(r,mi)+v*v);z=sqrt(f(r,mo)+v*v)
        # Acceleration from the pressure jump, independent of potential differentiation.
        acc=(4*omega*l*z-(1+v*v-l*z))/(2*r)
        return np.array([v,acc])*f(r,mid)/sqrt(f(r,mid)+v*v)
    def turn(t,y):return y[1]
    turn.terminal=True
    def guard(t,y):return y[0]-max(2.,2*mo+.001)
    guard.terminal=True
    opts=dict(rtol=1e-12,atol=2e-14,method='DOP853',max_step=.1,dense_output=True)
    sol=solve_ivp(rate,[0,300],[R,v0],events=(turn,guard),**opts)
    if not len(sol.t_events[0]):raise ValueError('turn')
    def back(t,y):return y[0]-R
    back.terminal=True
    ret=solve_ivp(rate,[sol.t[-1],600],sol.y[:,-1],events=back,**opts)
    if not len(ret.t_events[0]):raise ValueError('miss')
    def state(t):
        if t<sol.t[-1]:return sol.sol(t)
        if t<=ret.t[-1]:return ret.sol(t)
        return solve_ivp(rate,[ret.t[-1],t],ret.y[:,-1],**opts).y[:,-1]
    return sol.y[0,-1],ret.t[-1],state,material
def shot(e,ci,co):
    early,M1,mid,packet,I,O=init(e,ci,co)
    x,A,at,material=shell_orbit(I,mid)
    y,B,_,_=shell_orbit(O,mid)
    L=light(a,b,mid)
    delta=A-B-2*L
    def hit(t):return t+light(a,at(t)[0],mid)-B-2*L
    t=brentq(hit,B+L,B+2*L+8,xtol=1e-13)
    r,v=at(t);u=material(r)[0]
    E=packet/(sqrt(f(r,mid)+v*v)-v)
    target=sqrt(u*u+2*E*u)
    final=((u+E)*v-E*sqrt(v*v+f(r,I[4])))/target
    closure=abs(I[4]+target*sqrt(f(r,I[4])+final**2)-target**2/(2*r)-early)
    return [early,M1,packet,packet/s(b,early),x,y,A,B,delta,r-a,final,target-A0,closure,exp(-delta**2/(8*.01**2))]
# Separate time-of-flight quadrature on the mass first integral for resonance scans.
nodes,weights=np.polynomial.legendre.leggauss(80)
def time(P,m):
    R,u,c,w,mi,mo,v0=P
    def energy(r):
        mu=u*((1+w)*(R/r)**(2*c)+(c-w)*(r/R)**2)/(1+c)
        return ((mo-mi)/mu+mu/(2*r))**2-1+2*mi/r
    points=np.linspace(R,2.000001 if v0<0 else 17.999999,800)
    loc=np.where(energy(points)<0)[0]
    if len(loc)==0:raise ValueError('no root')
    i=loc[0];z=brentq(energy,points[i-1],points[i],xtol=1e-14)
    r=z+(R-z)*((nodes+1)/2)**2
    v2=energy(r)
    if min(v2)<=0:raise ValueError('unresolved')
    return abs(R-z)*np.dot(weights,(nodes+1)*np.sqrt(1+v2/f(r,m))/np.sqrt(f(r,m)*v2))
def gap(e,ci,co):
    _,_,m,_,I,O=init(e,ci,co)
    return time(I,m)-time(O,m)-2*light(a,b,m)
def search(out):
    for co in np.linspace(.15,1.,35):
        def cost(ci):return gap(0,ci,co)
        lo=.105;hi=.95
        try:
            if cost(hi)>0:raise ValueError()
            for _ in range(30):
                x=(lo+hi)/2
                try:t=cost(x)
                except ValueError:
                    lo=x;continue
                if t>0:break
                hi=x
            else:raise ValueError()
            ci=brentq(cost,x,hi,xtol=2e-10)
        except ValueError:
            out.writerow([co,'no nominal bracket','','']);continue
        try:val=gap(.02,ci,co)
        except ValueError:val='no probe turn'
        out.writerow([co,'nominal',ci,val])
def main():
    ci=next(float(r['ci']) for r in csv.DictReader(open('tuned.csv')) if r['q']=='0.1')
    with open('probe.csv','w') as file,open('scan.csv','w') as scan:
        out=writer(file,'e early ADM packet incident Ri Ro inner_time outer_time mismatch dR velocity mass_shift budget overlap')
        for e in [0,.000001,.0001,.001,.005,.01,.02,.034]:
            try:row=shot(e,ci,.8)
            except ValueError as exc:
                print(e,exc);out.writerow([e,str(exc)]+['']*13);continue
            print(e,*row,flush=True);out.writerow([e,*row])
        search(writer(scan,'co status ci mismatch'))
if __name__=='__main__':main()
