from z3 import Solver,Reals,Ints,Or,If,Sum,RealVal,sat,unsat
def check(tag,*args,expected=unsat):
    z=Solver();z.set(timeout=8000);z.add(*args);s=z.check()
    print(tag,s);assert s==expected
q,u,d,l,e,h=Ints("q u d l e h")
# all left chiral in sixths, fixed Higgs. One family.
base=[h==3,q+h+u==0,q-h+d==0,l-h+e==0,
      2*q+u+d==0,3*q+l==0,6*q+3*u+3*d+2*l+e==0]
check("hypercharges",*base,Or(q!=1,u!=-4,d!=2,l!=-3,e!=6))
check("cubic",*base,6*q**3+3*u**3+3*d**3+2*l**3+e**3!=0)
a,b=Ints("a b")
check("extra vectorlike",a+b==0,a**3+b**3!=0)
# input inventory masks, distinguish joint fits vs conditional settings
names="D U Q L N y align squark up down slepton eR wino gluino higgs higgsino bino vu vd w c1 c2 c3 c4 cutoff G f beta J vac".split()
flags=Ints(' '.join('included_'+i for i in names))
A,U,C,F=Ints("A U C F")
eqs=[x==1 for x in flags]+[A==Sum(flags)+2,U==2,C==2,F==C-1]
check("census feasible",*eqs,expected=sat)
check("inventory and fit ranks",*eqs,Or(A!=32,U!=2,C!=2,F!=1))
x,v,r,n=Reals("X v r n")
check("deceleration boundary",0<=x,x<1,v>=RealVal('1/2'),r==4,n==3*(1-x)/2+x*v*r/2,r*(3+n-r)<=0)
check("slower dilution evades",x==RealVal('.8'),v==0,n==3*(1-x)/2,n<1,expected=sat)
t,g,c,z=Reals("t g c z")
check("constant stress",t-c*g-(z-4*c)*g/4!=t-z*g/4)
check("mass alone",t>=173,g==0,t**4>19818*158,t*t*g*g==0,expected=sat)
check("conditional budget",t>=4160,c*4160**2>1,c*t**2<=1)
check("cubic cancels",t>0,t+4*c==0,expected=sat)
# fixed density. Spatial volumes = product of physical edges. Epoch duration T.
T,L,W,H=Reals("T L W H")
unit=[T>0,L>0,W>0,H>0,T*L*W*H==1]
check("duration twin",*unit,L==1,W==1,T==2,expected=sat)
check("length twin even fixing T",*unit,T==1,L==2,W==1,expected=sat)
check("separate spatial calibration",*unit,L*W*H==1,T!=1)
check("isotropic with time",*unit,T==1,L==W,W==H,L!=1)
# same expected N and fluctuation covariance with fixed metric volume
check("same law metric allowed",*unit,T==1,L==1,W==1,H==1,expected=sat)
