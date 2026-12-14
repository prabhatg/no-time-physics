"""Exact support and weighted Euler check. Argument is the LAW-0147 audit directory."""
from ast import literal_eval
from itertools import combinations_with_replacement as cwr
from pathlib import Path
import sys
import sympy as s

assert __debug__ and len(sys.argv)==2
path=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(path))
from ambient import Model, compute, char, phase, G

def records(name, prefix):
    return [t[len(prefix):] for t in (path/name).read_text().splitlines() if t.startswith(prefix)]
def vector(l):
    c=s.zeros(26,1)
    for i,v in l:c[i]=s.Rational(v)
    return c
def empty(c):
    return not any(c.applyfunc(s.expand))

# Reproduce weights from the 26 invariant representatives in the archived coordinates.
def wt(k):
    i,j,m,x=k
    return phase(k)+((x[0]+G[i][3][0]-G[j][3][0])%3,)
H=[]
for k,v in compute(Model((0,1,1,1)),True)[0][1].items():
    if char(k):continue
    h,={wt(t) for t in v}
    H.append(h)
assert len(H)==26 and H[21]==H[24]
u=H[16]
E=(0,0,0,0,2)
du=tuple((j-k)%3 for j,k in zip(H[16],H[24]))
# Characters on G0 are classes modulo the line spanned by du.
def restricted(w):
    return min(tuple((n+t*j)%3 for n,j in zip(w,du)) for t in range(3))
def allowed(a,others):
    w=[a*u[j]+sum(v[j] for v in others) for j in range(5)]
    return restricted(w)==restricted(E)

x=s.symbols('x0:26')
p=s.zeros(26,1)
for line in (path/'branches/cubic0111.csv').read_text().splitlines():
    i,j,k,l,c=map(s.Rational,line.split())
    p[i]+=c*x[j]*x[k]*x[l]
a={t:{16:1,21:3,24:1}.get(i,0) for i,t in enumerate(x)}
J=p.jacobian(x).xreplace(a)
K=s.Matrix.hstack(*J.nullspace())
assert J==J.T and K.shape==(26,15) and not any(p.xreplace(a))
W=[]
for v in K.columnspace():
    w,={restricted(H[i]) for i,n in enumerate(v) if n}
    W.append(w)
assert W[4]==W[5] and W[13]==W[14]
F=s.zeros(26,15)
for rec in records('polar.log','Dp4 '):
    j,r=rec.split(' ',1)
    F[:,int(j)]=vector(literal_eval(r))
U=K.T*F
assert U==U.T and U.rank()==2
y=s.Matrix(s.symbols('y0:15'))
b=K*y
D=[s.hessian(g,x).xreplace(a) for g in p]
Q=s.Matrix([(b.T*d*b)[0].expand()/2 for d in D])
assert empty(K.T*Q)
R=[1,2,11,12]
T=y[10]
space={y[5]:-y[4],y[13]:3*y[14]}
assert empty((U*y).xreplace(space))
I=list(J.rref()[1])
L=s.eye(26)[:,I]*J.extract(I,I).inv()*s.eye(26)[I,:]
assert J*L*J==J
c1=L*F*y
c2=-L*Q
c=c1+c2
assert empty((J*c-F*y+Q).xreplace(space))
assert empty(c2.xreplace(space)-s.Rational(5,2)*T*(y[14]-y[9])*s.eye(26)[:,7])
# Verify quartic gradient vanishes in the projected coefficient, including the
# forced quadratic compensator. The sign here uses -p as the leading map.
def hess(v):return s.Matrix([(b.T*d*v)[0] for d in D])
assert empty((K.T*(p.xreplace(dict(zip(x,b)))+hess(c2))).xreplace(space))
# No D²p[b,c1] contribution on the five rows used below.
assert empty((K.T*hess(c1))[R+[10],:].xreplace(space))
# No Df4[c2] contribution on those rows by the character of slot 7.
assert not any(allowed(3,[W[i],H[7]]) for i in R+[10])
print('fifth-order compatibility',list((U*y).applyfunc(s.factor)))
print('forced quadratic compensator at slot 7',s.factor(c2[7].xreplace(space)))
print('projected quartic gradient of the degree-eight potential is zero')
r,=records('six.log','order 6 Serre entries ')
assert K.T*vector(literal_eval(r))==18*s.eye(15)[:,10]
def pairs(i):
    return [t for t in cwr(range(15),2) if allowed(2,[W[i]]+[W[j] for j in t])]
delta=s.zeros(15,1)
seen=[]
for rec in records('quadratic6.log','D2p4 '):
    i,j,r=rec.split(' ',2)
    i,j=int(i),int(j)
    seen.append((i,j))
    delta+=y[i]*y[j]*(K.T*vector(literal_eval(r.split(' reduced ')[0][4:])))
assert all(pairs(i)==seen for i in R)
for i in R:
    assert (delta[i].xreplace(space)-int(i in (1,2))*T**2).expand()==0
seen=[]
h=0
for rec in records('polar.log','pair '):
    i,j,_,_,_,raw,forced,net=rec.split()
    i,j=int(i),int(j)
    seen.append((i,j))
    assert s.Rational(forced)==0 and s.Rational(raw)==s.Rational(net)
    h+=s.Rational(raw)*y[i]*y[j]
assert pairs(10)==seen and (h-2*T*(y[1]+y[2])).expand()==0
print('quadratic gradient on slots 1,2,11,12,10', [delta[i].xreplace(space) for i in R]+[s.factor(h)])

# E_m support satisfies (8-2m)u + sum w_i = E, modulo du.
free=[i for i in range(15) if i not in (5,13)]
def support(m):
    return [t for t in cwr(free,m) if allowed(8-2*m,[W[j] for j in t])]
assert support(0)==[] and support(1)==[(10,)]
def weight(i):return 6 if i in R else {6:8,10:3}.get(i,4)
def total(t):return sum(map(weight,t))
assert all(total(t)==12 for t in support(2))
bad=[t for t in support(3) if total(t)!=12]
assert all(set(t).intersection(R+[10]) and 6 in t for t in bad)
assert len(bad)==11
print('allowed counts by ordinary degree 0 through 3',list(map(lambda i:len(support(i)),range(4))))
print('excluded by measured gradients',bad)
for t in support(2)+support(3):
    if t in bad:continue
    z=s.prod(y[i] for i in t)
    assert s.expand(sum(weight(i)*y[i]*z.diff(y[i]) for i in free)-12*z)==0
print('every remaining quadratic or cubic has weighted degree 12')
assert not any(10 in t for t in support(2))
assert {t for t in support(3) if 10 in t and t not in bad}=={tuple(sorted([j,10,10])) for j in R}
print('critical T obeys 18 + 2*T*(y1+y2) = 0')
print('at a critical point 8*potential = 108*T, nonzero')
