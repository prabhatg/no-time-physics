"""Exact mode equations plus a separate boundary-value check. All phases in cycles."""
from itertools import product
import csv
import sympy as s
import mpmath as mp
mp.mp.dps=50
Q=s.Rational
x,h,r,n=s.symbols("x h r n",real=True,positive=True)
# normalized optical interval [0,1]. Verify the differential operators by substitution
for p in [1,-1,0]:
    profile=s.exp(p*h*x)*s.sin(n*s.pi*x)
    weight=s.exp(-2*p*h*x)
    omega2=(n*s.pi)**2+(p*h)**2
    assert s.simplify((weight*profile.diff(x)).diff(x)+weight*omega2*profile)==0
    assert profile.subs(x,0)==0 and s.trigsimp(profile.subs({x:1,n:2}))==0
# sine-Gordon breather at arbitrary amplitude parameter, written as q=4 atan y.
# c=sech(kz), v=sin(omega tau), k^2+omega^2=m^2.
c,v,k,w=s.symbols('c v k w',positive=True)
y=k*c*v/w
ytt=-w*w*y
yzz=k*k*(1-2*c*c)*y
yt2=k*k*c*c*(1-v*v)
yz2=k*k*(1-c*c)*y*y
assert s.factor((1+y*y)*(ytt-yzz)-2*y*(yt2-yz2)+(k*k+w*w)*y*(1-y*y))==0
print("exact breather equation and three optical Sturm-Liouville residuals zero")
cycles=1056
h0=130*mp.pi/4224
def record(start,end):
    # No timestamps. Counter differences with residual phase at each endpoint.
    return (int(mp.floor(end))-int(mp.floor(start)))+(mp.frac(end)-mp.frac(start))
def scientific(v):return mp.nstr(v,16)
with open('uniform.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow('u wall pinning law mode scalar over_y over_z split_z_y excess_y excess_z'.split())
    for frac,wall,pin,law,mode in product(['0','0.01','0.5625','1'],['optical','coordinate'],['matched','fixed'],['BI','quartic'],[1,2]):
        u=mp.mpf(frac);D=1+u
        # independent evaluation from constitutive coefficients, optical length vacuum pi/omega
        rod=1/mp.sqrt(D) if wall=='optical' else 1
        S=D**(-mp.mpf('.5'))
        SS=D**(-mp.mpf('1.5'))
        PP=S+(mp.mpf('.75') if law=='quartic' else 0)
        rates=[mp.sqrt((S-u*SS)/S)/rod,mp.sqrt(S/(S+u*PP))/rod]
        m2=(mp.sqrt(D) if pin=='matched' else 1)/mp.sqrt(D)
        # fixed internal omega/m=4/5, k/m=3/5, mu=5/4 in calibrated units
        scalar=mp.sqrt(m2)
        a,b=[j/scalar for j in rates]
        assert abs(a-1/(rod*mp.sqrt(D)*scalar))<1e-40
        pred=1 if law=='BI' else 1/mp.sqrt(1+3*u/(4*mp.sqrt(D)))
        assert abs(b/a-pred)<1e-40
        if frac=='0':assert a==b==1
        row=[scalar,a,b,b/a,cycles*mode*(a-1),cycles*mode*(b-1)]
        tab.writerow([frac,wall,pin,law,mode,*map(scientific,row)])
        if wall=='optical' and pin=='matched' and law=='quartic' and mode==1:
            print('u',frac,'parallel/perpendicular',scientific(b/a),'z drift',scientific(row[-1]))
# A transfer matrix exponential on the original weighted mode equation checks its roots.
with open('gradient.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow('h mode polarization length ratio excess_cycles boundary_residual'.split())
    tested=0
    for H,mode,pol in product([-h0,mp.mpf(0),h0],[1,2],['y','z']):
        a=H if pol=='y' else mp.mpf(0)
        def terminal(z):
            return mp.expm(mp.matrix([[0,1],[-z*z,2*a]]))[0,1]
        freq=mp.findroot(terminal,(mp.pi*(mode-.1),mp.pi*(mode+.1)),tol=mp.mpf('1e-43'))
        assert abs(freq**2-(mode*mp.pi)**2-a*a)<1e-39
        assert abs(terminal(freq))<1e-40
        ratio=freq/(mode*mp.pi)
        drift=cycles*mode*(ratio-1)
        length=mp.mpf(4)/5*(1 if H==0 else -mp.expm1(-H)/H)
        tab.writerow([*map(scientific,[H]),mode,pol,*map(scientific,[length,ratio,drift,abs(terminal(freq))])])
        if a:
            assert abs(drift-(.5 if mode==1 else .25)) < .0001
        else: assert abs(drift)<1e-40
        for phase,error,scale in product([mp.mpf(0),mp.mpf('.125'),mp.mpf('.875')],[-1,0,1],[1,2,7]):
            # time-coordinate change tau = t + (scale-1)t^3 on t>=0
            end=mp.findroot(lambda t:t+(scale-1)*t**3-2*cycles,2*cycles if scale==1 else 10)
            tau=end+(scale-1)*end**3
            result=record(phase,phase+freq*tau/(2*mp.pi)+mp.mpf(error)/32)-cycles*mode
            assert abs(result-drift)<=mp.mpf(1)/32+mp.mpf('1e-40')
            tested+=1
        if H>0:print(pol,mode,'drift',scientific(drift))
print("bounded readout checks",tested)
# Failure accounting on named deterministic preparations, no empirical probabilities
def classify(start,ready,revoked,certified,reported,delta):
    if not start or not ready:return 'failed'
    if revoked:return 'revoked'
    if not certified:return 'unresolved'
    if not reported:return 'missing'
    return 'hit' if abs(delta-Q(1,2))<=Q(1,32) else 'error'
with open('attempts.csv','w') as f:
    tab=csv.writer(f,lineterminator='\n')
    tab.writerow('case start ready veto completion record excess forecast_result'.split())
    for name,flags,value in [('nominal','11011',Q(1,2)),('reverse','11011',Q(1,2)),
       ('guard','11011',Q(15,32)),('no_start','00000',0),('overlap','10000',0),
       ('flagged_loss','11111',0),('silence','11000',0),('broken_record','11010',0),
       ('hidden_loss','11011',-Q(1,2)),('flat_instead','11011',0)]:
        bits=list(map(int,flags))
        tab.writerow([name,*bits,value,classify(*bits,value)])
