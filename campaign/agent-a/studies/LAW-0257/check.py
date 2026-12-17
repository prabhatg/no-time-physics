from flint import arb,ctx
from z3 import *
import numpy as np
from solve import X,Y
def ask(label,expected,*assume):
 s=Solver();s.add(*assume);got=s.check()
 print(label,got);assert got==expected
 if got==sat:print(s.model())
a,b,c,d,p,q,r,v=Reals('a b c d p q r v')
# Independent count enumeration over every binary rival on the 12-cycle
w=[Bool('w%d'%i) for i in range(12)]
def count(*lags):
 return Sum([If(And(*[w[(i+j)%12] for j in lags]),1,0) for i in range(12)])
pair=[count(0,i)==[4,1,1,1,1,1,2,1,1,1,1,1][i] for i in range(12)]
def images(S):
 return Or(*[And(*[w[i]==(((k+t*i)%12) in S) for i in range(12)]) for k in range(12) for t in [-1,1]])
ask('exhaust',unsat,*pair,Not(Or(images(X),images(Y))))
ask('tripleXY',unsat,Or(And(images(X),count(0,1,3)+count(0,2,3)!=0),And(images(Y),count(0,1,3)+count(0,2,3)!=1)))
ask('rival',sat,*pair,Not(images(X)))
ask('range',unsat,*pair,Or(*[count(i,i+1,i+2)>0 for i in [0]]))
# Any common answer from any shared pair observable, rounded numerical premise
ask('common',unsat,a<=-0.84777,b>=-0.82814,p-a<=0.0098,b-p<=0.0098)
ask('coarse',sat,a==-0.847772,b==-0.828136,p-a<=0.01,b-p<=0.01)
ask('trace',unsat,a>0,b<=-48*a/180,c>=0,d==2*b-4*c,3*p==-d,p<32*a/180)
ask('derivative',unsat,a>=0,a<=0.2,Or(6-210*a**4<0,a*(6-42*a**4)/4<a))
ask('overlap',unsat,a>=4.4,a<=4.6,b>=4.7,Or(a-b>0,a+b<9))
ask('radial',unsat,r>0,v*v<=r*r,a>=0,b>=-1,b<=1,p*r==-3*a*v*v+b*v,Or(p>1,p< -3*a*r-1))
ask('erase',sat,r>0,v==0,r+b==0,b*b<=1)
# Exact proper-marginal test: flip one unobserved bit of a parity word
for k in range(2,7):
 u=BitVec('u',k);j=BitVec('j',k);t=u^(1<<j)
 def odd(x):
  h=False
  for i in range(k):h=Xor(h,Extract(i,i,x)==1)
  return h
 ask('parity%d'%k,unsat,ULT(j,k),Or(odd(t)==odd(u),(u&~(1<<j))!=(t&~(1<<j))))
for prec in (128,192):
 ctx.prec=prec
 N=2048
 def bump(i):
  x=arb(i)/N
  return (1-1/(1-x*x)).exp()
 hi=sum(bump(i) for i in range(N))*2/N
 lo=hi-arb(2)/N
 b=arb(13)/1000
 assert hi<arb('1.21') and lo>arb('1.2')
 assert arb('.015')*(-arb(1)/8).exp()>b
 print('Arb',prec,'mass endpoints',lo.str(13),hi.str(13))
 print('lower bounds P N V',*(x.str(13) for x in [32*b**4/180,56*b**8/180,96*b**4/1800]))
 print('conditional upper in targets', (arb('.1')*3/4*5e6/arb('.4374643')).str(12))
def read(name):return np.loadtxt(name+'.log',skiprows=1)
h=read('held');m=h[(h[:,0]==80)&(h[:,3]==3)]
assert m[:6,4:6].max()<1e-4 and m[-1,4]>.001
c=read('cases')
assert np.all(c[:3,8]<0) and np.all(c[:3,9:12]>0) and np.all(c[3:6,12]>.0001)
z=read('windows')
def sample(l):return z[(z[:,0]==l)&(z[:,2]==5)]
for l in (10,20,40):
 u=sample(l);err=abs(u[:,6:12]-u[:,5,None]).max(0)
 print('errors',l,*['%.8g'%x for x in err])
 assert err[5]<1e-4 and err[1]>.001 and err[2]>.0001
 if l<40:print('max change', '%.9g'%max(abs(u[:,5]-sample(l*2)[:,5])))
print('seed scatter %.10g'%u[2:,5].std(ddof=1))
