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
case('two-pulse ceiling','(<= a 1) (= (* b 2) 1) (> (* 4 a b b) 1)')
case('profiled common visibility','(= (* 5 a) 4) (= (* 5 a) (* 2 2))','sat')
case('repeat kick visibility','(= (* 4 a) 3) (= b (- 1 a)) (= (- a b) (/ 1 2)) (= (+ a b) 1)','sat')
case('projective positive wear','(> a 0) (< a 1) (= (+ (* 2 a) (* a a)) (* 3 a))')
case('arbitrary filter','(<= (- 1) a) (<= a 1) (<= 0 b) (<= (* 56 b) 45) (> (* b (+ 1 (* (/ 2 5) a))) (+ 1 (/ a 8)))')
for rate in (24,71,50,42,66,63,44,43):
    r=F(rate,100)
    u,v=r*F(56,45),r*F(24,35)
    assert 0<=u<=1 and 0<=v<=1 and (9*u+7*v)/16==r and (9*u-7*v)/16==r*F(2,5)
    case(f'filter-{rate}',f'(= a {frac(u)}) (= b {frac(v)}) (= (+ (* 9 a) (* 7 b)) (* 16 {frac(r)})) (= (- (* 9 a) (* 7 b)) (* 16 {frac(r)} (/ 2 5)))','sat')
for n in range(2,9):
    for k in (2,4):
        target=sum(F(2*(n-d),k**d) for d in range(1,n))
        terms=' '.join(f'(/ {2*(n-d)} {k**d})' for d in range(1,n))
        case(f'order-{n}-{k}',f'(= a (+ 0 {terms})) (distinct a {frac(target)})')
for k in range(1,17):
    # a occupied rung, b occupied adjacent rung, c total span.
    terms=f'(>= a {k}) (= b (+ a 1)) (<= b (- c {k}))'
    case(f'width-{k}',terms+f' (< c {2*k+1})',domain='Int')
    case(f'attain-{k}',terms+f' (= a {k}) (= c {2*k+1})','sat','Int')
    case(f'alias-{k}',f'(<= (- {k}) a {k}) (<= (- {k}) b {k}) (= (- a b) (* c {2*k+1})) (distinct a b)',domain='Int')
    case(f'lag-{k}',f'(= (* a {2**k}) 1) (distinct (* a a {4**k}) 1)')
case("edge excitation","(= (* 2 a) 1) (= (* 2 b) a) (distinct (* 4 b) 1)")
case("no exact return on X","(= a b) (= a (+ b 1))")
case("two stabilizers","(<= (+ (* a a) (* b b)) 1) (<= (+ (* c c) (* d d)) 1) (> (+ (* a d) (* b c)) 1)")
for a in (0,1):
    for b in (0,1):
        case(f'bus-{a}{b}',f'(>= c 0) (<= c 2) (= d (+ c {a})) (= e (- d {a})) (= f (* {b} (- d e))) (or (> d 3) (distinct c e) (distinct f {a*b}))',domain='Int')
for t,n,d in [(160,9,16),(206,3,4)]:
    from math import comb
    for j in [t-1,t]:
        m=sum(comb(256,i)*n**i*(d-n)**(256-i) for i in range(j,257))
        cmp='>' if j==t else '<='
        case(f'tail-{t}-{j}',f'({cmp} (* 40 {m}) {d**256})',domain='Int')
if '--queries' not in sys.argv: print(counts)
