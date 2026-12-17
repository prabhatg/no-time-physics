"""Exact channel algebra and numerical electric / Gaussian controls."""
from math import asinh, exp, log, pi, sin, isclose
from itertools import product
from collections import Counter
import z3 as z
import sympy as s

print('z3',z.get_version_string(),'sympy',s.__version__)
def prove(name, *terms):
    solver = z.Solver()
    solver.add(*terms)
    ans = solver.check()
    print(name, ans)
    assert ans == z.unsat

# Conditional all-width LP for E_R-normalized segment costs. At the
# optimum only B = 0 or B = 1 is needed. No width products in SMT.
A,B,C,u = z.Reals('A B C u')
prove('endpoint deficit u impossible', A>=0,B>=0,C>=0,A+B>=1,B+C>=1,
      u>=0,u>=1-B,u<=A,u<=C,B+u<1)
# Show existence by explicit max(0,1-B)
v = z.If(B<1,1-B,0)
prove('canonical split fails', A>=0,B>=0,C>=0,A+B>=1,B+C>=1,
      z.Or(v>A,v>C,v<0,v>1,B<1-v))
# Triality under independent centers and the residual diagonal center
j,k=z.Ints('left right')
prove('neutral direct has shortcut charge',(j-1)%3==0,(k+1)%3==0,
      j%3==0,k%3==0)
prove('one F from arbitrary through-only powers',(j+k)%3==0,
      (j-1)%3==0,k%3==0)
# Verify the dimension denominator in the adjoint gap inequality
a,b=z.Ints('a b')
prove('nontrivial SU3 dimension below 3',a>=0,b>=0,a+b>0,
      (a+1)*(b+1)*(a+b+2)<6)

t=s.symbols('t')
for name,weights,w in [('unit',(1,),(1,)),('singlet',(1,1,-2),(1,1,1)),
                       ('octet',(1,1,-2),(1,1,-2))]:
    g = sum(c*s.sin(n*t) for c,n in zip(w,weights))
    print(name,s.series(g,t,0,6))
    assert g.diff(t).subs(t,0)=={'unit':1,'singlet':0,'octet':6}[name]
    if name=='singlet':
        assert g.diff(t,3).subs(t,0)==6
        print('even',s.series(sum(1-s.cos(n*t) for n in weights),t,0,6))

for L in (4,6):
    ks = list(product(range(L),repeat=2))
    def e(p):
        return 2*asinh(sum(sin(pi*n/L)**2 for n in p)**.5)
    for p in [(1,0),(1,1)]:
        out = []
        for N in (1,2,3):
            levels = []
            for prefix in product(ks[1:], repeat=N-1):
                last = tuple((p[i]-sum(q[i] for q in prefix))%L for i in (0,1))
                if last==(0,0): continue
                # Reader on a y link has a difference on each leg
                ps=prefix+(last,)
                if all(q[0] for q in ps):
                    levels.append((sum(map(e,ps)),ps))
            energy,modes=min(levels)
            out.append((round(energy,7),modes))
        print('Gaussian y link L,p', L,p, out)

def f(R):
    a,b=R
    return Counter((i,j) for i,j in [(a+1,b),(a-1,b+1),(a,b-1)] if min(i,j)>=0)

def fb(R):
    return Counter({(j,i):n for (i,j),n in f(R[::-1]).items()})

def octet(R):
    prod=sum((fb(S) for S in f(R)),Counter())
    return prod-Counter([R])

def dim(R):
    a,b=R
    return (a+1)*(b+1)*(a+b+2)//2

vac=(0,0)
for R in product(range(9),repeat=2):
    for mult,d in ((f,3),(fb,3),(octet,8)):
        assert sum(n*dim(S) for S,n in mult(R).items())==d*dim(R)
print('SU3 tensor dimension checks', 3*81)
assert f((0,1)) == Counter([vac,(1,1)])
assert fb((1,0)) == f((0,1))
assert (1,0) in f((1,1))

for m in (.1,.4):
    h=8*asinh(m/2)
    F=h+log(3)
    D=2*h+log(8)
    print('m U1 F adj 2F-adj',*(round(v,9) for v in (m,h,F,D,2*F-D)))
    for label,eps,fuse,dual,reps,E in [
        ('U1',lambda R:abs(R)*h, lambda R:[R+1],lambda R:[R-1],range(-8,9),h),
        ('F',lambda R:sum(R)*h+log(dim(R)),f,fb,product(range(9),repeat=2),F),
        ('8',lambda R:sum(R)*h+log(dim(R)),octet,octet,product(range(9),repeat=2),D)]:
        triples=[(eps(X),eps(Y),eps(Z)) for X in reps for Y in fuse(X) for Z in dual(Y)]
        assert all(min(X+Y,Y+Z)>=E-1e-12 for X,Y,Z in triples)
        n=count=0
        for W in (2,3,4,6,8,12):
            for x in range(1,W):
                single=min(x*X+(W-x)*Y for X,Y,_ in triples)
                assert isclose(single,min(x,W-x)*E)
                n+=1
                for y in range(x+1,W):
                    d=y-x
                    pair=min(x*X+d*Y+(W-y)*Z for X,Y,Z in triples)
                    assert isclose(pair,min(d,W-d)*E)
                    count+=1
        print(label, 'triples singles pairs',len(triples),n,count)
    for W in (2,3,4,6,8,12):
        if W==2:
            print("W=2 through and relative F gap", round(W*F,7), round(2*W*F,7), "no distinct interior pair")
            continue
        print('W, through F gap, relative gap, extreme pair direct and minimized',
              W, *(round(v*F,7) for v in (W,2*W,W-2,min(W-2,2))))
    x,y=1,2
    print('two left strings at 1,2. separated / same column singlet / octet')
    print(*(round(v,8) for v in ((x+y)*F,(y-x)*F,(y-x)*F+x*D)))
    for step in (1,2,3):
        w=exp(-step*x*D)
        print('step, normalized product singlet fraction', step, round(1/(1+8*w),8))
