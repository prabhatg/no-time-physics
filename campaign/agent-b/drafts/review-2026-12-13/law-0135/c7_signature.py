import sympy as sp, numpy as np
X,b,b1,b2=sp.symbols('X b b1 b2')
Pp=X-X**2+X**3/3
print('P1',sp.factor(sp.diff(Pp,X)),' P1+2XP2',sp.factor(sp.diff(Pp,X)+2*X*sp.diff(Pp,X,2)),' at 1/4:',[sp.diff(Pp,X).subs(X,sp.Rational(1,4)),(sp.diff(Pp,X)+2*X*sp.diff(Pp,X,2)).subs(X,sp.Rational(1,4))])
print('twist one end zero:',sp.series(sp.atan(b)/b,b,0,4),' equal-limit:',sp.simplify(sp.diff(sp.atan(b),b)))
rng=np.random.default_rng(1); bad=0
for _ in range(2000):
    A=rng.normal(size=(4,4)); g=A@A.T+0.1*np.eye(4); f=rng.normal(size=(4,4))*3; f=f-f.T
    G=g-f@np.linalg.inv(g)@f
    bad+= np.min(np.linalg.eigvalsh((G+G.T)/2))<=0
print('Euclidean g -> non-positive G cases:',bad,'of 2000')
