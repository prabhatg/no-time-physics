from flint import ctx,arb as A
from z3 import Reals,Solver
from flow import bath
import numpy as np
def query(name,*args,sat=False):
    z=Solver()
    z.set(timeout=10000)
    z.add(*args)
    ok=str(z.check())
    print(name,ok)
    assert ok==('sat' if sat else 'unsat')
    if sat:print(z.model())
D,E,W,X,Y,Z,B,U,K,H,T,g,w=Reals('D E W X Y Z B U K H T g w')
query('capacity',D>0,W>=0,D>=40*W,79*X<=.4*W,7900*X>D)
query('segment',D>0,X>=-D/7900,Y<=D/7900,Z<=(Y-X)/5,19750*Z>D)
query('entropy requirement',D>0,100*Z>=13*D,19750*Z<=2567*D)
query('charge null heat',D==1,E==0,X==D-E,Y==-D-E,X+Y==0,D*(X-Y)>0,sat=True)
query('bias split',((1+E)*(D-w)**2+(1-E)*(-D-w)**2)!=2*((1-E*E)*D*D+(E*D-w)**2))
query('intrinsic noise',U>=0,K>=0,U+K==1,E==U-K,(1-E*E)!=4*U*K)
# If the bath is already cold, Γdiff≤1e−6 T⁴ and heating
# ≤Γdiff δ²/2. H in GeV. With this cap it cannot cross upward.
query('cold barrier',T>0,T<=1e-7,H>=1e-15,g<=1e-6,D>=3.5,g*.01*T/2>2*D*H)
query('late proxy',B>=1.529,B<=1.531,U>=.982,U<=1.018,B*U*U<1.47)
query('paired DC fraction',E>=-.01,E<=.01,1-E*E<.9999)
for prec in (128,192):
    ctx.prec=prec
    k=A('0.0335')**5*21
    R=A(100)/19750
    power=A('0.5')*k*A('.01')*A('1e-7')/(4*A('3.5')*A('1e-15'))
    assert k<A('1e-6') and power<A('.04') and R<A('.005064')
    print(prec,'k upper, max fraction in 100 segments, power cap',k,R,power)
    # Conditional endpoint box from late.py
    drift=A('4.5')*A('2.24e-7')**2/A('1.325e-11')
    assert drift<A('.018')
    print('amplitude drift at 1 GeV',drift)
    # Opposite-weights imperfect cancellation in a static freeze at 170 GeV.
    y0=3*(A(4)/79)*A('1.27501e-5')/(2*A.pi()**2*A('104')/45)
    imbalance=A('8.7e-11')/y0
    print('Y per asymmetry, required imbalance and fractional heat cost',y0,imbalance,imbalance**2)
# Enclose the actual binary64 trace spline on every segment below 1.01 GeV.
# Convert power coefficients to Bernstein controls in t=(rho-left)/width.
trace,_,energy,_=bath()
def exact(x):
    n,d=float(x).as_integer_ratio()
    return A(n)/d
for i in range(np.searchsorted(trace.x,energy(1.01))):
    x,y=map(exact,trace.x[i:i+2])
    D=y-x
    a,b,c,d=map(exact,trace.c[:,i])
    fp=[c,c+b*D,c+2*b*D+3*a*D*D]
    controls=[d,d+c*D/3,d+(2*c+b*D)*D/3,d+D*(c+D*(b+D*a))]
    # Roundoff at the exactly radiation tail may violate positivity. Bound absolute value.
    assert all(abs(v)<x for v in controls)
    assert all(-2<v<1 for v in fp)
print('certified |F|<b and -2<dF/db<1 for',i+1,'cold spline segments')
# Broken phase vacuum checks, independent of thermal-screening dynamics.
te=A('1500')**4
a,b=A('.65'),A('.36')
mw,mz=A('80.37'),A('91.19')
q=(te*A('2.0001')).sqrt()/250000
neutral=16*A.pi()**2*mz/(a*a+b*b)
charged=16*A.pi()**2*mw/(a*a)
visible=(a*b)**2/(a*a+b*b)/(8*A.pi()**2)/1000000
cast=A('5.8e-11')
assert q<13 and neutral>26000 and charged>29000
print('GeV bias cap, neutral, charged thresholds',q,neutral,charged)
print('W-only visible coupling, CAST ratio, f lower',visible,visible/cast,visible*1000000/cast)
H0=A(1500)**2/(A(3).sqrt()*A('2.435e18'))
for fac in (10,50,100):
    gain=cast**2*te/(3*H0*fac*130)
    print('conditional conductivity/T and ln-amplitude gain cap',fac,gain)
D=Reals('D')[0]
query('neutral determinant',K>0,B>=90,U<=1,U>=-1,K*K*(D*D+B*B-U*U)<=0)
query('resistive maximum',4*(K*D-K*K)>D*D)
query('negative photon eigenvalue',K>0,D==1,K==.5,K*K-D*K<0,sat=True)
