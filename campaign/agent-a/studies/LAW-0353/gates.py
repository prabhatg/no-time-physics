"""Independent satisfiability and countermodel checks."""
from z3 import Ints,Reals,Solver,sat,unsat,Or,And,Sum
N=[0,0]
def check(name,want,*constraints):
    solver=Solver()
    solver.add(*constraints)
    result=solver.check()
    assert result==want,(name,result,solver)
    N[int(want==sat)]+=1
    print(str(result).upper(),name)
s,f,v=Ints("s f v")
positive=[s>=0,f>=0,v>=0]
for n,cost,s0,v0 in [(0,53,44,9),(3,57,46,11)]:
    eq=positive+[s+2*v==62+2*n+2*f,n-3+s+f-4*v>0]
    check(f"SM+{n} massless minimum",sat,*eq,s+f+v==cost)
    check(f"SM+{n} fewer",unsat,*eq,s+f+v<cost)
    check(f"SM+{n} tie",unsat,*eq,s+f+v==cost,Or(s!=s0,f!=0,v!=v0))
# Each new mass needs V=0, nonempty. Empty bin forbidden.
own=positive+[s+2*v==2*f,s+f+v>0,s+f-4*v>0]
check("positive balanced isolated group",sat,*own,s+f+v==3)
check("fewer than three",unsat,*own,s+f+v<3)
check("different minimum",unsat,*own,s+f+v==3,Or(s!=2,f!=1,v!=0))
check("conformal positive group",sat,*own,f-4*v>0,s==2,f==1,v==0)
check("bosons alone",unsat,*own,f==0)
check("vectors plus Weyl",unsat,*own,s==0)
# 3 sterile at distinct positive masses, independently balanced, only total C positive.
for n in [1,3]:
    groups=[Ints(f's{i} f{i} v{i}') for i in range(n+1)]
    eq=[x>=0 for g in groups for x in g]
    for i,(a,b,c) in enumerate(groups):
        eq.append(a+2*c-2*b==(62 if i==0 else 2*(3//n)))
    cost=Sum([sum(g) for g in groups])
    # C varies with unknown attenuation per nonzero mass: require nonnegative
    # each massive block, strictly positive massless contribution in worst case.
    a,b,c=groups[0]
    eq+=[a+b-4*c>3]+[a+b+3//n-4*c>=0 for a,b,c in groups[1:]]
    best=(59 if n==3 else 58)
    check(f"robust {n} positive thresholds minimum {best}",sat,*eq,cost==best)
    check(f"robust {n} fewer",unsat,*eq,cost<best)
c,h=Ints('chiral gauge')
eq=[c>=0,h==12,c-3*h>0]
check("12 vector multiplets conformal",sat,*eq,c==37)
check("36 chirals insufficient",unsat,*eq,c<37)
q,d,t,g,r,k,L=Reals("q d t g r k L")
check("trace-free scalar shift",unsat,(q-d*g)-(t-4*d)*g/4!=q-t*g/4)
check("conserved vacuum varies",unsat,d==3*(q+t),t==-q,d!=0)
check("pressure completion",sat,d==3*(q+t),d==1,q==1)
check("loop bound plus tiny physical density with independent integration term",sat,20*q>1,r==0,q+r!=0)
check("identify density and loop",unsat,20*q>1,r==0,q==r)
check("mark variance invariant both ways",unsat,d>0,2*d*q+d*d==0,-2*d*q+d*d==0)
check("remove mean before counting",sat,q==0,d==1,r>0)
check("zero mean typical at small sigma",unsat,685<=2000*d,10*d<=1)
check("nonzero mean permits small sigma",sat,685-1000*q<=2000*d,50*d==1,1000*q==685)
check("first cone rms below .1 if today within 2 sigma",unsat,685<=2000*d,d*95<=10)
check("unknown phase cancellation",sat,q>0,r+q==0)
check("gap lower",unsat,L>0,k>0,k*L<=2,L*L/4>1/(k*k))
check("two equalities bounded spread",unsat,r>=1,r<=2,11*r*r-28*r+11==0)
check("two equalities enlarged range",sat,r>2,11*r*r-28*r+11==0)
check("scalar shift spoils first moment",unsat,d>0,t+3*d==t)
print("totals",N[0],"UNSAT",N[1],"SAT")
