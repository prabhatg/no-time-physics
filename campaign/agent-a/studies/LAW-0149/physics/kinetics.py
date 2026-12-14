"""Exact reduced checks. Inputs are the two published mixed cubics, indexed from zero."""
import sympy as S
import z3 as Z

def test(name, goal, *constraints, want=Z.unsat):
    solver = Z.SolverFor('QF_NRA')
    solver.add(*constraints, goal)
    answer = solver.check()
    print(name, answer)
    if answer != want:
        raise RuntimeError((name,answer,want))

def col(n, entries):
    return S.Matrix([entries.get(i, 0) for i in range(n)])

s = S.symbols('s0:26')
q0 = -2*s[16]*s[23]+s[17]*s[22]+s[15]*s[24]+s[21]*s[25]-s[24]*s[25]
q1 = -2*s[15]*s[20]-2*s[16]*s[21]+s[14]*s[22]+s[19]*s[23]-s[22]*s[23]
k = S.symbols('k',positive=True)
cases = [
    ('0111 pure',q0,26,{16:1},4),
    ('0111 balanced',q0,26,{12:1,13:1,16:1,17:1},S.Rational(5,4)),
    ('0111 mixed (conditional)',q0,26,{16:1,21:3,24:1},(5+4/k)/11),
    ('1110 balanced',q1,24,{12:1,13:1,15:1,16:1},2),
]
for name,q,n,data,expected in cases:
    Q = S.hessian(q,s[:n])
    a = col(n,data)
    g = Q*a
    assert Q.rank() == 8 and a.dot(g) == 0
    H = S.zeros(n+9)
    H[:n,n] = g
    H[n,:n] = g.T
    assert H.rank() == 2
    G = S.eye(n)
    if n == 26:
        G[25,25] = k
    amplitude2 = a.dot(G*a)
    slope2 = S.expand(g.dot(G.inv()*g)/amplitude2)
    assert S.cancel(slope2 - expected) == 0
    print(name,'g',g.todok(),'length^2',amplitude2,'slope^2',slope2)
    # Restricted scalar row of the order-two bundle equation. Any nonzero
    # integer entry suffices, separately on each component over C.
    z = Z.Real('z')
    test('linear normal motion',z!=0,*[int(x)*z == 0 for x in g if x])

# Canonical coordinates with the two covectors rotated into a real plane.
# u=(A,0), w=(B,D), with A,D positive and B nonnegative after phase removal.
A,B,D,l = S.symbols('A B D l',real=True)
u,w = S.Matrix([A,0]),S.Matrix([B,D])
M = u*w.T+w*u.T
a,b,c = A**2,B**2+D**2,A*B
assert S.expand((l*S.eye(2)-M).det()-((l-c)**2-a*b)) == 0
print('normal characteristic polynomial verified')
r,h,c = Z.Reals('r h c')
test('vanishing smaller slope', r-c<=0, r>=0, c>=0, h>c*c, r*r==h)
test('split orthogonal pair', r+c!=r-c, r>0, c==0)
test('equal nonorthogonal pair', r+c==r-c, r>c, c>0)
k,m = Z.Reals('k m')
hyp = [k>0,11*k*m==5*k+4]
test('wrong side of crossover', (4*m>5)!=(35*k<16), *hyp)
test('crossover',4*m!=5,35*k==16,*hyp)
test('unit metric',4*m<5,k==1,*hyp,want=Z.sat)
test('reversal',4*m>5,4*k==1,*hyp,want=Z.sat)
# A constant Schur response along a compensating pole does not give a gap.
x,z,t,h = S.symbols('x z t h',nonzero=True)
W = h*(t*x*z-t**2*x**2/2)
H = S.hessian(W,(x,z))
assert H*S.Matrix([1/t,1]) == S.Matrix([0,h])
assert H.det() == -h**2*t**2
assert S.expand(H.trace()) == -h*t**2
print('Schur control: det',H.det(),'trace',H.trace())

i,j,l = Z.Ints('i j l')
def wilson(name, goal, want):
    solver = Z.Solver()
    solver.add(*[Z.And(x>=0,x<3) for x in (i,j,l)],(i+j+l)%3==0,goal)
    answer = solver.check()
    print(name, answer)
    if answer != want:
        raise RuntimeError((name,answer,want))
coefficient = (i*j+i*l+j*l)%3
wilson('Wilson coefficient mismatch',coefficient!=Z.If(Z.And(i==j,j==l),0,2),Z.unsat)
wilson('noncentral coefficient control',Z.And(i==0,j==1,l==2,coefficient==2),Z.sat)

# Pair a neutral covector with an eigenvector of charge 1 or 2.
# Write the inner product in the real basis (1, omega).
X,Y = Z.Reals('X Y')
test('invariant nonzero pairing',Z.Or(X!=0,Y!=0),
     Z.Or(Z.And(X==-Y,Y==X-Y),Z.And(X==Y-X,Y==-X)))
