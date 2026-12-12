"""Fit both first returns by radial quadrature. Check by full propagation in proper time."""
from stiffen import *
def propagate(P,z,hard,inner):
    R,u,c,w,mi,mo,v=P
    segments=[(P,z),(transition(P,z,hard),None),(transition(P,z,hard),z),(P,R)] if inner else [(P,None),(P,R)]
    start=[R,v,0.,0.]
    history=[]
    for S,stop in segments:
        def rhs(t,y):
            r,g=y[:2]
            mu,omega=law(*S[:4],r)
            l=sqrt(g*g+f(r,mi));bta=sqrt(g*g+f(r,mo))
            acc=(4*omega*l*bta-(1+g*g-l*bta))/(2*r)
            clocks=[l/f(r,mi),bta/f(r,mo)]
            return [g,acc,*clocks[::-1 if inner else 1]]
        def hit(t,y):return y[1] if stop is None else y[0]-stop
        hit.terminal=True
        run=solve_ivp(rhs,[0,200],start,events=hit,rtol=4e-13,atol=1e-14,method='DOP853',max_step=.04,dense_output=True)
        if not len(run.t_events[0]):raise ValueError('trajectory')
        start=run.y[:,-1]
        t=np.linspace(0,run.t[-1],129)
        r,g,T,J=run.sol(t);mu,omega=law(*S[:4],r)
        jump=np.sqrt(g*g+f(r,mi))-np.sqrt(g*g+f(r,mo))-mu/r
        history.append(np.column_stack([r,g,T,J,mu,omega,jump]))
    return np.vstack(history)
def verify(e,co,hard,low,z,file=None):
    early,M1,mid,packet,I,O=init(e,low,co)
    A=propagate(I,z,hard,True);B=propagate(O,z,hard,False)
    if file is not None:
        for idx,data in enumerate([A,B]):
            for row in data:file.writerow([e,idx,*row])
    x,y=A[-1],B[-1]
    error=x[2]-y[2]-2*light(a,b,mid)
    ext=y[3]+2*light(a,b,early)*s(b,early)/s(b,M1)
    C=s(2,I[4])*x[3];Dtime=ext*s(D,M1)
    eR=packet/(sqrt(x[1]**2+f(a,mid))-x[1])
    eL=packet/(sqrt(y[1]**2+f(b,mid))-y[1])
    u=sqrt(x[4]**2+2*x[4]*eR);v=sqrt(y[4]**2-2*y[4]*eL)
    afterA=((x[4]+eR)*x[1]-eR*sqrt(x[1]**2+f(a,I[4])))/u
    afterB=((y[4]-eL)*y[1]+eL*sqrt(y[1]**2+f(b,M1)))/v
    H=np.vstack([A,B])
    reset=max(abs(u-A0),abs(v-B0),abs(afterA),abs(afterB),max(abs(H[:,6])))
    return [min(A[:,0]),max(B[:,0]),max(abs(H[:,5])),error,reset,C,Dtime,packet,packet/s(b,early)]
def run():
    paths=open('dual-paths.csv','w')
    trace=writer(paths,'e shell R v annulus other energy pressure_ratio residual')
    with open('dual.csv','w') as file:
        out=writer(file,'co high low interface perturb e Ri Ro dec mismatch reset_at_crossing C D packet incident independent')
        for co,hard,guess in [(.8,1.,[.17,2.703]),(.5,.6,[.223,2.785])]:
            targets=[trial(e,co) for e in [0,.02]]
            def residual(u):
                return [mismatch(t,u[0],u[1],hard) for t in targets]
            answer=root(residual,guess,options={'eps':1e-12,'xtol':1e-10})
            low,z=answer.x
            print('fit',co,hard,low,z,answer.fun)
            for diff in [0,-1e-4,1e-4]:
                for e in [0,.01,.02,.034]:
                    ref=mismatch(trial(e,co),low,z+diff,hard)
                    vals=verify(e,co,hard,low,z+diff,trace if co==.8 and diff==0 else None)
                    print(co,e,diff,*vals,'quadrature',ref)
                    out.writerow([co,hard,low,z,diff,e,*vals,ref])
    paths.close()
if __name__=='__main__':run()
