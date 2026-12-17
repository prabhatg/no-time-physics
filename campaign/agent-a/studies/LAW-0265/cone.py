"""Two canonical fields in a flat FLRW background. GeV. N=H0*time until matching surface."""
from math import *
from scipy.integrate import solve_ivp
import numpy as np
M=2.435e18; f=sqrt(M*.938272); a=.002030978105; b=.01755384599; G=1555848.307
H=G**2/(sqrt(3)*M); q=b*f*f/(4*M*M); C=8*(1-q)*(M*a/f**2)**2
S=3*H*H*a; D=.0755**4/(a*S); J=.042**4; trace=4*J/(sqrt(6)*M*S)
R=f/a; edge=2.5; rel=(a/M)**2; nat=.00031292872
def align(t):
    t=remainder(t,2*pi)
    p=t/5.3
    for j in range(4):
        h=asin(.15*sin(p))
        p-=(5*p+2*h-t)/(5+.3*cos(p)/cos(h))
    return (225*cos(p)+600*sqrt(1-(.15*sin(p))**2))/825,-45*sin(p)/825
def terms(r,t,d,cut,j):
    z=(r/R)**2
    F=1-q*z-(1-q)*z*z
    g,gp=align(t)
    smooth=max(0.,r/edge-1) if cut else 0.
    fac=d*exp(-smooth**2)
    amp=d*edge*(1+sqrt(pi)/2*erf(smooth)) if smooth>0 else d*r
    w=amp/r*(1-z)**2
    radial=fac*(1-z)**2-4*z*(1-z)*amp/r
    cold=D*z*z
    V=-r*w*g + cold*(1-cos(t))+j*r*sin(t)
    gr=F*r*(b+C*r*r)+radial*g-4*cold*(1-cos(t))/r-j*sin(t)
    gt=w*gp-cold*sin(t)/r-j*cos(t)
    return F*F+rel*V,gr,gt
def run(deg,inward,tan=0,d=1.,cut=False,j=trace,tol=2e-9,save=False):
    # integrate locally in polar coordinates and H0 time
    def eq(n,y):
        r,t,u,w,ef=y
        V,gr,gt=terms(r,t,d,cut,j)
        h=sqrt(V+rel*(u*u+w*w)/6)
        return u,w/r,3*(gr-h*u)+w*w/r,3*(gt-h*w)-w*u/r,h
    def out(n,y):return y[0]-edge
    out.terminal=True;out.direction=1
    def turn(n,y):return y[2]
    turn.direction=1
    init=[1.,deg,-inward,tan,0]
    sol=solve_ivp(eq,[0,400],init,events=[out,turn],method='DOP853',rtol=tol,atol=tol*1e-3,max_step=.15,dense_output=save)
    assert sol.success and len(sol.t_events[0])==1
    r0,t0,u0,w0,n0=sol.y_events[1][0] if inward else init
    r,t,u,w,n=sol.y[:,-1]
    if save:
        ss=sol.sol(np.linspace(0,sol.t[-1],161))
        paths.append((ss[0]*np.cos(ss[1]),ss[0]*np.sin(ss[1])))
    # s=log r, P=u/r², w=r theta_dot. H includes radial kinetic energy.
    def roll(s,y):
        t,P,w,N=y
        r=exp(s);u=P*r*r
        V,gr,gt=terms(r,t,d,cut,j)
        h=sqrt(V+rel*(u*u+w*w)/6)
        return w/u,(3*(gr-h*u)+w*w/r)/(r*u)-2*P,3*r*(gt-h*w)/u-w,h*r/u
    tail=solve_ivp(roll,[log(edge),log(R)],[t,u/r**2,w,n],method='DOP853',rtol=tol,atol=tol*1e-3,max_step=.18)
    assert tail.success and min(tail.y[1])>0
    tf,pf,wf,N=tail.y[:,-1]
    return np.array([r0,n0,abs(w0),t,N-n0,tf,wf/R,1-cos(tf)])
def write(key,k):
    print(key,*['%.9g'%v for v in k])
if __name__=='__main__':
    write('H S trace C cold', [H,S,trace,C,D])
    for x in (0,pi/2,pi-.001,pi):write('angle g gprime',[x,*align(x)])
    paths=[]
    print('theta inward tangent slope cutoff Jsign | rmin Nmin speed_min theta_edge Nremain theta_f thetaDot_f/H0 coldPotential/chi')
    trials=[(z,m,0,1,trace) for z in [0.,pi/2,pi-.1,pi-.001] for m in [0.,1.]]
    trials.extend([(pi-.1,5,0,1,trace),(pi-.001,1,.1,1,trace),(-pi+.1,1,0,1,-trace),
                    (pi-.1,1,0,1,-trace),(pi-.1,1,0,nat,trace),(pi/2,0,0,nat,trace)])
    vv=[]
    for i,(z,m,t,d,j) in enumerate(trials):
        for cut in [False,True]:
            save=not cut and i in (1,3,5,7,8,9)
            v=run(z,m,t,d,cut,j,save=save); v2=run(z,m,t,d,cut,j,1e-10)
            vv.append(v2)
            write('',[z,m,t,d,int(cut),j/trace,*v2])
            assert np.max(abs(v-v2)/(1+abs(v2)))<2e-6
    assert np.max(abs(vv[10]-vv[20]*[1,1,1,-1,1,-1,-1,1]))<1e-7
    print('passes N',sum(abs(x[4]-32.9404)<.1 for x in vv),'both N and speed at turn within 2 percent of one',sum(abs(x[4]-32.9404)<.1 and abs(x[2]-1)<.02 for x in vv))
    np.savetxt('paths.csv',np.array(paths).reshape(-1,161).T,fmt='%.7g',delimiter=',')
