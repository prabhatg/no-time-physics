"""SMT-LIB reals/integers via the Z3 C API. All SAT cases use pinned witnesses."""
import ctypes as c
import sys
from fractions import Fraction as F
z=c.CDLL("libz3.so.4")
def api(name,ret,*arg):
    f=getattr(z,"Z3_"+name)
    f.restype,f.argtypes=ret,arg
    return f
P,B=c.c_void_p,c.c_char_p
if '--version' in sys.argv:
    print(api('get_full_version',B)().decode())
    raise SystemExit
cfg=api('mk_config',P)()
ctx=api('mk_context',P,P)(cfg)
run=api('eval_smtlib2_string',B,P,B)
counts={'sat':0,'unsat':0}
def case(label,terms,expected='unsat',domain='Real'):
    names='a b c d e f g h i j'.split()
    query='(reset) (set-option :timeout 5000) '+''.join(f'(declare-const {x} {domain})' for x in names)
    query+=f'(assert (and {terms})) (check-sat)'
    if '--queries' in sys.argv: print('; '+label+'\n'+query)
    r=run(ctx,query.encode()).decode().strip()
    assert r==expected,(label,query,r)
    counts[r]+=1
    if '--queries' not in sys.argv: print(label,r)
def frac(q):
    return f'(/ {q.numerator} {q.denominator})'
# a,b are crossing parities, c is the inversion parity. Explicit
# transitions T_A(a,b,c)=(1-a,b,c xor b), T_B(a,b,c)=(a,1-b,c).
from itertools import product
from math import comb
def step(t,x):
    a,b,m=t
    return (1-a,b,m^b) if x=='A' else (a,1-b,m)
def end(t,word):
    for x in word: t=step(t,x)
    return t
states=list(product(range(2),repeat=3))
def enc(t): return 4*t[0]+2*t[1]+t[2]
goal=(0,0,1)
words=[''.join(w) for n in range(5) for w in product('AB',repeat=n)]
for t in states:
    w=next(w for w in words if end(t,w)==goal)
    # Check the unique preimage of the success state for that suffix.
    x,y,z='a','b','c'
    for letter in w:
        if letter=='A': x,z=f'(- 1 {x})',f'(mod (+ {z} {y}) 2)'
        else: y=f'(- 1 {y})'
    domain='(<= 0 a 1) (<= 0 b 1) (<= 0 c 1)'
    goaltest=f'(= {x} 0) (= {y} 0) (= {z} 1)'
    pin=f'(= a {t[0]}) (= b {t[1]}) (= c {t[2]})'
    case(f'accept-{t}-{w}',f'{domain} {goaltest} {pin}','sat','Int')
    case(f'unique-{t}-{w}',f'{domain} {goaltest} (not (and {pin}))',domain='Int')
    for h in 'AB':
        assert step(step(t,h),h)==t
for m in range(8):
    # All parity states reachable on the alternating eight-cycle.
    t=end((0,0,0),'ABABABAB'[:m])
    assert len({end((0,0,0),'ABABABAB'[:i]) for i in range(8)})==8
    assert (m==4)==(t==goal)
