from math import pi,log,sqrt,exp
from scipy.integrate import quad
from flint import arb as A,ctx
import z3
ctx.prec=240
print('log10R, lower/logR, asymptote, constructive cap/logR')
for j in [2,4,8,16,32]:
 R=A(10)**j
 L=R.log()
 b=A('.1')/(1+L)
 u=(2*b/R).sqrt()
 low=(((R+1)/2).log()-A('.1')*L)**2*3/(8*A.pi()*L)
 high=(A('.9')+b)**2*3/(4*A.pi())*(-u.log()+A('.5'))
 target=A('.9')**2*3/(8*A.pi())
 assert low<high
 print(j,*(x.str(10) for x in [low/L,target,high/L]))
print('time cut, valence, ratio to quadratic')
for T in [2,4,8,16,32]:
 a=sqrt(pi/24)
 def integrand(u):
    if u==0:return T*T
    v=sqrt(u/a)
    return exp(-u*u)*(T*sqrt(max(0,T*T-v*v))-v*v*__import__('math').acosh(max(1,T/v)))
 M=pi/a*quad(integrand,0,min(10,a*T*T),epsabs=1e-10,epsrel=1e-11)[0]
 print(T,'%.6f'%M,'%.7f'%(M/(pi*sqrt(6)*T*T)))
# Hidden veto, retaining number accepted and triple positives only
p=z3.Q(641308975,2147483647)
q=z3.Q((641308975**2+1)//2,2147483647**2)
loss,j=z3.Reals('loss joint')
for v,r in [(1,z3.unsat),(2,z3.sat)]:
 s=z3.Solver()
 s.add(loss==z3.Q(v,100),j>=0,j<=1-loss,j<=p**3,j>=q-loss)
 assert s.check()==r
 print('common delivered triple mass at loss percent',v,r)
m=A(641308975)/2147483647
dif=A((641308975**2+1)//2)/2147483647**2-m**3-A('.01')
N=130000
print('remaining gap, one-sided tail at N',dif.str(10),N,(-N*dif**2/2).exp().str(8))
assert (-N*dif**2/2).exp()<A('.05')
k=A(20).log()/(-(1-A('1e-6')).log())
print('ideal trials for >=95% chance one hit at ceiling',k.str(15))
assert 2995730<k<2995731
p=A('9.3460276204e-7','1.40e-19')
print('side 25 trials', (A(20).log()/(-(1-p).log())).str(12))
print('photon contribution to two-frequency limit',(1/(48*A(2).log())).str(10))
import csv
with open('records/panel.csv') as fp:panel=list(csv.DictReader(fp))
def chord(g):
 xs=[int(r['N']) for r in panel if r['class']==g]
 assert len(xs)==128
 return (sum(xs)/len(xs))**.25
a,b,x,y=map(chord,('A','B','AB','BA'))
s=(a+b)/2
off=(x*x-y*y)/(4*s)
print('clock / A, arm / mean station, targets', *('%.8f'%v for v in [chord('clock')/a,sqrt(s*s+off**2-(x*x+y*y)/2)/s,2**-.5,7/11]))
