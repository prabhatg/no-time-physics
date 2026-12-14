"""Agent B: cross-check A's PR #334 homogeneous tables (full.dat, R5-R7.dat from tree.cpp) against
Agent B's own streamed cochain contraction (PR #313, c11_stream7.py, s7_q1.out) at the mixed tangent,
point q=1 of the LAW-0148 branch, with Agent B's own (pivot-solver) repairs at orders 3 and 4.
Evaluation of the tables follows A's documented format (output, sorted inputs, coeff/12^n; cost basis
for n>=5). Coefficients in Q(theta), theta^3=2."""
import sympy as s
from functools import lru_cache
th=s.Symbol('theta')
def red(e): return s.expand(s.rem(s.expand(e),th**3-2,th))
X=s.symbols('s0:26')
pc=s.zeros(26,1)
for line in open('cubic0111.csv'):
    i,j,k,l,c=map(s.Rational,line.split()); pc[i]+=c*X[j]*X[k]*X[l]
a={16:1,21:3,24:1}
av=[s.Rational(a.get(n,0)) for n in range(26)]
J=pc.jacobian(X).subs(dict(zip(X,av)))
piv=J.rref()[1]; Jpp=J.extract(list(piv),list(piv))
def jsolve(rows):
    r=[s.Rational(rows.get(i,0)) for i in range(26)]
    sol=Jpp.LUsolve(s.Matrix([r[i] for i in piv])); d=[0]*26
    for k,i in enumerate(piv): d[i]=sol[k]
    assert J*s.Matrix(d)==s.Matrix(r); return d
def vec(dct): return [s.sympify(dct.get(n,0)) for n in range(26)]
b=vec({18:3,20:4,2:s.Rational(3,2)*th,4:s.Rational(3,2)*th,7:-s.Rational(15,4)*th**2,17:-s.Rational(3,2)*th**2})
c0=jsolve({13:-170,15:26,23:8,25:104}); c1=jsolve({13:60,15:-9,23:-3,25:-36})
c=[c0[n]+th*c1[n] for n in range(26)]
d0=jsolve({1:28,7:-8,17:20,22:-28}); d2=jsolve({1:-9})
d=[d0[n]+th**2*d2[n] for n in range(26)]
def coord(u):
    t=list(u); t[9]+=u[11]; t[10]+=u[8]; t[21]-=3*u[24]; return t
def coeff(n,j,vecs):
    path={3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat')
    vv=[av]+vecs
    if n>=5: vv=list(map(coord,vv))
    @lru_cache(None)
    def entry(m,t):
        if not m: return int(t==0)
        return s.expand(sum(vv[l][m[0]]*entry(m[1:],t-l) for l in range(min(t+1,len(vv))) if vv[l][m[0]]))
    out=[0]*26
    for row in open(path):
        i,*m,cf=row.split()
        val=entry(tuple(map(int,m)),j-n)
        if val: out[int(i)]+=s.Rational(cf)/(1 if n==3 else 12**n)*val
    return [red(o) for o in out]
def residual(j,vecs):
    tot=[0]*26
    for n in range(4,j+1):
        cc=coeff(n,j,vecs); tot=[t+u for t,u in zip(tot,cc)]
    cb=coeff(3,j,vecs)
    return [red(t-u) for t,u in zip(tot,cb)]
def nz(v): return [(i,e) for i,e in enumerate(v) if e!=0]
print('order 4 (b only):',nz(residual(4,[b])))
print('order 5 (b, no repair):',nz(residual(5,[b])))
print('   mine: k=0 (13,-170),(15,26),(23,8),(25,104); k=1 (13,60),(15,-9),(23,-3),(25,-36)')
print('order 5 (b, c):',nz(residual(5,[b,c])))
print('order 6 (b, c, no d):',nz(residual(6,[b,c])))
print('   mine: k=0 (1,28),(7,-8),(17,20),(22,-28); k=2 (1,-9)')
r7=residual(7,[b,c,d])
print('order 7 (b,c,d):',nz(r7))
mine={3:'-4593*theta**2/8 + 9*theta/2 + 228',5:'1365*theta**2/8 + 9*theta/2 - 116',8:'159/2',10:'177/2',12:'7',14:'-2',16:'-81*theta**2/2',19:'-63*theta**2/2',21:'59*theta**2/2 - 4*theta - 32/3',24:'-210*theta**2 + 12*theta + 32'}
mv=[s.sympify(mine.get(i,0)).subs(s.Symbol('theta'),th) for i in range(26)]
diff=[red(x-y) for x,y in zip(r7,mv)]
print('A tables minus B streamed rows:',nz(diff))
print('<a,R7> from tables:',red(r7[16]+3*r7[21]+r7[24]))
