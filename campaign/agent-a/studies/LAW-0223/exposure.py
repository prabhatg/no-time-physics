from pair import X,Q,W,prob,I,A,ctx
from z3 import Reals,And,SolverFor,unsat
ctx.prec=180
m,c,k,v,t=Reals('m c k v t')
s=SolverFor('QF_NRA')
# 6 unordered edges sharing a vertex per triple ordered by first vs second edge.
s.add(And(m>=2,v*m**2*(m-1)**2==4*(m*(m-1)*c*(1-c)/2+m*(m-1)*(m-2)*k),
          v*m*(m-1)!=2*c*(1-c)+4*(m-2)*k))
assert s.check()==unsat
print('ordered overlapping edge reduction unsat')
def covariance(d):
    h=(1-X*d/2)**4
    p=prob(h)/W(h)(1)
    f=X**2*W(h)/W(h)(1)
    g=(1-X)**2*W(h(1-X))(1-X)/W(h)(1)
    c=I(p*f)/3
    assert c==I(p*g)/3
    k=I(p*((f*f+g*g)/15+f*g/45))-c*c
    return c,k
assert covariance(Q(0))==(Q(1,10),Q(1,100))
def out(x):return x.str(9)
data={}
for i in range(2,10):
    d=Q(1,2**i)
    c,k=covariance(d)
    assert k>0
    for n in (1,2):
        r=1/(4*A.pi()*n)
        u=A(d)/(2*r)
        R=r**2*(1-(u.sin()/u)**2)/(1-d/2+d*d/12)
        multiplier=175/(4*R)
        z=multiplier*(Q(1,10)-c)
        data[i,n]=(c,k,multiplier,z)
        print('dyadic exponent,pulse, shared covariance, inferred/true',i,n,out(A(k)),out(z))
for p in (6,12,15,18,21):
    m=10**p
    rows=[]
    for i in range(2,10):
        err=[]
        for n in (1,2):
            c,k,mult,z=data[i,n]
            var=(2*c*(1-c)+4*(m-2)*k)/(m*(m-1))
            err.append(((z-1)**2+mult**2*A(var)).sqrt())
        assert err[0]<err[1] or err[1]<err[0]
        rows.append((max(err),i))
        print('log10 m,d, relative RMSE for both',p,2**(-i),*map(out,err))
    best,i=min(rows)
    assert all(best<val for val,j in rows if i!=j)
    print('best',p,2**(-i),out(best),best<A(1)/100)
