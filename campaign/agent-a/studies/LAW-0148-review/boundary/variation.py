"""Exact second jets of the bundle equation for nine shape directions."""
from obstruction import Model, Span, Q, add, sign, mon, basis, compute, char, H, cech, closed, mul
from itertools import combinations_with_replacement
import sys
from sympy import Matrix, zeros, symbols, factor

def combine(chains, coeffs):
    result = {}
    for v,c in zip(chains,coeffs):
        if c:
            add(result,v,Q(c))
    return result

def derivative(row, indices):
    op = Model((0,0,0,0))
    op.D = []
    op.eq = {1 << (row-10): [(mon(*indices), 1)]}
    for i in indices:
        powers = list(indices)
        powers.remove(i)
        op.D.append((2+i,row,0,mon(*powers),Q(1,3) if row < 12 else 1))
    return op

def parameters(model):
    fields = {'X0':(10,[0,2,3]), 'X1':(10,[1,2,3]),
              'Y0':(11,[4,6,7]), 'Y1':(11,[5,6,7])}
    for i,j in [(0,0),(0,1),(1,0),(2,2),(3,3)]:
        fields[f'b{i}{j}']=(12,[i,j+4])
    _, dec = compute(model, False)
    test = Span()
    for name,(row,indices) in fields.items():
        rem,v = dec[1].reduce({(-1,row,0,mon(*indices)):1},{})
        assert not rem and all(char(k)==0 for k in v)
        assert test.push(v,{}) is None, name
    return {n:derivative(*pair) for n,pair in fields.items()}

class Base:
    def lift(self,chain):
        return combine([self.M.transfer(u,True) for u in chain],chain.values())

    def __init__(self,f):
        self.M = Model(tuple(map(int,f)))
        self.pars = parameters(self.M)
        reps,self.dec = compute(self.M,True)
        self.A = [self.lift(v) for u,v in reps[1].items() if not char(u)]
        self.cols = [u for u in reps[2] if not char(u)]
        self.image = Span()
        for u in basis(True)[1]:
            if not char(u):
                self.image.push(self.M.transfer(u),{u:-1})

    def coord(self,w):
        closed(self.M,w)
        rem,v = self.dec[2].reduce(self.M.retract(w),{})
        assert not rem and set(v).issubset(self.cols)
        return Matrix([v.get(i,0) for i in self.cols])

    def solve(self,v):
        closed(self.M,v)
        rem,coeffs = self.image.reduce(self.M.retract(v),{})
        assert not rem
        z = self.lift(coeffs)
        part = v
        for j in range(7):
            h = H(part)
            if not h:
                break
            add(z,h,sign(j))
            part = self.M.delta(h)
        boundary = cech(z)
        add(boundary,self.M.delta(z))
        assert boundary == v
        return z

def run(f):
    base = Base(f)
    def first(op):
        return Matrix.hstack(*(base.coord(op.delta(a)) for a in base.A))
    K = {name:first(op) for name,op in base.pars.items()}
    for name,mat in K.items():
        print('kappa',name,'rank',mat.rank(),'entries',mat.todok())
    zero = 'b00' if f=='0111' else 'b33'
    assert K[zero].rank()==8
    sets = [[16],[12,13,16,17],[18,19,22,23]] if f=='0111' else [[12,13,15,16],[17,18,20,21]]
    n = len(base.A)
    for ix in sets:
        vec = Matrix([int(i in ix) for i in range(n)])
        a = combine(base.A,vec)
        assert not mul(a,a)
        L = Matrix.hstack(*(k*vec for k in K.values()))
        print('set',ix,'L rank',L.rank(),'entries',L.todok())
        U = Matrix.hstack(*L.nullspace())
        print('tangent columns',U.tolist())
        ops = list(base.pars.values())
        def vary(v,col):
            return combine([ops[j].delta(v) if x else {} for j,x in enumerate(col)],col)
        lifts = [base.solve(vary(a,col)) for col in U.columnspace()]
        for i,z in enumerate(lifts):
            w = mul(a,z)
            add(w,mul(z,a))
            obs = base.coord(w)
            if any(obs):
                print('eps*t^2 obstruction before correction',i,obs.todok())
        sym = symbols('u0:'+str(U.cols))
        R = zeros(n,1)
        for i,j in combinations_with_replacement(range(U.cols),2):
            w = vary(lifts[i],U[:,j])
            if i!=j:
                add(w,vary(lifts[j],U[:,i]))
            R += base.coord(w)*sym[i]*sym[j]
        print('eps^2*t source (L acceleration coeff = source)',{r:factor(R[r]) for r in range(n) if R[r]!=0})
        print('fixed representative residual modulo L',[factor((e.T*R)[0]) for e in L.T.nullspace() if (e.T*R)[0]!=0])
if __name__=='__main__':
    run(sys.argv[1])