for n in range(1,13):
    # Independent integer encoding in time order. Track binary Pauli carrier
    # value d, sign e, and commuting counts a,b,c with occupied probe controls.
    # Declare external inputs by separate symbols to avoid growing term depth.
    for u,v in product(range(2),repeat=2):
        terms=['(<= 0 d 1)']
        decl='(declare-const d Int)'
        a,b,m,j,k='0','0','0','d','0'
        for i in range(n):
            x=f'x{i}'
            decl+=f'(declare-const {x} Int)'
            terms.append(f'(<= 0 {x} 1)')
            # x=1 is A, x=0 is B. Use explicit (piecewise linear) choices.
            vals=[f'(ite (= {x} 1) (- 1 {a}) {a})',f'(ite (= {x} 0) (- 1 {b}) {b})',
                  f'(ite (and (= {x} 1) (= {b} 1)) (- 1 {m}) {m})',
                  f'(ite (= {x} {1 if u else 2}) (- 1 {j}) {j})',
                  f'(ite (and (= {x} {0 if v else 2}) (= {j} 1)) (- 1 {k}) {k})']
            a,b,m,j,k=names=[f'{l}{i}' for l in 'abmjk']
            for name,val in zip(names,vals): decl+=f'(define-fun {name} () Int {val})'
        # The stronger prefix statement compares two parity counters.
        terms+= [f'(= {a} 0)',f'(= {b} 0)',f'(or (distinct {j} d) (distinct {k} {m if u*v else 0}))']
        cmd='(reset) (set-option :timeout 30000) '+decl+'(assert (and '+' '.join(terms)+')) (check-sat)'
        if '--queries' in sys.argv: print(cmd)
        r=run(ctx,cmd.encode()).decode().strip()
        assert r=='unsat',(n,u,v,r)
        counts[r]+=1
        if '--queries' not in sys.argv: print('closed',n,u,v,r)
# Integrated real no-click covariance multiplied by 8r, s = sqrt(2).
R,S='a','b'
K=[['0']*5 for _ in range(5)]
for i,h in enumerate(['b','1','1','b']):
    K[i+1][i],K[i][i+1]=h,f'(- {h})'
K[4][4]='(- (/ a 2))'
q='(* a a)'
Q=[[f'(+ 8 (* 2 {q}))','(* 2 a b)',f'(- (* b {q}))','(- (* 2 a b))','0'],
   ['0',f'(+ 8 (* 3 {q}))','(* 4 a)',f'(- {q})','(- (* 2 a b))'],
   ['0','0',f'(+ 8 (* 2 {q}))','(* 4 a)','0'],
   ['0','0','0',f'(+ 8 {q})','(* 2 a b)'],['0','0','0','0','8']]
for i,j in product(range(5),repeat=2):
    if i>j: Q[i][j]=Q[j][i]
for i,j in product(range(5),repeat=2):
    terms=' '.join(f'(* {K[i][k]} {Q[k][j]}) (* {Q[i][k]} {K[j][k]})' for k in range(5))
    case(f'Lyapunov-{i}-{j}',f'(> a 0) (> b 0) (= (* b b) 2) (distinct (+ {terms}) '+('(- (* 8 a))' if i==j==0 else '0')+')')
case('trace',f'(distinct (+ {" ".join(Q[i][i] for i in range(5))}) (+ 40 (* 8 {q})))')
case('mean','(> a 0) (< (* (+ (* a a) 5) (+ (* a a) 5)) (* 20 a a))')
case('weak monitor','(> a 0) (= (* 2 b) (+ b c)) (= c (+ (* 3 a a) 12)) (distinct b (+ (* 3 a a) 12))')
case('leak','(<= (+ (* a a) (* b b) (* c c)) 1) (= (* 4 d) (+ 3 b)) (> (+ (* a a) (* (- (* 4 d) 3) (- (* 4 d) 3))) 1)')
case('tag','(= a 0) (distinct (+ (* (+ 1 a) b) (* (- 1 a) c)) (+ b c))')
case('wide','(<= 0 a (/ 1 4)) (= b (* a a a (- a 2) (- a 2))) (> (* 1024 b) (+ 64 b))')
case('passive','(or (and (> a 0) (< a 2)) (and (> a 4) (< a 6))) (>= (* (- a 6) (- a 4) (- a 2)) 0)')
for n,t,x,y in [(256,206,3,4),(128,76,1,2),(1024,544,1,2)]:
    for j in [t-1,t]:
        m=sum(comb(n,i)*x**i*(y-x)**(n-i) for i in range(j,n+1))
        op='>' if j==t else '<='
        case(f'tail-{n}-{j}',f'({op} (* 40 {m}) {y**n})',domain='Int')
if '--queries' not in sys.argv: print(counts)
