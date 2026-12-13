"""Independent rational audit, no import of the floating point graph."""
import sympy as s
import csv
from sympy.polys.matrices import DomainMatrix

def exact(n,d):
    mid=1<<n
    states=[(m,i) for m in range(2) for i in range(mid*mid)
            if i.bit_count()==n and (m or (i>>n).bit_count()<=1)]
    ports=[0,states.index((1,mid-1)),len(states)-1]
    # 5(E-H), independently via bit differences, all pairs.
    A=s.eye(len(states))*3
    for j,(m,u) in enumerate(states):
        for i,(l,v) in enumerate(states[:j]):
            if l!=m:
                if u==v and (u>>n).bit_count()==1:
                    A[i,j]=A[j,i]=5*(d if u&mid else 1)
            elif u^v in [3<<k for k in range(2*n-1)]:
                A[i,j]=A[j,i]=5
    M=DomainMatrix.from_Matrix(A)
    B=DomainMatrix.from_Matrix(5*s.eye(len(states))[:,ports])
    num,den=M.solve_den(B)
    G=num.to_Matrix()[ports,:]/int(den)
    assert G==G.T
    # S=(i v G)(I+zG)^-1-I. Since z+z*=-E and zz*=1,
    # Re and Im/sqrt(91) are rational functions of G.
    I=s.eye(3)
    K=G*(I-s.Rational(3,5)*G+G*G).inv()
    R=s.Rational(91,50)*K*G-I
    Y=K*(I-s.Rational(3,10)*G)/5
    assert R*R+91*Y*Y==I and R*Y==Y*R
    p=[R[i,0]**2+91*Y[i,0]**2 for i in range(3)]
    assert sum(p)==1
    return p

# Recover ideal single-site leakage via integrated pre-issue density.
# State labels 01,02,03,12,13. Endpoint-dark (03-12)/sqrt(2).
H=s.zeros(5)
for a,b in [(0,1),(1,2),(1,3),(2,4),(3,4)]:H[a,b]=H[b,a]=-1
P=s.diag(0,1,1,1,1)
L=-s.I*H-P/2
K=s.kronecker_product(L,s.eye(5))+s.kronecker_product(s.eye(5),L.conjugate())
Y=(-K.inv()[:,0]).reshape(5,5)
assert L*Y+Y*L.adjoint()==-s.diag(1,0,0,0,0)
assert (Y[2,2]+Y[3,3])/2==s.Rational(76,873)
assert Y[2,2]==Y[2,3]==Y[3,3]
print('ideal dephased dark weight',Y[2,2])
with open('flux.csv') as f:rows=list(csv.DictReader(f))
for n in (2,4):
    vals=[]
    for d in (1,-1):
        p=exact(n,d)
        print(n,d,*p)
        row=next(r for r in rows if (r['n'],r['d'],r['E'],r['shift'])==(str(n),str(d),'0.6','0'))
        for k,q in zip(('reflection','revoked','complete'),p):assert abs(float(q)-float(row[k]))<1e-9
        vals.append(p[2])
    eta=(vals[0]-vals[1])/sum(vals)
    print('eta',eta,float(eta))
    if n==4:assert s.Rational(4647,10000)<eta<s.Rational(4648,10000)
