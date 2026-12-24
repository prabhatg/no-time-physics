"""Independent Boolean and real-arithmetic checks. Each query asserts its status."""
from z3 import And,Or,Not,Xor,If,Real,Bools,Solver,Sum,sat,unsat
from itertools import product
from collections import Counter
from causal import U,flag
status=Counter()
def check(tag,want,*clauses):
    s=Solver()
    s.add(*clauses)
    ans=s.check()
    assert ans==want,(tag,ans)
    print(tag,ans)
    status[str(ans)]+=1
L=range(3)
def sym(u):
    return [And(Not(u[(i+1)%3]),u[(i+2)%3]) for i in L]
f=Bools('f00 f01 f10 f11')
ax=[Sum([If(f[2*u[(i+1)%3]+u[(i+2)%3]],1,0) for i in L])==int(len(set(u))>1) for u in U]
check('mixed_boundary',sat,*ax)
check('unique_up_to_reversal',unsat,*ax,Or(f[0],f[3],f[1]==f[2]))
x=Bools('x y z')
y=Bools('u v w')
check('two_fixed_points',unsat,Or(*[x[i]!=y[i] for i in L]),
      *[Or(sym(x)[i]!=sym(y)[i],x[i]==y[i]) for i in L])
# Perfect normalization by exhausting all local response functions symbolically.
op=[Bools('p%d q%d'%(i,i)) for i in L]
pts=[And(*[op[i][flag(*u)[i]]==bool(u[i]) for i in L]) for u in U]
check('no_fixed_point',unsat,Not(Or(*pts)))
a,b=Bools('a b')
check('feedback',unsat,a==Not(b),b==a)
check('positive_feedback_0',sat,a==b,b==a,Not(a))
check('positive_feedback_1',sat,a==b,b==a,a)
# A is first. Later order is a function of its input. Last always knows target.
P=[Bools('A0 A1'),Bools('B00 B01 B10 B11'),Bools('C00 C01 C10 C11')]
D=Bools('order0 order1')
wins=[]
for u in U:
    i,j,k=u
    r,s,t=map(bool,flag(*u))
    wins.append(If(And(P[0][i]==r,If(D[i],P[1][2*i+j]==s,P[2][2*i+k]==t)),1,0))
check('adaptive_excess',unsat,Sum(wins)>6)
check('adaptive_attains',sat,Sum(wins)==6)
check('fixed_excess',unsat,D[0]==D[1],Sum(wins)>5)
check('fixed_attains',sat,D[0]==D[1],Sum(wins)==5)
check('three_excess',unsat,wins[1]+wins[2]+wins[4]>2)
v,w,g,d=[Real(n) for n in 'vwgd']
score=(1+3*v)/4
vis=[v>=0,v<=1,w>=0,w<=1]
loop=[g>=0,(1-v)/2+(1-w)/2-2*g==1/2]
check('lock_violation',sat,*vis,score>3/4)
check('strong_both',unsat,*vis,*loop,v==w,3*score>2)
check('strong_edge',sat,*vis,*loop,2*v==1,v==w)
check('product_both',unsat,*vis,*loop,4*g==(1-v)*(1-w),v>0,w>0)
reg=[9*v<=5+20*d/3,8*v<=5,d>=0]
check('weak_win',sat,*vis,*reg,3*score>2)
check('weak_lock',unsat,*vis,*reg,score>3/4)
check('local_win',unsat,*vis,*reg,d==0,3*score>2)
check('drift_floor',unsat,*vis,*reg,8*v==5,32*d<3)
check('drift_attains',sat,*vis,*reg,8*v==5,32*d==3)
print('totals',status['unsat'],'unsat',status['sat'],'sat')
