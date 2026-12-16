import sympy as s
from itertools import product
I=s.I
z=(-1+s.sqrt(3)*I)/2
C=s.diag(1,z,z.conjugate());S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
x,y,t=s.symbols('x y t',nonzero=True)
for U in (C,C.H):
    A=(x*U+U.H/x+y*S+S.H/y)/2
    assert (8*(t*s.eye(3)-A).det()-8*t**3+12*t+x**3+x**-3+y**3+y**-3).expand()==0
print('Wilson hopping Laurent identity holds for both color orientations')
for j in product(range(2),repeat=3):
    a,b,c=[(-1)**i for i in j]
    W=(3-c)*s.eye(3)-a*(C+C.H)/2-b*(S+S.H)/2
    lower=min(W.expand().eigenvals())
    assert lower>s.Rational(633,1000)
    lim=1/(20000*lower**2)
    print(''.join(map(str,j)),'colored W lower 1e-8',s.floor(lower*10**8),'mixed ceiling 1e-10',s.ceiling(lim*10**10),
          'singlet W',2*sum(j))
# Physical dark rival
for w in (2,4,6):
    for m in [0,s.Rational(1,1000)]:
        H=s.Matrix([[0,w,0],[w,0,16],[0,16,m]])
        assert (t*s.eye(3)-H).det().expand()==t**3-m*t*t-(w*w+256)*t+m*w*w
        # Isolate root, d weight = (t/w)^2/(1+(t/w)^2+(16*t/(w*(t-m)))^2).
        ((a,b),n)=s.Poly((t*s.eye(3)-H).det(),t).intervals(eps=s.Rational(1,10**28))[1]
        assert n==1
        if not m:
            assert a==b==0 and H*s.Matrix([16,0,-w])==s.zeros(3,1)
            continue
        assert 0<a<b<m
        def num(x):return (x/w)**2
        def den(x):return 1+num(x)+(16*x/(w*(m-x)))**2
        lo,hi=num(a)/den(b),num(b)/den(a)
        assert 0<lo<hi<s.Rational(1,40000)
        print('w',w,'energy floor 1e-12',s.floor(a*10**12),'d weight 1e-15',s.floor(lo*10**15),s.ceiling(hi*10**15))
