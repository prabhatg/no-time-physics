"""Boundary 17-1 in the archived 0111 splitting. Characteristic zero."""
import sympy as s

X=s.symbols('x0:26')
w=s.symbols('X0 X1 Y0 Y1 b01 b10 b22 b33')
x,y,v=X[16],X[24],X[18]
def tensor(path,scale):
    m=s.zeros(26,1)
    for line in open(path):
        i,*js,c=line.split()
        m[int(i)]+=s.Rational(c)/scale*s.prod(X[int(j)] for j in js)
    return m
def fac(Y):return Y.applyfunc(s.factor)
def zero(Y):assert not any(fac(Y))
def show(label,Y):print(label,[(i,s.factor(u)) for i,u in enumerate(Y) if s.cancel(u)])

# The affine span with coordinate 20 still free is also used by normal and quartic.
a=s.zeros(26,1)
for i in (0,6,8,11,12,14,16,18,20,24):a[i]=X[i]
a[10]=-X[8];a[9]=-X[11];a[21]=3*y
p=tensor('cubic0111.csv',1)
zero(p.xreplace(dict(zip(X,a))))
a[20]=4*x*v/(3*y)
phi=dict(zip(X,a))
def restrict(Y):return fac(Y.xreplace(phi))
J=restrict(p.jacobian(X))
assert J==J.T
Piv=[1,3,5,7,9,13,15,19,22,23,25]
I=s.eye(26)[:,Piv]
D=J.extract(Piv,Piv)
assert s.factor(D.det(method="domain-ge"))==-44000*x**10*y**12
L=I*D.inv(method="DM")*I.T
free=[n for n in range(26) if n not in Piv]
K=fac((s.eye(26)-L*J)[:,free])
zero(J*K)
assert K[free,:]==s.eye(15)
print('free coordinates',free)

# Universal cohomology responses. The multiplication table includes both orders.
R=s.zeros(26,1);B=s.zeros(26,1);M=s.zeros(26,1)
for row in open('mixed.dat'):
    t,i,j,k,q,c=map(int,row.split())
    assert t in (0,1,2)
    if t==1:R[q]+=c*X[j]*X[k]*w[i]/12**3
    if t==2:B[q]+=c*X[k]*w[i]*w[j]/12**3
    if t==0:
        assert i==8
        M[q]+=s.Rational(c,144)*X[j]
for Y in (M,R,B):
    assert Y.jacobian(X)==Y.jacobian(X).T
g=restrict(M)
assert [(i,c) for i,c in enumerate(g) if c]==[(15,y),(23,-2*x),(25,2*y)]
zero(K.T*g)
assert s.factor(g.dot(L*g))==s.Rational(64,55)
assert not a.dot(g)
show('g',g)
R=restrict(R);B=restrict(B)
show('linear',R);show('quadratic',B)
zero(K.T*R)
assert not s.factor(a.dot(R)/3+a.dot(B)/2)
nu=s.symbols('nu')
r=R+B+nu*g
assert [r[i] for i in (3,19,13,22)]==[-2*w[5]*x*y,4*w[4]*x**2,-10*w[2]*y**2/3,2*w[0]*x*y/3]
zero(r.xreplace(dict.fromkeys([w[0],w[2],w[4],w[5]],0))-nu*g)
print('moving t^3 forces X0,Y0,b01,b10,nu to zero')
correction=s.S.Zero
for line in open("moving.dat"):
    i,j,k,d=map(int,line.split())
    correction+=s.Rational(d,2*12**4)*w[i]*a[j]*a[k]
assert correction==w[1]*x*y/3

F=tensor('full.dat',12**4)
T=tensor('fifth.dat',12**5)
u=s.Matrix(s.symbols('h0:15'))
b0=fac(L*restrict(F))
b=fac(b0+K*u)
zero(J*b-restrict(F))
assert s.factor(g.dot(b))==-8*x**2*v/3
assert not s.factor(R.dot(b))
print('g.b',s.factor(g.dot(b)),'R.b',s.factor(R.dot(b)))
c5=restrict(T)+restrict(F.jacobian(X))*b-s.Matrix([b.dot(restrict(s.hessian(e,X))*b)/2 for e in p])
proj=fac(K.T*c5)
gc=s.factor((g.T*L).dot(c5))
eq={3:s.S.Zero,4:gc}
for row in open('normal.dat'):
    n,c,*ix=map(int,row.split())
    eq[n]+=s.Rational(c,n*12**(n+1))*s.prod(a[i] if i<100 else b[i-100] for i in ix)
assert not s.factor(eq[3])
e=s.factor(eq[4])
print('transverse shape degree 3',s.factor(eq[3]))
show('bundle degree 5 projected',proj)
print('transverse shape degree 4',e)
fix={u[13]:3*u[14]}
for i,j,d in [(4,13,2*x*x*y),(13,4,2*x*x*y)]:
    assert s.factor(proj[i].diff(u[j]))==d
fix[u[4]]=s.factor(-proj[13].subs(u[4],0)/(2*x*x*y))
zero(proj.xreplace(fix))
assert s.factor(e.xreplace(fix).diff(u[12]))==24*x*y/55
fix[u[12]]=s.factor(-e.xreplace(fix).subs(u[12],0)*55/(24*x*y))
print('joint solution',fix)
assert not s.factor(e.xreplace(fix))
zero((J*L-s.eye(26))*c5.xreplace(fix))
# A falsifying control at x=y=r=1,v=3, others zero, moving only h12.
sample={i:0 for i in [*X,*u]}
sample.update({x:1,y:1,X[12]:1,v:3,u[12]:1})
assert s.factor(e.xreplace(sample))==s.Rational(24,55)
sample[u[4]]=fix[u[4]].xreplace(sample)
zero(proj.xreplace(sample))
print('omit the shape equation and take h12=1 in the sample, residual',e.xreplace(sample))
