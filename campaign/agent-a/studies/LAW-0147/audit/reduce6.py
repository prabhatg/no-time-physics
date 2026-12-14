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
import ast
F=s.zeros(26,15)
for line in open('polar.log'):
    if line.startswith('Dp4'):
        _,m,ls=line.split(' ',2)
        for i,n in ast.literal_eval(ls): F[i,int(m)]=s.Rational(n)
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
R=[1,2,11,12]
S=R+[10]
assert K[:,10]==h and K.T*r==18*s.eye(15)[:,10]
F5=K.T*F
assert F5==F5.T and F5.rank()==2 and not any(F5[:,S])
assert not any((F5*y).xreplace({y[13]:3*y[14],y[4]:-y[5]}).applyfunc(s.expand))
print('order 5',list(map(s.factor,F5*y)))
def allowed(i,d,ids):
    return not any((ws[i]+d*u+sum((ws[j] for j in ids),s.zeros(len(G0),1))-E)%3)
def permitted(i):
    return [ij for ij in combinations_with_replacement(range(15),2) if allowed(i,2,ij)]
for i in S:
    linear=[j for j in range(15) if allowed(i,4,[j])]
    print('row',i,'linear',linear,'quadratic',permitted(i))
    assert linear==(R if i in R else [])
for i in set(range(15))-set(S):
    assert not any(allowed(i,4,[j]) for j in S)
    assert not any(allowed(i,2,ij) for ij in combinations_with_replacement(S,2))
only={y[i]:0 for i in range(15) if i not in S}
assert not any(quad.xreplace(only).applyfunc(s.expand))
assert not any((K.T*s.Matrix([(q.T*b*L*F*y)[0] for b in B])).xreplace(only).applyfunc(s.expand))
assert not any((K.T*p.xreplace(dict(zip(x,q)))).applyfunc(s.expand))
def lines(name,tag):
    return [t.strip() for t in open(name+'.log') if t.startswith(tag)]
def vec(entries,n=26):
    b=s.zeros(n,1)
    for i,c in entries:b[i]=s.Rational(c)
    return b
out=s.zeros(15,1)
seen=[]
for t in lines('polar','pair '):
    _,i,j,_,_,_,raw,forced,net=t.split()
    i,j=int(i),int(j)
    seen.append((i,j))
    assert s.Rational(raw)==s.Rational(net) and s.Rational(forced)==0
    out[10]+=y[i]*y[j]*s.Rational(net)
assert seen==permitted(10)
assert s.expand(out[10]-2*y[10]*(y[1]+y[2]))==0
seen=[]
for t in lines('quadratic6','D2p4 '):
    _,i,j,_,rest=t.split(' ',4)
    i,j=int(i),int(j)
    seen.append((i,j))
    raw,proj=map(ast.literal_eval,rest.split(' reduced '))
    assert K.T*vec(raw)==vec(proj,15)
    out+=y[i]*y[j]*vec(proj,15)
assert all(permitted(i)==seen for i in R)
for i in R:
    assert s.expand(out[i]-(y[10]**2+y[6]*(y[14]-y[13]/3))*int(i in (1,2)))==0
print('quadratic before order 5',list(map(s.factor,out)))
def sparse26(t):
    import re
    d=ast.literal_eval(re.sub(r"(-?[0-9]+/[0-9]+)",r"'\1'",t))
    assert all(j==0 for i,j in d)
    return vec([(i,c) for (i,j),c in d.items() if j==0])
U=s.zeros(26,15)
for t in lines('linear6','column '):
    _,j,_,rest=t.split(' ',3)
    obs,corr=map(sparse26,rest.split(' compensator '))
    assert F[:,int(j)]==obs and L*obs==corr and J*corr==obs
for t in lines('linear6','linear6 '):
    _,j,_,rest=t.split(' ',3)
    raw,proj=rest.split(' reduced ')
    U[:,int(j)]=sparse26(raw)
    assert K.T*U[:,int(j)]==sparse26(proj)[:15,:]
assert len(lines('linear6','linear6 '))==4
M=(K.T*U).extract(R,R)
assert M==M.T and M*s.Matrix([1,1,0,0])==s.Matrix([-3,-3,0,0])
print('linear matrix',M.tolist(),'rank',M.rank())
# Direct 26-row construction in Q[theta]/(theta^3-2).
theta=s.Symbol('theta')
X=3*theta/2
T=-3*theta**2/2
b=X*(K[:,1]+K[:,2])+T*h
c=-X*s.eye(26)[:,23]
assert not any(J*b)
assert not any((F[:,1]+F[:,2])*X+F[:,10]*T-J*c)
assert not any((s.Matrix([(b.T*e*b)[0] for e in B])).applyfunc(s.expand))
# Phase-forbidden fifth derivative along h and x^2 part of the quartic.
for w in H:
    assert any((weight(w)+4*u+ws[10]-E)%3)
    assert any((weight(w)+2*u+2*ws[1]-E)%3)
assert ws[1]==ws[2]
cross=s.zeros(26,1)
for t in lines('cross6','cross '):
    _,i,j,_,rest=t.split(' ',4)
    raw,proj=map(ast.literal_eval,rest.split(' reduced '))
    assert K.T*vec(raw)==vec(proj,15)==2*s.eye(15)[:,10]
    cross+=vec(raw)
hh=vec(ast.literal_eval(lines('quadratic6','D2p4 10 10 raw ')[0].split(' raw ')[1].split(' reduced ')[0]))
def rem(f):
    return s.rem(s.expand(f),theta**3-2,theta,domain=s.QQ)
res=(r+X*(U[:,1]+U[:,2])+X*T*cross+T*T*hh-p.xreplace(dict(zip(x,b)))
     -s.Matrix([(b.T*e*c)[0] for e in B])).applyfunc(rem)
print('before fourth correction',terms(res))
d=(L*res).applyfunc(rem)
print('fourth correction',terms(d))
assert not any(K.T*res) and not any(res-J*d)
print('All 26 rows vanish through order 6.')
