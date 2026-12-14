"""Order-six test for arbitrary quotient-invariant corrections."""
import sympy as s
from itertools import combinations_with_replacement
from rescue import base, J, H, h, p, x, a, r, G0
from variation import combine, add, mul
from physics.fterms import dual_vector

K=s.Matrix.hstack(*J.nullspace())
assert J==J.T and K.shape==(26,15)
v=s.Matrix([a[u] for u in x])
vectors=K.columnspace()
def terms(z):
    return [(i,str(c)) for i,c in enumerate(z) if c]
def weight(w):
    return s.Matrix([sum(c*t for c,t in zip(w,g))%3 for g in G0])
def rep(b):
    ws={tuple(weight(H[i])) for i,c in enumerate(b) if c}
    assert len(ws)==1
    return s.Matrix(ws.pop())
u=rep(v)
E=weight((0,0,0,0,2))
assert not any((rep(h)-E)%3)
ws=list(map(rep,vectors))
pairs=[(i,j) for i,j in combinations_with_replacement(range(15),2)
       if not any((ws[i]+ws[j]+2*u)%3)]
print('basis',list(map(terms,vectors)))
print('polarizations',pairs)
assert len(pairs)==8
A=base.A
duals=[dual_vector(t) for t in A]
def trace(z):
    return s.Matrix([sum(c*z.get(k,0) for k,c in d.items()) for d in duals])
def cross(b,c):
    z=mul(b,c)
    add(z,mul(c,b))
    return z
def plus(*values):
    result={}
    for value in values:add(result,value)
    return result
alpha=combine(A,v)
z=base.solve(mul(alpha,alpha))
w=base.solve(cross(alpha,z))
assert not any(trace(plus(cross(alpha,w),mul(z,z))))
bs=[combine(A,b) for b in vectors]
zs=[];ts=[];cols=[]
for i,b in enumerate(bs):
    zi=base.solve(cross(alpha,b))
    src=plus(cross(b,z),cross(alpha,zi))
    assert trace(src)==J*vectors[i]
    ti=base.solve(src)
    obs=trace(plus(cross(b,w),cross(alpha,ti),cross(z,zi)))
    zs.append(zi);ts.append(ti);cols.append(obs)
    print('Dp4',i,terms(obs),flush=True)
F=s.Matrix.hstack(*cols)
print('order-five compatibility', (K.T*F).todok(),flush=True)
# The CSV stores +{a,z}, whereas the MC residual uses -{a,z}.
y=s.Matrix(s.symbols('y0:15'))
q=K*y
B=[s.hessian(f,x).xreplace(a) for f in p]
assert not any(p.xreplace(a))
assert all(not any(K.T*s.hessian(m.dot(p),x).xreplace(a)*K) for m in vectors)
assert not s.expand(h.dot(p.xreplace(dict(zip(x,q)))))
D=sum((h[i]*B[i] for i in range(26)),s.zeros(26))
P=list(J.rref()[1])
L=s.eye(26)[:,P]*J.extract(P,P).inv()*s.eye(26)[P,:]
assert J*L*J==J
quad=s.Matrix([(q.T*b*q)[0]/2 for b in B])
assert not s.expand((q.T*D*L*quad)[0])
assert not any((K.T*quad).applyfunc(s.expand))
assert not any((K.T*D*L*F))
print('cubic restrictions and forced correction zero')
assert not any((K.T*(p.xreplace(dict(zip(x,q)))-s.Matrix([(q.T*b*L*quad)[0] for b in B]))).applyfunc(s.expand))
assert all(not any(K.T*s.hessian(vectors[i].dot(p),x).xreplace(a)) for i in (1,2,11,12))
assert not any((K.T*F)[[1,2,11,12],:])
response=s.Integer(0)
for i,j in pairs:
    zij=base.solve(cross(bs[i],bs[j]))
    src=plus(cross(alpha,zij),cross(bs[i],zs[j]),cross(bs[j],zs[i]))
    assert trace(src)==s.Matrix([(vectors[i].T*b*vectors[j])[0] for b in B])
    tij=base.solve(src)
    raw=plus(cross(alpha,tij),cross(bs[i],ts[j]),cross(bs[j],ts[i]),
             cross(z,zij),cross(zs[i],zs[j]))
    d4=h.dot(trace(raw))
    forced=(vectors[i].T*D*L*cols[j]+vectors[j].T*D*L*cols[i])[0]
    print('pair',i,j,'raw, forced, net',d4,forced,d4-forced,flush=True)
    response+=(d4-forced)*y[i]*y[j]
assert s.expand(response-2*y[10]*(y[1]+y[2]))==0
print('response',s.factor(response))
N=s.Matrix.hstack(*(K.T*F).nullspace())
print('restricted',s.factor(response.xreplace(dict(zip(y,N*y[:N.cols,:])))))
