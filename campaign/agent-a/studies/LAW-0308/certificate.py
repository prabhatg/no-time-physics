"""Arb interval contraction proof. The decimal centers are input data.
R need only be a preconditioner. All decisive comparisons use enclosures."""
from stems import *
import json
from flint import arb as A,ctx
ctx.prec=180
class D:
    def __init__(self,x,v):self.x=x;self.v=v
    def __add__(self,b):
        if isinstance(b,D):return D(self.x+b.x,[u+v for u,v in zip(self.v,b.v)])
        return D(self.x+b,self.v)
    __radd__=__add__
    def __mul__(self,b):
        if isinstance(b,D):return D(self.x*b.x,[u*b.x+v*self.x for u,v in zip(self.v,b.v)])
        return D(self.x*b,[u*b for u in self.v])
    __rmul__=__mul__
    def sqrt(self):
        y=self.x.sqrt()
        assert y>0
        return D(y,[u/(2*y) for u in self.v])
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def length(x):return dot(x,x).sqrt()
def reduce(k,n,y,omit=False):
    # y = weights multiplying the *unnormalized* indicators at size n.
    M=step(n-1).tolist();C=arrays(n,k).tolist();V=arrays(n-1,k).tolist()
    Z=[[sum(y[j]*(m*c[l]) for j,(m,c) in enumerate(zip(row,C)) if m*c[l]) for l in range(len(C[0]))] for row in M]
    w=[length(u)*(A(sum(v)).sqrt()**(-1)) for u,v in zip(Z,V)]
    F=[]
    for idx,(i,j) in enumerate(combinations(range(len(w)),2)):
        if omit and idx==8:continue
        F.append(dot(Z[i],Z[j])+w[i]*w[j]*(-dot(V[i],V[j])))
    return F,w,Z
def problemD(k,x,idx,rad):
    d=len(idx);n=max(k,3)
    y=[D(A(str(x[i]),rad if i in idx else 0),[A(int(j==i)) for j in idx]) for i in range(len(x))]
    assert all(not v.x.contains(0) for v in y)
    layers={n:y};F=[]
    for j in range(n,0,-1):
        r,y,Z=reduce(k,j,y,j==4);layers[j-1]=y
        if j==4:
            # All coefficient pairs of the rank-one rectangle.
            M=step(3).tolist();C=arrays(4,k).tolist()
            V=arrays(3,k).tolist()
            assert all(dot(V[i],V[j])==1 for i in [0,2] for j in [3,4])
            for i in [0,2]:
                for h in [3,4]:
                    for a,v in enumerate(M[i]):
                        for b,w in enumerate(M[h]):
                            if v*w:
                                mix=lambda r:int(sum(m>0 for m in [M[1][r]])>0)+1
                                assert dot(C[a],C[b])==mix(a)*mix(b)
        F+=r
    return F,layers
def certify(k):
    data=json.load(open('solution%d.json'%k))
    x=data['x'];idx=data['pick'];d=len(idx)
    assert all(s==1 for s in data['signs'])
    # Newton-refine the binary64 starting point before treating decimals as rationals.
    for j in range(3):
        F,_=problemD(k,x,idx,0)
        assert len(F)==len(idx)==len(set(idx))
        J=np.array([[float(z) for z in v.v] for v in F])
        B=np.linalg.inv(J)
        if j<2:
            for i,z in zip(idx,B@np.array([float(f.x) for f in F])):x[i]=float(x[i]-z)
    R=[[A(str(float(v))) for v in row] for row in B]
    eps=A('1e-10')
    H,layers=problemD(k,x,idx,'1e-10')
    for i,row in enumerate(R):
        residual=abs(dot(row,[z.x for z in F]))
        bound=sum(abs(A(int(i==j))-dot(row,[z.v[j] for z in H])) for j in range(d))
        assert residual < A('1e-12') and bound<A('.1')
        assert residual+eps*bound<eps
    print('certified',k,'dimension',d,'radius 1e-10, shift < 1e-12, derivative < .1')
    print('center',k,repr(x))
    return layers
if __name__=='__main__':
    for k in [2,3,4]:certify(k)
