from itertools import product
from sympy import Matrix,diag,I,eye,im,symbols,expand,simplify,zeros
import z3 as z
def comm(A,B):return A*B-B*A
A=Matrix([[2,1,0],[1,4,1],[0,1,3]])
Y=diag(1,2,1)
R=Y*Y.T
b=Matrix([[1,0,I]])
H=Y*(eye(3)-b.H*b/3)*Y.T
assert A.is_positive_definite and comm(A,H).det()==-22*I/3
print('commutator',comm(A,H).det())
hits={}
for l in range(5):
    for tup in product('AR',repeat=l):
        W=eye(3)
        for q in tup:W*=A if q=='A' else R
        t=im((b*Y.inv()*W*Y*b.H)[0])
        if t:hits[''.join(tup)]=t
assert hits=={'AARA':3,'ARAA':-3}
print('31 words through length four, nonzero',hits)
x,y,w,t,h,p,q=symbols('x y w t h p q',real=True,nonzero=True)
A=Matrix([[x,p,0],[p,y,q],[0,q,w]])
R=diag(t,h,t)
def skew(W):return R.inv()*W-W.T*R.inv()
assert simplify(skew(A*A*R*A)[0,2]-(h-t)*p*q*(x-w)/t)==0
print('degenerate skew checked')
r,s,t=symbols('r s t',real=True)
D=Matrix([[1,1,1],[r+s,r+t,s+t],[r*s,r*t,s*t]])
assert expand(D.det()-(t-s)*(t-r)*(s-r))==0
print('distinct interpolation',D.det().factor())
# Polynomial toy generated in the parity basis, t^2=8, ratio 1.
Y=Matrix([[1,1,0],[0,2,0],[0,0,3]])
from sympy import sqrt
for u in [Matrix([[sqrt(2),2*I,sqrt(2)]]),Matrix([[1,1,1]])*(1+I)]:
    H=Y*(eye(3)-u.H*u/(1+(u*u.H)[0]))*Y.T
    I0=im(expand(H[0,1]*H[1,2]*H[2,0]))
    print('toy cycle',I0)
    if u[0]==sqrt(2):
        h=H[2,2]
        from sympy import Rational as F
        P=F(8,9)
        radius=h*P/(4-P)
        v=H[:2,2]
        G=H[:2,:2]+v*v.H/radius
        a=radius*H[0,1]+v[0]*v[1].conjugate()
        assert I0!=0 and simplify(8*I0**2-P**2*G.det()*a*a.conjugate())==0
    else:assert I0==0
a,b,c,r,s,t=z.Reals('a b c r s t')
def check(label,expected,*args):
    S=z.Solver()
    S.set(timeout=5000); S.add(*args)
    got=S.check(); print(label,got);assert got==expected
    if got==z.sat:
        m=S.model()
        assert all(z.is_true(m.eval(v)) for v in args)
        print(sorted((str(i),str(m[i])) for i in m.decls()))
check('odd reversal alone',z.sat,a==1,b==-1,c==0,a*b==-1)
check('isolated area',z.unsat,a>0,b>0,8*a==b,8*a<=z.RealVal('.894')*b)
check('nonzero slope required',z.unsat,a>0,b>0,c!=0,r!=0,s*a*b==r*c,s==0)
check('degenerate counterexample',z.sat,r==s,r==1,t==2,a==0,b==-1,c==1,a+b+c==0,(r+s)*a+(r+t)*b+(s+t)*c==0,r*s*a+r*t*b+s*t*c==0)
check('interpolation eliminate third',z.unsat,r!=s,r!=t,s!=t,a+b+c==0,(r+s)*a+(r+t)*b+(s+t)*c==0,r*s*a+r*t*b+s*t*c==0,c!=0)
check('Kantorovich scalar',z.unsat,a>=0,b>=0,t>=1,a+t*b<=1+t,4*t*(a*b-1)>(t-1)**2)
