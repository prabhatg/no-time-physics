"""Exact passive rational response. Root in units of one angular frequency."""
import sympy as t
import z3 as z

Q,M=t.Rational,t.Matrix
H=[101,201,301]
h=Q(1,100)
d=Q(1,10**10)
z0=Q(1,4)
k=1+sum(h*h*i/(i-1) for i in H)
P=M([[1,d-1]])
v=M([1,1])
A=M([[h for i in H],[h/(i-z0) for i in H],[h/(i-1) for i in H]])
R=A.inv()*M([0,0,k*d])
r=R*v.T/2
B=r.T*t.diag(*H)*r
assert B[0,0]<1
print('k',k,'R',*[str(a) for a in R])
print('per axis hidden budget', float(B[0,0]))
print('bound',float(t.sqrt(3*h*h*(v.T*B*v)[0]/(101*100**2))),'offset',float(k*d))
print("sharpened bound",float(t.sqrt(3*h*h*(v.T*B*v)[0]/(101*100**2))*(1-z0)/(101-z0)))
I=t.eye(4)
L=I.copy()
L[1:,0]=M([-h]*3)
K=L.T*t.diag(k,*H)*L
e=M([1]+[i*h/(i-1) for i in H])
assert K*e==e
a=t.symbols('a')
print('squared spectrum polynomial',K.charpoly(a).as_expr().factor())
print('angular frequencies',*[format(float(t.sqrt(i)),'.10g') for i in sorted(t.nroots(K.charpoly(a).as_expr()))])

def predictions(sign,p):
    J=L.inv()*p.col_join(sign*r)
    g=K*J
    C=t.eye(2)+J.T*g
    def resp(x):
        y=(K-x*I).inv()*g
        mod=C-g.T*y
        den=k-x-sum(h*h*i*x/(i-x) for i in H)
        num=k*p+sign*sum((x*i*h*q/(i-x) for i,q in zip(H,R)),t.S(0))*v.T/2
        assert num/den==y[0,:]
        assert mod==t.eye(2)+k*p.T*p-sum((x*i/(i-x)*r[j,:].T*r[j,:] for j,i in enumerate(H)),t.zeros(2))-num.T*num/den
        return y[0,:],mod
    assert C==t.eye(2)+k*p.T*p+B
    assert resp(0)==(p,t.eye(2))
    b=((e.T*g*v)[0])**2/e.dot(e)
    assert b==(k*((p*v)[0]+sign*d))**2/e.dot(e)
    return (C,J.T*J,resp(0),resp(z0)),b,resp(3*z0)
for p in [P,M([[1,0]])]:
    cal1,b1,(y1,m1)=predictions(1,p)
    cal2,b2,(y2,m2)=predictions(-1,p)
    assert cal1==cal2 and b1>b2 and (y1-y2)*v!=t.zeros(1,1) and m1!=m2
    if p==P: assert b2==0
    print('trace ionic derivative',float((p*v)[0]),'strengths',float(b1),float(b2))
    print('held out x plus minus',float((y1*v)[0]),float((y2*v)[0]))
    print('held out modulus difference',float((v.T*(m1-m2)*v)[0]))
    print('fractional strength gap vs bright',float((b1-b2)/b1))

def q(num):
    return z.RealVal(str(num))
def check(name,clauses,want):
    solver=z.SolverFor('QF_LRA')
    solver.add(*clauses)
    result=solver.check()
    print(name,result)
    assert result==want
    if result==z.sat:
        assert all(solver.model().eval(b,model_completion=True).eq(z.BoolVal(True)) for b in clauses)
        assert all(solver.model().eval(x).as_fraction()==t.Rational(rj) for x,rj in zip(X,R))
X=z.Reals('x0 x1 x2')
base=[sum(q(c)*b for c,b in zip(row,X))==q(rhs) for row,rhs in zip(A.tolist(),(0,0,k*d))]
check('matched null',base,z.sat)
check('unique under sign convention',base+[z.Or(*[x!=q(y) for x,y in zip(X,R)])],z.unsat)
check('holdout cancellation',base+[sum(q(h/(i-3*z0))*b for i,b in zip(H,X))==0],z.unsat)
check('two hidden suffice',base+[z.Or(*[x==0 for x in X])],z.unsat)
check('zero hidden drive',base[:2]+[x==0 for x in X]+[sum(q(h/(i-1))*b for i,b in zip(H,X))!=0],z.unsat)
