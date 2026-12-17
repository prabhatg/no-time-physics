from flow import *
import ctypes as ct,sys,csv
from scipy.integrate import DOP853
lib=ct.CDLL(sys.argv[1])
ptr=np.ctypeslib.ndpointer(float,flags='C_CONTIGUOUS')
lib.advance.argtypes=[ptr]*4+[ct.c_int,ptr,ct.c_double,ct.c_double]
lib.advance.restype=ct.c_double
A=np.ascontiguousarray(DOP853.A)
B=np.ascontiguousarray(DOP853.B)
trace,temp,energy,_=bath()
C=3*(M*5e-12)**2
knot=trace.x/C
coeff=np.ascontiguousarray(trace.c.T*[C*C,C,1,1/C])
def out(*v):print(*[str(a) if isinstance(a,str) else '%.11g'%a for a in v],flush=True)
def propagate(name,step):
    row=next(l.split() for l in open("plasma.log") if l.startswith("0.064 1e-16 0.2 0")) if name=='B' else open("fit.log").read().splitlines()[-1].split()[2:]
    assert float(row[8])<1e-20
    state=np.array(list(map(float,row[-3:])))
    x=3400
    for goal in [10,3,1.5,1]:
        stop=float(energy(goal))/C
        x+=lib.advance(A,B,knot,coeff,len(knot),state,step,stop)
        b,y,v=state
        assert .9999*stop<b<=stop
        F=float(trace(C*b))/C
        p=y-F
        h=hub(b,y,v)
        Q=sqrt(p*p+v*v+3*h*p*v-.5*p**3-.75*F*p*p)
        T=float(temp(C*b))
        s=C*(4*b-F)/(3*T)
        S=max(sqrt(b),Q)
        amp=Q*sqrt(C/(4*target*s))
        rel=4.5*S*S/Q
        out(name,step,T,x,b,y,v,Q,S,amp**2,rel)
    assert S<1e-5 and Q<=.009*S and rel<.025
    for T in [.4,.25,.155,.12,.05,.005]:
        rho=float(energy(T))
        st=(4*rho-float(trace(rho)))/(3*T)
        ratio=amp**2*target*st/rho
        out('transport',T,log(s/st)/3,ratio,ratio*(1-rel)**2,ratio*(1+rel)**2,sqrt(1+ratio))
    return amp**2
out('method step T mt b Y V Q S yield_ratio relative_amplitude_budget')
for name in ('B','fit'):
 a=propagate(name,.32)
 b=propagate(name,.22)
 out('relative numerical change',abs(a/b-1))
 assert abs(a/b-1)<.001
