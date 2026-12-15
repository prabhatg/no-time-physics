"""Polynomial checks for the internal LAW-0170 audit. No random optimizer."""
import sympy as s
import z3 as z

nq=0
def ask(label,*constraints,sat=False):
    global nq
    solver=z.SolverFor('QF_NRA')
    solver.add(*constraints)
    ans=solver.check()
    assert ans==(z.sat if sat else z.unsat),(label,ans)
    print(label,ans)
    nq+=1

n,r,v,a,b,c,x,y,w=z.Reals('n r v a b c x y w')
ask('normalized exchangeable upper',n>=2,r<=1,v==n+n*(n-1)*r,v>n*n)
ask('nonnegative lower',n>=2,r>=0,v==n+n*(n-1)*r,v<n)
ask('negative control',n==5,5*r==-1,v==n+n*(n-1)*r,v==1,1+(n-1)*r>=0,1-r>=0,sat=True)
ask('three pieces power 3/2 impossible',x*x==8,x>=0,y*y==27,y>=0,y==3*x-3)
ask('quadratic grouping',(a*(x+y)+b*(x+y)**2)-(a*x+b*x*x)-(a*y+b*y*y)!=2*b*x*y)
ask('finite compensated field',n>1,a>0,n*b==-a,v==a*n+b*n*n,v!=0)
ask('independent refinement',a>=0,b>=0,x>0,y>0,b*x*y==0,b!=0)
ask('no relative motion in coherent limit',x>0,y>0,
    x*x*y*y*v==y*y*(b*x*x)+x*x*(b*y*y)-2*x*y*(b*x*y),v!=0)
# Explicit contiguous gradient and non-contiguous test
A=s.zeros(8,9)
for i in range(8):
    A[i,i]=-1
    A[i,i+1]=1
G=A*A.T/2
for i in range(8):
    for j in range(i+1,9):
        assert sum(G[i:j,i:j])==1
assert G[0,0]+G[2,2]+2*G[0,2]==2
print('8-site gradient, all 36 connected block variances 1, separated pair 2')
# Entrainment derivative and scalar recoil
Y,E,S,H=s.symbols('Y E S H',real=True)
f=1+E*Y**4
B=f-Y*s.diff(f,Y)
W=s.diff(f,Y,2)
D=B-W*(S+Y**2)
assert s.expand(s.diff(B,Y)+Y*W)==0
assert s.cancel(B*W*H/D-W*(H+W*H*(S+Y**2)/D))==0
print('B, D',s.expand(B),s.expand(D))
ask('source plus recoil',a== -y*w,b==w*(x+y*v),a*v+b!=w*x)
ask('orthogonal projector',x+y*v!=0,x==y,v==-1)
ask('weak branch',n>=1,5*n<=13,r>=0,10000*r<=1,1-15*r*n**4<=0)
# Fit a combination of connection and antisymmetric gauge terms to normal acceleration.
g=[s.Rational(1),s.Rational(5,4),s.Rational(5,3),s.Rational(13,5)]
F=s.Matrix([[1,t,t**2] for t in g])
tgt=s.Matrix([t**4 for t in g])
coef=F[:3,:].inv()*tgt[:3,:]
res=tgt-F*coef
assert res[:3]==[0,0,0] and res[3]!=0
print('gamma, speed, response / (12 eps), prediction, excess')
for t,k,m in zip(g,tgt,res):
    print(t,s.sqrt(1-t**(-2)),k,k-m,m)
print('fit coefficients',list(coef))
def asZ(q):return z.RealVal(str(q))
eq=[a+b*asZ(t)+c*asZ(t*t)==asZ(t**4) for t in g]
ask('three-point fit',*eq[:3],sat=True)
ask('four-point fit',*eq)
ask('control',r==0,y*(1-15*r*x**4)==12*r*x**4,y!=0)
print('Z3 checks',nq)
