from orders import *
import sympy as s
from flint import arb,arb_mat,ctx
ctx.prec=160
t=s.Symbol('t')
polys=[]
# Reconstruct the order relations directly, write the finite geometric series.
for p in P:
    C=s.Matrix(6,6,lambda i,j:int(int(i)<int(j) and p[i]<p[j]))
    K=sum([(-t)**i*C**(1+i) for i in range(6)],s.zeros(6))/2
    assert K.det()==0 and (s.eye(6)+t*C).det()==1
    D=K-K.T
    poly=s.expand((s.eye(6)+D).det(method='berkowitz'))
    assert s.expand((s.eye(6)+D.T*D).det(method='berkowitz')-poly**2)==0
    polys.append(poly)
    print('d=',poly)
assert s.expand(polys[0]*64)==4*t**4-16*t**3+144*t*t-176*t+249
assert s.expand(polys[1]*16)==5*t**4-20*t**3+40*t*t-40*t+64
print('zero brackets',s.intervals(polys[1]-polys[0],eps=s.Rational(1,10**7)))
for a,b in [(0,1),(1,12),(1,1),(4,1)]:
    G=[]
    for p,poly in zip(P,polys):
        C=arb_mat(adj(p).tolist());I=arb_mat(np.eye(6,dtype=int).tolist())
        K=C*(I+C*(arb(a)/b)).inv()*(arb(1)/2)
        D=K-K.transpose()
        g=(I+D.transpose()*D).det().log()/2
        n,d=s.fraction(poly.subs(t,s.Rational(a,b)))
        assert (g.exp()-arb(int(n))/int(d)).contains(0)
        G.append(g)
    x,y=G
    shift=1/(1+(y-x).exp())-arb(1)/2
    assert shift.rad()<arb('1e-30') and (shift>0 if a==b else shift<0)
    print('t',a,b,'deltaGamma deltaFour error floor',*[v.str(14) for v in [y-x,shift,abs(y-x)/12]])
