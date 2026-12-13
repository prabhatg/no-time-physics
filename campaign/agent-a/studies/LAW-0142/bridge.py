"""Massless factorization at nonzero spacelike transfer. Signature (-+++)."""
import sympy as S
w,Q,L,M,a=S.symbols('w Q L M a',positive=True)
vec=lambda *x:S.Matrix(x)
D=S.diag(-1,1,1,1)
dot=lambda x,y:S.factor((x.T*D*y)[0])
P=vec(0,Q,0,0);k=vec(w,0,0,w);h=vec(-w,0,0,w)
F=S.sqrt(L**2+Q**2/4)
s=Q**2+4*w**2
H=S.sqrt(M**2+(S.Rational(1,4)+a**2)*s)
p=vec(F,Q/2,L,0);r=P-p
q=vec(H,-Q/2-2*a*w,-M,-w+a*Q);t=-P-k-h-q
e=vec(0,0,0,1);u=vec(0,2*w*M,-a*s,-Q*M)
assert sum([p,r,q,t,k,h],S.zeros(4,1))==S.zeros(4,1)
assert all(dot(v,v)==0 for v in [k,h,p,r,q,t])
assert all(dot(v,z)==0 for v,z in [(p,e),(r,e),(q,u),(t,u)])
def stress(b,c,f):
    x=b*f.T-f*b.T;y=c*f.T-f*c.T
    aa=x*D*y.T+y*D*x.T
    T=(aa-D*(aa*D).trace()/4)/dot(f,f)
    assert all(S.simplify(i)==0 for i in T*D*(b+c))
    return T
T1=stress(p,r,e);T2=stress(q,t,u)
def contract(T,j):
    return S.factor((j.T*D*T*D*j)[0])
sums=0
for j,l in [(k,h),(h,k)]:
    den=dot(P+j,P+j)
    assert den==Q**2
    sums+=contract(T1,j)*contract(T2,l)/den
ans=8*w**4*(L**2-Q**2/4)*(M**2+4*a**2*w**2+(S.Rational(1,4)+2*a**2)*Q**2-Q**2*M**2/(2*(M**2+a**2*s)))/Q**2
assert S.cancel(ans-sums)==0
print('bridge with vertex factors removed',ans)
fixed=ans.subs({L:1,M:2,a:S.Rational(1,4)})
for j,v in [(1,0),(2,32),(3,S.oo)]:
    y=fixed.subs(Q,w**j)
    lim=S.limit(y,w,0,dir='+')
    assert lim==v
    print('Q=w^',j,'limit',lim,'w=.001',S.N(y.subs(w,S.Rational(1,1000)),13))
assert S.limit(S.limit(fixed,w,0),Q,0)==0
assert S.limit(S.limit(fixed,Q,0),w,0)==S.oo
x=S.symbols('x')
hom={j:j*x for j in (Q,L,M,w)}
assert S.cancel(ans.subs(hom,simultaneous=True)-ans*x**6)==0
print('homogeneous degree six, pole order two at forward transfer')
