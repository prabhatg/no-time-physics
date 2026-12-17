"""LAW-0158 physical reviewer. All queries are over exact integers/reals."""
from pathlib import Path
from fractions import Fraction as F
import csv, itertools
import z3 as z
print("Z3",z.get_version_string())
def check(name,expected,*tests):
    solver=z.Solver()
    solver.add(*tests)
    result=solver.check()
    print(name,result)
    assert result==expected

# Lift congruences to integer identities by arbitrary multiples of the order.
# A3=D3, A2=D2, detU=U, detD=D => 6r=2D3-3D2+U+D ?
# U+D = 4Q+3(H+K)-12r = A3 + 3(A2-A3) + 6r.
Q,r,H,K=z.Ints("Q r H K")
A3=4*Q-6*r
A2=4*Q+H+K-10*r
U=2*Q+3*H-6*r
D=2*Q+3*K-6*r
check("all cyclic orders anomaly identity",z.unsat,6*r!=2*A3-3*A2+U+D)
a,b,x,y,m=z.Ints("a b x y m")
check("quartic charge identity",z.unsat,
      a+b+x+y-m-2*r != (a+H+x-2*r)+(b+K+y-2*r)-(H+K+m-2*r))
for n,q,h in [(3,0,2),(4,1,0)]:
    assert (2*q+h-2)%n==0 and (4*q-2)%n!=0
    matter=[(6,1,1),(3,-4,-1),(3,2,-1),(2,-3,-3),(1,6,3),(1,0,3)]
    states=[(s,Y,X,q-1) for s,Y,X in matter]*3+[(2,3,0,h-1),(2,-3,0,h-1)]
    # Include two pairs T_i, Tbar_i. R charges  h and 2-h, respectively by pair.
    states+=[(3,-2*sign,-2*sign,f) for sign in (1,-1) for f in (h-1,1-h)]
    anomalies=[12*(q-1)+6,12*(q-1)+4+2*(h-1)]
    anomalies += [sum(s*Y**i*X**(2-i)*f for s,Y,X,f in states) for i in (2,1,0)]
    gravity=-21+13+sum(s*f for s,Y,X,f in states)
    print(n,"A3,A2,Y^2,YX,X^2",anomalies, "mod n",[a%n for a in anomalies],"grav",gravity)
    assert [a%n for a in anomalies]==([0]*5 if n==3 else [2,2,0,0,0])
    assert gravity==(-52 if n==3 else -12)
    # Bare source and mass permission
    assert (2*q+2-h-2)%n!=0 and (2*h-2)%n!=0 and (2*(2-h)-2)%n!=0

def permissions(label,vevs,expected):
    k=[z.Int("k%d"%i) for i in range(len(vevs))]
    for (operator,B,R),ok in zip([("quartic",0,0),("mu",0,0),("M22",0,4),("LH",-1,1),("NN",2,2)],expected,strict=True):
        check(label+" "+operator,z.sat if ok else z.unsat,
            *(j>=0 for j in k),B+sum(j*s for j,(s,t) in zip(k,vevs))==0,
            (R+sum(j*t for j,(s,t) in zip(k,vevs))-2)%4==0)
permissions("neutral",[(0,0)],[0,0,0,0,0])
permissions("even",[(2,0),(-2,0)],[0,0,0,0,1])
permissions("even+spurion",[(2,0),(-2,0),(0,2)],[1,1,1,0,1])
permissions("one N",[(1,1)],[0,0,0,1,0])
permissions("N and conjugate R1",[(1,1),(-1,1)],[1,1,1,1,1])
p,t,s=z.Reals("p t s")
check("positive N-only D-flat",z.unsat,p>0,p==0)
check("even pair F,D",z.sat,p==1,t==1,s==0,p*t==1,s*p==0,s*t==0,2*p*p-2*t*t==0)
for M,goal in [([0,2,3,0],0),([F(-8,5),F(6,5),F(9,5),F(12,5)],F(-2,5))]:
    a,b,c,d=M
    det=a*d-b*c
    trace=sum(x*x for x in M)
    inv=F(d,det)
    print("trace/det/inverse11",trace,det,inv)
    assert (trace,det,inv)==(13,-6,goal)

# Exact lower & upper brackets on the smallest singular value in polynomial bases.
Y=[[None]*3 for _ in range(3)]
with Path(__file__).with_name("LN.csv").open() as f:
    for label,i,j,a,b in csv.reader(f):
        assert label=="LN" and F(b)==0
        Y[int(i)][int(j)]=F(a)
def det(M):
    (a,b,c),(d,e,f),(g,h,i)=M
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
print("det(Y_LN)",det(Y))
assert det(Y)!=0
def below(t):
    M=[[sum(y[i]*y[j] for y in Y)-int(i==j)*t*t for j in range(3)] for i in range(3)]
    return M[0][0]>0 and M[0][0]*M[1][1]-M[0][1]**2>0 and det(M)>0
lo,hi=0,10**7
assert below(F(lo,10**6)) and not below(F(hi,10**6))
while hi-lo>1:
    mid=(hi+lo)//2
    if below(F(mid,10**6)): lo=mid
    else: hi=mid
print("sigma_min times 10^6 in",lo,hi)
# One-state decoupling benchmark, x=|epsilon|/mu, vL=0.
cut=F(45,100)*F(1,10**9)
M=1000
g=F(65,100)
vd=25
zmax=4*cut*(M+cut)/(g*vd)**2
x2=zmax/(1-zmax)
print("sup |epsilon|/mu %.8g and epsilon in GeV for mu=1000 %.8g"%
      (float(x2)**0.5,1000*float(x2)**0.5))
print("sup |c| times |n| GeV %.8g"%(1000*float(x2)**0.5*10**6/lo))
