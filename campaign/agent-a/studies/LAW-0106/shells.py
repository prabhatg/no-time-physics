"""Fixed-areal-radius reservoir shells and radial rays. G=c=1."""
import csv
import numpy as np
from scipy.integrate import solve_ivp,quad,simpson
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
a,b,I,D=4.,10.,7.,18.
M=1.3
def S(r,m):return np.sqrt(1-2*m/r)
def primitive(x):
    z=np.clip(x,0,1)
    return z**3*(10-15*z+6*z*z)
def mass(u,q,T):
    x=np.clip(u/T,0,1)
    return .95-q*primitive(x),-30*q*x*x*(1-x)**2/T
def proper(m):
    return a*(1-S(a,m)),b*(S(b,m)-S(b,M))
def rate(r,m):
    return S(r,m)/S(b,m)*S(b,M)/S(D,M)
def accel(r,m,dm=0):
    return m/(r*r*S(r,m))-dm/(r*S(r,m)**3)
def shell(r,mi,mo,di,do):
    jump=S(r,mi)-S(r,mo)
    energy=r*jump
    # Dimensionless by using total proper energy and area times tangential pressure.
    p=.5*r*r*(accel(r,mo,do)-accel(r,mi,di)-jump/r)
    return energy,p
def static(m):
    def travel(l,h,x):return (h-l)+2*x*np.log((h-2*x)/(l-2*x))
    return 2*S(D,M)*(travel(b,D,M)+S(b,m)/S(b,M)*(travel(a,b,m)+a/S(a,m)))
def radar(q,T,n):
    # u at inward crossing of outer surface. U,V are retarded times in exterior, cavity.
    u=np.linspace(-120,T+120,n+1)
    m,_=mass(u,q,T)
    def clock(y):
        f=CubicSpline(u,y).antiderivative()
        return lambda x:f(x)-f(0)
    U=clock(S(b,m)/S(b,M)); V=clock(S(a,m))
    rows=[]
    for start in np.r_[-80.,np.linspace(-24,T+5,32),T+60]:
        emit=U(start)-2*((D-b)+2*M*np.log((D-2*M)/(b-2*M)))
        def rhs(r,y):return -2/(1-2*mass(y[0],q,T)[0]/r)
        z=solve_ivp(rhs,(b,a),[start],rtol=1e-12,atol=1e-13,max_step=3072/n*.1,method='DOP853')
        assert z.success
        hit=z.y[0,-1]
        out=brentq(lambda w:V(w)-V(hit)-2*a,hit,hit+20)
        rows.append([start,emit,hit,out,S(D,M)*(U(out)-emit)])
    return np.array(rows)

def run(q,T,table,flight,ray):
    u=np.linspace(0,T,2049)
    m,dm=mass(u,q,T)
    E,P=shell(a,0,m,0,dm)
    F,Q=shell(b,m,M,dm,0)
    ca=rate(a,m);ci=rate(I,m)
    Ta=S(a,m);Tb=S(b,m)
    L1=-dm/Ta**2; L2=-dm/Tb**2
    dtD=S(D,M)*Tb/S(b,M)
    e1,e2=E[0]-E[-1],F[-1]-F[0]
    # Receiver stores local energy. A static momentum sink must balance the flux.
    er=max(abs(simpson(L1*Ta,x=u)-e1),abs(simpson(L2*Tb,x=u)-e2))
    # spacelike time t=u+r. Three disjoint mass increments.
    t=np.linspace(0,T+b+3,1001)
    inner=mass(t-a,q,T)[0];outer=mass(t-b,q,T)[0]
    field=outer-inner
    assert field.min()>-1e-12
    for k in range(0,len(t),10):flight.writerow([q,T,t[k],inner[k],field[k],M-outer[k]])
    for k in range(0,len(u),16):
        table.writerow([q,T,u[k],m[k],E[k],F[k],P[k],Q[k],ca[k],ci[k],accel(I,m[k],dm[k]),accel(D,M),
                        L1[k],L2[k],Ta[k],Tb[k],dtD[k]])
    r=radar(q,T,3072);z=radar(q,T,6144)
    for row in z:ray.writerow([q,T,*row])
    raderr=max(abs(r[:,-1]-z[:,-1]).max(),abs(z[0,-1]-static(m[0])),abs(z[-1,-1]-static(m[-1])))
    diff=simpson((ca-ca[0])*dtD,x=u)
    # Single free receiver recoil for the same local photon energy as the absorbed packet.
    mf=np.sqrt(100+20*e2)
    # Evaluate support ratios. The absolute pressure must be <= surface energy density.
    return [q,T,e1,e2,e1-e2,max(field),max(abs(P)/E),max(abs(Q)/F),ca[0],ca[-1],ci[0],ci[-1],
            z[0,-1],z[-1,-1],diff,1.7*diff,10+e2-mf,er,raderr]
def writer(file,header):
    w=csv.writer(file,lineterminator='\n');w.writerow(header.split());return w
if __name__=='__main__':
    with open('surfaces.csv','w') as h,open('flight.csv','w') as f,open('radar.csv','w') as g,open('transport.csv','w') as l:
        table=writer(h,'q T u m inner outer p_inner p_outer C_D I_D aI aD LA LB dC dB dD')
        flight=writer(f,'q T t enclosed radiating exterior_shell')
        ray=writer(g,'q T crossing_b emit_U crossing_a return_u proper_delay')
        summary=writer(l,'q T emitted received difference peak_flight dec_a dec_b initial_C late_C initial_I late_I before after phase1 phase2 kinetic ledger_error radar_error')
        for q in [0,.05,.2,.45]:
            for T in [6,24,96]:
                w=run(q,T,table,flight,ray);summary.writerow(w)
                print('pulse, DEC ratios, clock change, delay change, errors',q,T,*w[6:8],w[9]-w[8],w[13]-w[12],*w[-2:],flush=True)
    print('flat spacetime clocks, force, roundtrip',S(a,0)/S(D,0),accel(D,0),2*D)
