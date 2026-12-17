from math import sqrt,log,pi,exp
from scipy.integrate import solve_ivp
import numpy as np
from z3 import Solver,Reals,Or
def prove(name,conditions,result="unsat"):
    z=Solver()
    z.set(timeout=6000)
    z.add(*conditions)
    out=str(z.check())
    print(name,out)
    assert out==result
P,F,h,S,D=Reals("P F h S D")
small=[P>=0,1000*P<=1,F>=0,1000*F<=1,h>=0,1000*h<=1]
prove("modified comparison",small+[3*h/2+P/2+3*F/4>1/100.])
prove("source coefficient",small+[2+3*h+3*P/4+3*F/2>2*1.1*.99])
# compare residual ≤ P² (3h+1.5P+2.25F) to 2 R² (3h+3P+3F)
prove("residual coefficient",small+[3*h+1.5*P+2.25*F>2*.99*(3*h+3*P+3*F)])
# At h=2(S+P), LHS of positive Jordan constraint exceeds its right even at V=-P
probe=2*(S+P)
prove("constraint bound",[0<S,100000*S<=1,P>=0,P<=.001,F>=0,F<=S*S,
     .999*probe**2-probe*P<=S**2+(P+F)**2/4])
prove("residual budget",[0<S,100000*S<=1,P>=0,50*P<=S,F>=0,F<=S*S,0<=h,h<=probe,
     3*(h+P+F)>7*S])
# Pressure derivative can leave the permitted band while F stays bounded.
prove("trace rate rival",[P==.25,S==1,F==S-3*P,D==10,0<=F,F<=S,D>2*(4*S-F)],"sat")
prove("entropy dilution",[D>=1,S>0,S<.001,D==S],"unsat")
# upper and lower comparisons of the Friedmann constraint at 5 MeV
t=Reals("t")[0]
for x,sign in [(1.00036,1),(.99964,-1)]:
    prove("BBN Hubble "+str(x),[P>=-.0007,P<=.0007,F>=-.0007,F<=.0007,t>=-1e-12,t<=1e-12,
          sign*((1+t)*x*x+P*x-1-F*F/4)<=0])
def out(*q):
    print(' '.join(x if isinstance(x,str) else '%.10g'%x for x in q))
coefs=np.loadtxt('inputs.csv',delimiter=',',skiprows=1)
M=2.435e27
rho0=.12*3*M**2*(1e5/3.0856775814913673e22*6.582119569e-16)**2
s0=2*pi*pi/45*3.91*(.0002348)**3
out("today eV rho s yield",rho0,s0,rho0/s0)
for t in (1,.4,.25,.155,.005):
    if t>.1:
        a,b,c,d=np.polynomial.polynomial.polyval(log(t),coefs)
        gr=a/b
        gs=gr/(1+c/d)
    else:
        gr=gs=10.75
    rho=pi*pi/30*gr*(1e9*t)**4
    s=2*pi*pi/45*gs*(1e9*t)**3
    ratio=rho0/s0*s/rho
    out('T GeV, gR, gS, cold fraction, Qstar/S',t,gr,gs,ratio,2*sqrt(ratio))
    assert 2*sqrt(ratio)<.009
    for m in (3.8280426,4.3663323,5.43157422,20):
        S=sqrt(rho/3)/(M*m*.001)
        assert S<=1e-5
        eps=4.5*S/(2*sqrt(ratio))
        out('m meV, S, amplitude drift/target, density drift if matched, new-only fraction',m,S,eps,eps*(2+eps),eps**2)
        if t<=.4: assert eps<.01
out('entropy fractional shift',3.9301/3.91-1)
for r in [22.9253096,13.2813817,5.36432724,.00209641787]:
    out('ratio old, updated, dilution required',r,r*3.9301/3.91,r*3.9301/3.91*.02237/.12)
def test(w,y,v,step):
    S=1e-5
    def state(x):
        N,p,V=x
        r=S*S*exp(-3*(1+w)*N)
        F=(1-3*w)*r
        Y=p+F
        h=(sqrt(V*V+(1+Y)*(4*r+Y*Y))-V)/(2*(1+Y))
        return h,F
    def ode(_,x):
        N,p,V=x
        h,F=state(x)
        return h,V+3*(1+w)*h*F,-p-3*h*V
    def Q(x):
        N,p,V=x
        h,F=state(x)
        return exp(1.5*N)*sqrt(p*p+V*V+3*h*p*V-p**3/2-.75*F*p*p)
    sol=solve_ivp(ode,[0.,200.],[0.,y*S,v*S],method='DOP853',rtol=1e-12,atol=1e-26,max_step=step)
    assert sol.success
    delta=(Q(sol.y[:,-1])-Q(sol.y[:,0]))/(4.5*S*S)
    assert abs(delta)<=1
    return delta
for w,y,v in [(1/3,0.,0.),(.2,0.,0.),(.2,.002,.001),(0.,-.001,.003)]:
    a,b=[test(w,y,v,z) for z in (.2,.04)]
    out("control w,p/S,V/S,coarse,fine",w,y,v,a,b)
    assert abs(a-b)<1e-5
    if y==v==0: assert b==0 if w==1/3 else b>0
