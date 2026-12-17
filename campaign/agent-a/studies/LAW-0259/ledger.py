from bath import *
from flint import arb as A,ctx
from scipy.optimize import brentq
from math import pi
import z3 as z
def check(name,want,*args):
 q=z.Solver();q.add(*args);assert q.check()==want;print(name,want)
a,b,c,r,g,D,E,t=z.Reals('a b c r g D E t')
check('symmetric_dump',z.unsat,a>=0,b>=0,c>=0,a+b+c==1,3*c<=1,2*a<=1-c,3*(a+c)>2)
check('dark_floor',z.unsat,a>0,3*a<=2,g>=2.85,D*a>=g*(1-a),D<1.425)
check('cold_portal',z.sat,a>0,a<1,g==2.86,D*a==g*(1-a),D<.3)
check('mirror_stress',z.unsat,a==b,a>0,D*a==7*b,D<.3)
check('free_kinetic',z.sat,a>0,b>0,g>0,t>0,a*r==g,b*c==g,b==4*a,r==4*c)
check('threshold_derivative',z.unsat,t>0,r*(1+t)==3+t,z.Or(r<=1,r>=3))
check('axion_ratio',z.unsat,a>0,t>0,g>0,b*a==2*t,c*a==t,b!=2*c)
for ctx.prec in [128,224]:
 eta=A('9.906731731e-10');p=(3+eta)/(1+eta)
 fA=(A('2.435e18')*A('.938272')).sqrt()
 ga=A('9020.354857')**3/(32*A.pi()*fA**2)
 zeta=4*p**2*A('.08','.02')**2/(9*A.pi()**2)
 C=A(43)/7*(A('10.75')/A('106.75'))**(A(1)/3)
 D=A(2)*A(4)/7*(A(11)/4)**(A(4)/3)+A('3.044')
 def show(tag,*values):print(ctx.prec,tag,*(q.str(12) for q in values))
 show('p ga gg_over_ga',p,ga,zeta)
 show('freeCoeff floor mirrorCoeff mirrorRatioMax',C,C/2,D,(A('.3')/D)**(A(1)/4))
 assert C/2>A('1.425')
 for c in [0,1,5]:
  q=1+2*zeta+A(c*c)/2
  B=A(c*c)/2/q
  floor=C*(1-B)/(1+B)
  # dust to sudden decay, instantaneous visible reference
  rate=ga*q/A('5.714824549e-7')
  show('c'+str(c)+' direct rate floor shift_ifAllVisible',B,rate,floor,rate.log()/6)
  if c<=1:assert floor>A('1.42')
 show('necessary_c_min', (2*(1+2*zeta)*(C/A('.3')-1)/2).sqrt())
 show('sym_eta_shell', (A('1552498.707')/(4*A.pi()*fA))**2*4/eta)
os.chdir('eos');tr,_,E,_=bath();os.chdir('..')
def H(T):return sqrt(E(T)/3)/M
def S(T):return (4*E(T)-tr(E(T)))/(3*T)
def Y(T):return eps*tr(E(T))
def A1(t):return chi/(1+(t/.155)**8)
for copy in ['none','cold','hot']:
 def X(T):return A1(T)+{'none':0,'cold':chi,'hot':A1(T)}[copy]
 n=2 if copy=='hot' else 1
 def Hn(T):return sqrt(n)*H(T)
 T=brentq(lambda t:sqrt(X(t))/f-3*Hn(t),.1,1800)
 m=sqrt(X(0))/f;mi=sqrt(X(T))/f
 frac=.5*m*mi*f*f/(S(T)*.4374643e-9)
 print(copy,'T3H m0meV fraction_per_rad2 Oh2 Y/X_at_onset',*['%.10g'%x for x in [T,m*1e12,frac,.12*frac,n*Y(T)/X(T)]])
for T in [8,6,4,3,2,1,.155]:
 X=chi+A1(T)
 print('rotor T m/H Y/X budget_fraction_per_rad2 today',T,*['%.9g'%x for x in [sqrt(X)/f/H(T),Y(T)/X,.5*sqrt(2*chi*X)/(S(T)*.4374643e-9)]])
# Synthetic nuisance transfer. Shared per-sign prior grid. Asimov SM null.
def L(p,q):return np.exp(-.5*((p/.11)**2+(q/.016)**2))
for g in [0,1,100]:
 for A0 in [0,.001,.1]:
  l=[]
  for j in [1,2]:
   u=np.concatenate([np.loadtxt('patch%d_%d.dat'%(i,g))[:,j] for i in (274,275)])
   K=1-(np.cos(7*u)+np.cos(8*u))/2
   # same auxiliary distributions on both signs
   samples=[L(B+A0*K,I*A0*K) for B in [.02677,.062823] for I in [0,.2]]
   l.append(np.mean(samples))
  print('synthetic drag A Zplus Zminus BF',g,A0,*['%.9g'%x for x in [*l,l[0]/l[1]]])
