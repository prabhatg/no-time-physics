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
from itertools import product
from math import comb
case('negative cut vector','(= b (/ (- (+ 1 a)) 2)) (>= (+ a (* 2 b)) 0)')
case('blocked scalar','(distinct a 0) (<= (* a a) 0)')
case('odd competitor','(= a (- 1)) (= b 1) (= (* a a) (* b b)) (distinct a b)','sat')
case('orientation bias','(= a b) (distinct (- (* a c) (* b c)) 0)')
case('missing current permits bias','(= a 1) (= b 0) (= c 1) (distinct (- (* a c) (* b c)) 0)','sat')
case('curvature enclosure','''(> a 0) (> b 0) (> d 0) (< d c) (< c 1)
(= e (+ (/ (* a c) 6) (* b (+ (/ 1 4) (/ c 12)))))
(= f (- (+ (* a (+ (/ c 45) (/ d 30))) (* b (+ (/ 1 48) (/ (* 29 c) 720) (/ d 20))))))
(or (<= e 0) (<= (* 3 f) (- e)) (>= (* 12 f) (- e)))''')
case('Bessel pair','(< a b) (> c 0) (> d 0) (>= (* (- b a) (- (+ 1 a) (+ 1 b)) c d) 0)')
case('selecting faster link','(< a b) (< b 1) (>= (* (- 3 a) a) (* (- 3 a) b))')
case('wave slower','(> a b) (> b 0) (= (* a c c) b) (>= c 1)')
case('wave faster','(> a b) (> b 0) (= (* b c c) a) (>= c 0) (<= c 1)')
case('magnetic matching rival','(= a 2) (= b 1) (= c 1) (= a (+ b c))','sat')
case('four tastes','(>= a 1) (< (* 4 a) 4)',domain='Int')
case('OPAL conservative','(>= a 2) (<= (* a 4 9368) 59330)',domain='Int')
case('plaquette kick','(= a (/ 1 4)) (distinct (- 1 (* 2 (- a (/ (* a a) 2)))) (/ 9 16))')
# All 16 corners × 16 ordered axis pairs. One-step staggered shifts.
for bits in product([0,1],repeat=4):
    for i,j in product(range(4),repeat=2):
        def sign(v,d):return (-1)**sum(v[d+1:])
        def step(v,d):return [b^(k==d) for k,b in enumerate(v)]
        p=sign(bits,i)*sign(step(bits,i),j)
        q=sign(bits,j)*sign(step(bits,j),i)
        case(f'shift {bits} {i} {j}',f'(= a {p}) (= b {q}) (distinct a (* b {1 if i==j else -1}))',domain='Int')
# Exact harmonic at maximum one-link modulation
for n in range(33):
    s=comb(2*n,n)
    t=comb(2*n,n+1)
    case(f'harmonic {n}',f'(= a {s}) (= b {t}) (distinct (* a {n}) (* b {n+1}))',domain='Int')
# 6 cube faces, principal angles in units of pi/4
for q in range(-3,4):
    case(f'cube current {q}',f'(= (+ a b c d e f) {8*q}) (< (* 6 (+ (* a a) (* b b) (* c c) (* d d) (* e e) (* f f))) {64*q*q})')
if '--queries' not in sys.argv: print(counts)
