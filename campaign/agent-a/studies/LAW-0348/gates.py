from z3 import *
from itertools import permutations
set_param("smt.random_seed",348)
count=[]
def check(name,expect,*cs,show=[]):
    s=Solver();s.set(timeout=15000);s.add(*cs)
    result=s.check()
    print(name,result)
    assert result==expect
    count.append(result)
    if result==sat:
        m=s.model()
        assert all(is_true(m.eval(q,model_completion=True)) for q in cs)
        print("checked",*[str(m.eval(q)) for q in show])
        return [m.eval(q) for q in show]
a,b,c,d,k,w,e,t,x,y=Reals("a b c d k w e t x y")
r,h,j=Ints("r h j")
check("two-leg-field",unsat,r>=2,h>=1,r<=2,2*h==h+2,Or(h!=2,r!=2))
check("three-real",sat,h==1,j==3,j*h==h+2,show=[h,j])
check("cone-parent",unsat,a>=0,b>=0,a+b<=x,a>x)
check("distinct-rays-shared",unsat,x>=0,y>=0,a<=x*y,(x-y)**2>x*x+y*y-2*a)
check("trace-padding",unsat,x>=0,y>=0,x>t,x+y<=t)
check("shared-clock-twin",sat,a>0,x>0,y>0,x*y==a,a==12,x!=y,show=[x,y])
check("matched-ruler",unsat,a>0,b>0,a*x==b,a*y==b,x!=y)
check("color-moments",sat,a>0,b>0,a+b==1,8*a*b==1,8*(a*b*b+b*a*a)==1,show=[8*a*b,32*a*a*b*b])
check("third-cumulant",unsat,8*a*b==1,32*a*a*b*b==1)
sign=[Or(q==-1,q==1) for q in [x,y,w]]
check("closed-sign",unsat,*sign,(x*y)*(y*w)*(w*x)!=1)
check("random-edge",sat,*sign,x*y*w==-1,show=[x,y,w])
check("unsigned-suppression",unsat,a>0,a*a*(1+a)<=a*a)
check("noise-floor",unsat,a>0,b>=a/64,4096*b*b<a*a)
check("singlet-improvement",sat,a==-1,b==Q(1,3),
    (1+3*a)**2==(1+3*b)**2,(1+3*a)*(1+3*b)<0,show=[a,b])
check("TT-trace-bound",unsat,t>=0,x==4*t/3+2*w,w>=0,3*x<4*t)
check("compact-variance",unsat,t>=0,w>=0,3*t-9*t/3+9*w<0)
check("negative-rival",sat,t==1,3*t-9*t/2<0,show=[t])
check("same-contact",unsat,x>=0,y>=0,x+y==0,x!=0)
check("BD-gain",unsat,r>=2,2*r-2*r*r>=0)
check("tower-of-ranks",sat,r==4,h==2,j==4,r*(r-1)*h+2*r==2*j*h*r/2,show=[r,h,j])
check("source-gap",unsat,k>0,t>0,t<1,k*t*t==0)
check("abelian-loop",unsat,(x+a-b)+(y+b-c)+(w+c-a)!=x+y+w)
# Enumerate all 8-rank orders as candidate witnesses for the optimizer.
def classify(p):
    n=len(p); hist=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if p[i]<p[j]:
                hist[sum(p[i]<p[k]<p[j] for k in range(i+1,j))]+=1
    return n-2*hist[0]+4*hist[1]-2*hist[2],sum(hist)
# Independent SMT representation of relations, interval counts and action.
n=8
def gate(p):
    S=IntVal(n)
    for i in range(n):
        for j in range(i+1,n):
            u=Sum([If(And(p[i]<p[l],p[l]<p[j]),1,0) for l in range(i+1,j)]+[IntVal(0)])
            S+=If(p[i]<p[j],If(u==0,-2,If(u==1,4,If(u==2,-2,0))),0)
    return S
order=[Int("p%d"%i) for i in range(n)]
rules=[Distinct(order)]+[And(i>=0,i<n) for i in order]
layer=[3,2,1,0,7,6,5,4]
test=[0,7,1,6,2,5,3,4]
print("2D controls",classify(layer),classify(test))
sol=check("better-than-control",sat,*rules,gate(order)<classify(test)[0],show=order)
assert classify([i.as_long() for i in sol])[0]<classify(test)[0]
scores=[classify(p) for p in permutations(range(n))]
low=min(a for a,_ in scores)
print("exhaustive",len(scores),"minimum",low,"multiplicity",sum(x==low for x,y in scores))
check("lower-than-min",unsat,*rules,gate(order)<low)
print("totals",count.count(unsat),"UNSAT",count.count(sat),"SAT")
