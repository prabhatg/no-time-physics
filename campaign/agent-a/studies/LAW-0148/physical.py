"""Adversarial controls for formal lifting and observable discrimination."""
import sympy as sp
import z3 as z

x,h,d,u,v,t,s,r=sp.symbols('x h d u v t s r')
Y=sp.Matrix(sp.symbols('Y1 Y2 Y11 Y12'))
Z=sp.Matrix(sp.symbols('Z0:11'))
M=sp.Matrix([[-549,-276,-148,111],[-276,-549,148,-111],
             [-148,148,-96,72],[111,-111,72,-54]])/275
e=sp.Matrix([1,1,0,0])
n=sp.Matrix([0,0,sp.Rational(3,4),1])
assert M.rank()==3 and M*e==-3*e and M*n==sp.zeros(4,1)
print("block rank",M.rank(),"eigenvalue -3 and null direction checked")
W=x**2*Z.dot(Z)/2+x**3*u*v+18*x**6*h+x**4*Y.dot(M*Y)/2+x**2*Y.dot(e)*h**2
hidden=-18*h*Y[3]**2*d**2
args=[x,h,d,u,v,*Y,*Z,*sp.symbols('flat0:6')]
assert len(args)==26
a={w:int(w==x) for w in args}
bounded={w:w*t**2 for w in args}
bounded[x]=t
def grad(F):
    return sp.Matrix([sp.diff(F,w) for w in args])
def vanish(expr): return sp.expand(expr)==0
assert all(sp.expand(q.xreplace(bounded)).coeff(t,i)==0
           for q in grad(hidden) for i in range(8))
assert sp.expand(sp.diff(hidden,x).xreplace(bounded)).coeff(t,7)==0
print("hidden term vanishes through all seven orders")
for model,F in enumerate([W,W+hidden]):
    f=grad(F)
    def part(q,j): return sp.expand(q.xreplace({w:w*t for w in args})).coeff(t,j)
    J=f.applyfunc(lambda q:part(q,3)).jacobian(args).xreplace(a)
    K=sp.Matrix.hstack(*J.nullspace())
    L=f.applyfunc(lambda q:part(q,4)).jacobian(args).xreplace(a)
    assert J.rank()==11 and (K.T*L*K).rank()==2
    ident=x*sp.diff(F,x)-sum(w*sp.diff(F,w) for w in Z)-3*u*sp.diff(F,u)
    ident-=2*sum(w*sp.diff(F,w) for w in Y)-2*d*sp.diff(F,d)
    assert vanish(ident-108*x**6*h)
    # Exact critical equation in H once H=0 is known
    assert vanish(sp.diff(F,h).subs(h,0)-18*(x**6-model*Y[3]**2*d**2))
    solution={w:0 for w in args}
    solution.update({x:t,h:-3*r**2*t**2/2,Y[0]:3*r*t**2/2,Y[1]:3*r*t**2/2})
    reduced=f.xreplace(solution).applyfunc(lambda q:sp.rem(q,r**3-2,r))
    assert reduced[0]==-162*r**2*t**7 and not any(reduced[1:])
    print("model",model,"ranks",J.rank(),(K.T*L*K).rank(),"radial",reduced[0])
    cusp={w:0 for w in args}
    cusp.update({x:s**2,d:s**3,**dict(zip(Y,n*s**3))})
    res=f.xreplace(cusp).applyfunc(sp.expand)
    assert res[1]==(1-model)*18*s**12 and not any(res[:1]+res[2:])
    print("cusp nonzero rows",res.todok())

def slope(l,q,c): return (3*(q+c),3*(l+q),3*(l+c))
def mean(b): return sp.Rational(b[1]+b[2],2)-b[0]
high,mixed,strict,pure=[slope(*p) for p in [(6,4,4),(5,2,2),(4,3,3),(6,3,3)]]
for b in [high,mixed,strict,pure]:
    print("slopes",b,"contrast",mean(b),"change",mean(b)-mean(high))
assert [mean(b) for b in [high,mixed,strict,pure]]==[6,9,3,9]
def overlap(one,two,budget,free_shift=True):
    err,shift=z.Reals('error shift')
    slv=z.Solver()
    slv.add(err>=0,budget(err))
    if not free_shift: slv.add(shift==0)
    for i,j in zip(one,two):
        slv.add(i-j+shift<=2*err,i-j+shift>=-2*err)
    return slv.check()
for tag,b,c,lim,free in [('mixed vs strict',mixed,strict,z.RealVal('3/2'),True),
                         ('mixed vs pure, calibrated',mixed,pure,3,False)]:
    near=overlap(b,c,lambda e:e<lim,free)
    edge=overlap(b,c,lambda e:e==lim,free)
    assert near==z.unsat and edge==z.sat
    print(tag,'below and at bound',near,edge)
assert overlap(mixed,pure,lambda e:e==0)==z.sat
print('mixed vs pure, unknown common shift, exact overlap sat')
