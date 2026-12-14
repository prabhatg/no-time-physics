import sympy as s,time
X=s.symbols('x0:26')
def tensor(path,scale):
 m=s.zeros(26,1)
 for line in open(path):
    i,*js,c=line.split()
    m[int(i)]+=s.Rational(c)/scale*s.prod(X[int(j)] for j in js)
 return m
p=tensor('cubic0111.csv',1)
x,y,z,t=X[16],X[24],X[17],X[21]
sol={X[19]:y*(t-3*y)/(3*x),X[3]:x*(t-3*y)/t,X[7]:z*(18*y-t)/(6*x)}
import csv
def simp(v):return v.applyfunc(s.cancel)
def zero(v):assert not any(simp(v))
def nz(v):return [(i,s.factor(g)) for i,g in enumerate(v) if g]
F=tensor('full.dat',12**4)
T=tensor('fifth.dat',12**5)
A,C,V,N,W=X[2],X[4],X[18],X[20],X[11]
charts=[r['chart'] for r in csv.DictReader(open('components0111.csv')) if (r['L'],r['Q'],r['Qc'])==('3','2','2')]
assert set(charts)=={'21-1','17-1','42-1','34-1'}
print('candidate charts from prior census',charts)
sub={X[i]:s.S.Zero for i in (22,23,25)}
for i,j,v in [(7,5,X[3]),(13,9,-W),(15,15,0),(19,1,0),(9,13,0),(1,19,sol[X[19]]),(3,7,sol[X[7]]),(22,3,sol[X[3]])]:
    g=s.factor(p[i].xreplace(sub))
    assert s.cancel(g.subs(X[j],v))==0
    c=s.factor(g.diff(X[j]))
    assert set(c.free_symbols)<={x,y,t} and c!=0
    if j!=3: assert t not in c.free_symbols
    else: assert s.factor(g.subs(t,0))==-2*x**2*y
    print('eliminate',j,'using p',i,'coefficient',c,'value',v)
    sub[X[j]]=s.sympify(v)
    sub={u:a.subs(X[j],v) for u,a in sub.items()}
zero(p.xreplace(sub))
witness={u:0 for u in X}
witness.update({X[i]:1 for i in [12,16,17,18,19,24]})
witness.update({X[3]:s.Rational(1,2),X[5]:s.Rational(1,2),X[7]:2,t:6})
assert F[8].subs(witness)==6
assert not p[8] and not p[2]
assert s.cancel(F[8].xreplace(sub)-2*x**2*y*(t-3*y))==0
assert s.cancel(F[2].xreplace(sub).subs(t,3*y)-z**2*y**2)==0
print('R8=2*x^2*y*(t-3*y), historical witness 6. On t=3*y, R2=z^2*y^2')
phi={u:u.xreplace(sub).subs({t:3*y,z:0}) for u in X}
mass=[s.zeros(14,23) for _ in range(3)]
for r in csv.DictReader(open('couplings.csv')):
    if r['f']=='0111':
        mass[int(r['sector'])][int(r['row']),int(r['col'])]+=int(r['entry'])*phi[X[int(r['eta'])]]
for m in mass:
    assert len(m.todok())==m.rank()
print('surviving charged entries in character order 0,1,2',[sorted(m.todok().items()) for m in mass])
assert s.factor(s.prod(s.prod(m.todok().values()) for m in mass))== -x**2*y**3*X[12]*V
H=p.jacobian(X).xreplace(phi).applyfunc(s.factor)
assert H==H.T
Piv=[1,3,5,7,9,13,15,19,22,23,25]
I=s.eye(26)[:,Piv]
assert H.extract(Piv,Piv).det(method="domain-ge").factor()==-44000*x**10*y**12
L=I*H.extract(Piv,Piv).inv(method="DM")*I.T
K=simp((s.eye(26)-L*H)[:,[n for n in range(26) if n not in Piv]])
zero(H*K)
assert K.rank()==15
print('H rank 11, principal minor -44000*x^10*y^12, free coordinates',[n for n in range(26) if n not in Piv])
f=F.xreplace(phi).applyfunc(s.factor)
q={X[10]:W*(A+C)/(6*y)-X[8]}
g=W*(A+C)-6*y*(X[8]+X[10])
zero(K.T*f-x**2*g*(s.eye(15)[:,14]-s.eye(15)[:,13]/3))
print('fourth projection',nz(simp(K.T*f)))
b=simp(L*f.xreplace(q))
zero(f.xreplace(q)-H*b)
M=F.jacobian(X).xreplace(phi).xreplace(q)
D=[s.hessian(e,X).xreplace(phi) for e in p]
B=s.Matrix.vstack(*(b.T*d for d in D))
for w in K.columnspace():
    zero(K.T*s.hessian(w.dot(p),X).xreplace(phi)*K)
P=simp(K.T*(M-B)*K)
R=simp(K.T*(T.xreplace(q)+M*b-B*b/2))
# Only polynomial row combinations are used. No generic minor is inverted here.
def project(co):
    w=s.zeros(1,15)
    for i,a in co.items():w[i]=a
    zero(w*P)
    return s.factor((w*R)[0])
g1=project({11:1});g2=project({1:1,2:-1});g3=project({1:1,2:1,4:W/(3*y)})
print('fifth invariants',g1,g2,g3)
assert s.cancel(g1+4*x**3*(24*x*V+37*y*(A-C)-18*y*N)/275)==0
assert s.cancel(g2+x**2*y*(2664*x*V+2457*y*(A-C)-1998*y*N)/2475)==0
assert s.cancel(g3+3*x**2*y**2*(A+C))==0
sub5={A:0,C:0,N:4*x*V/(3*y)}
r5=simp(R.xreplace(sub5))
d=s.factor(-r5[13]/(2*x**2*y))
zero(r5+d*P.xreplace(sub5)[:,4])
b5=simp(b.xreplace(sub5)+K[:,4]*d)
print('remaining fifth projection',nz(r5),'particular b',nz(b5))
a5=s.Matrix([phi[u].xreplace(q).xreplace(sub5) for u in X]).applyfunc(s.factor)
print('fifth order tangent family',nz(a5))
# Independent sample for the direct cochain check.
test={u:0 for u in X}
test.update({x:1,y:1,X[12]:1,V:3})
a0=a5.subs(test);b0=b5.subs(test)
J=H.subs(test)
U=T.xreplace(q).xreplace(sub5).subs(test)+M.xreplace(sub5).subs(test)*b0-s.Matrix([(b0.T*r.subs(test)*b0)[0]/2 for r in D])
c=L.subs(test)*U
zero(J*c-U)
print('sample a',nz(a0),'b',nz(b0),'c',nz(c))
