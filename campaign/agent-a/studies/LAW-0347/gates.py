from z3 import *
set_param("smt.random_seed",347)
x,y,u,v,w,t,r,a,b,c,d,e=Reals("x y u v w t r a b c d e")
results=[]
def run(name,expected,*eq):
    s=Solver()
    s.set(timeout=20000)
    s.add(*eq)
    q=s.check()
    print(name,q)
    assert q==expected
    results.append(q)
    if q==sat:
        m=s.model()
        assert all(is_true(m.eval(p,model_completion=True)) for p in eq)
        print("witness"," ".join(str(k)+"="+str(m[k]) for k in sorted(m,key=str)))
run("global-future",sat,x==1,y==2,r==3,r*x!=r*y)
run("two-branch-future",unsat,x==y,r*x!=r*y)
run("single-Hessian",unsat,a==b,b==0,a!=0)
for n in range(2,8):
    p=Reals(" ".join("p%d"%j for j in range(n)))
    q=Reals(" ".join("q%d"%j for j in range(n)))
    # A generic lower triangular matrix at all ports, same initial sources.
    # Output equality must survive ANY later source changes.
    terms=[]
    for i in range(n-1):
        row=[Real("r%d_%d"%(i,j)) if j<=i else 0 for j in range(n)]
        terms.append(And(*[p[j]==q[j] for j in range(i+1)],
                         Sum([row[j]*(p[j]-q[j]) for j in range(n)])!=0))
    run("future-%d"%n,unsat,Or(*terms))
run("earlier-state-redrawn",sat,r==1,x==0,y==1,r*x!=r*y)
run("bell",unsat,a>0,b>0,x>0,y>0,(a*x)*(b*y)!=(b*x)*(a*y))
run("spectator-dependent",sat,a==1,b==2,x==1,y==1,(a*x)*(b*y)!=(b*x)*(a*y+1))
eps=RealVal("0.000001")
run("first-spin",unsat,v==RealVal("0.02500765834"),x>=v-eps,y<=v+eps,3*y>=4*x)
run("same-TT-scalar-rival",sat,x==1,u==1,y*3==4*x+6*u,y>2*x)
run("TT-high",unsat,x>=0,x<=RealVal("-0.66005219")+eps)
run("unknown-residue",unsat,x==RealVal("1.17925186"),y==RealVal(".91364181"),y+2*eps>=x)
run("contact-interpolation",sat,a+b==0,a+2*b==1)
run("improvement",unsat,t>0,3*t*t-9*t*t/2>=0)
run("negative-weight-rival",sat,x==1,4*x+6*u==3*x,u<0)
run("isolated-line",unsat,a>0,r>1,r<4,4*(a+x)==r*(4*a+x),4*(a+y)==r*(4*a+y),x!=y)
run("strict-transfer",unsat,r>=1,r<=4,t>=1,t<=4,
    2*r*(r+2)*(7-t)**2-2*t*(t+2)*(7-r)*(7-t)
    -(126-2*(7-t)**2)*(r-t)*(7-r)<0)
run("casimir-six",unsat,x*3==10,y*3==4,x==2*y)
run("extra-three-minimal",unsat,x==1+3,x>RealVal("4.18879"))
run("extra-nonminimal",sat,1+1-6*x==RealVal("4.188790205"))
run("two-ways",sat,x==2,y==3,u==1,v==6,x*y==u*v,x+y!=u+v)
run("isolated-vacuum-shift",unsat,x!=y,x-y==0)
run("missing-pilot",unsat,x>=1,x==0)
run("order-clock",sat,x==12,y==12,u==12,v==144,x==y,u!=v)
print("totals",results.count(unsat),"UNSAT",results.count(sat),"SAT")
