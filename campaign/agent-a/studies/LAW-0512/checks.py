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
from itertools import product,permutations
case('two','(= (+ a b) 1) (= (+ a c) 1) (distinct b c)')
case('cycle','(= (+ a b c) 1) (= (+ a d e) 1) (distinct (- d b) (- c e))')
case('missing','(>= a 0) (>= b 0) (= (- a b) c) (or (> c (+ a b)) (< c (- (+ a b))))')
case('route','(= a 1) (= b 0) (= c 1) (= d 0) (= (- a b) (- c d))','sat')
case('det-ratio','(> a 0) (> b 0) (= (* c a) (* d b)) (distinct (* c a a) (* a d b))')
case('mask','(distinct (+ (* (- (* a a) 1) (- 1)) (* 2 a a)) (+ 1 (* a a)))')
case('gram','(>= a 0) (>= b 0) (>= c 0) (> (* 27 a b c) (^ (+ a b c) 3))')
case('peak','(distinct a 0) (<= (+ (* 12 (^ a 2)) (* (- 3) (^ a 4)) (^ a 6)) 0)')
case('cofactor','(distinct (- (+ (^ (+ (- (* a c) (* b d)) e) 2) (^ (+ (* a d) (* b c) f) 2)) (+ (^ (+ (* a c) (* b d) e) 2) (^ (- (- (* b c) (* a d)) f) 2))) (* (- 4) b (- (* d e) (* c f))))')
case('sink','(> a 0) (= (* a b) c) (distinct (* (+ 1 b) a) (+ a c))')
case('realInput','(= a 1) (= b 1) (= c 0.5) (= d 0) (= e 0) (= f (- 0.5)) (= (+ a b (* 2 d)) (+ a b (* 2 e))) (distinct c f) (<= (* c c) (* a b)) (<= (* f f) (* a b))','sat')
case('suppress','(> a 0) (> b 0) (> c 0) (= (* a (+ 1 b)) c) (>= a c)')
case('survival','(> a 0) (<= b (* 1.0335 a)) (= (* c c a) b) (>= c 1.017)')
case('ladder','(= (* 69.52 a) 72.30) (<= a 1.039)')
case('loss-contrast','(= a 0) (= (* a b) 0) (distinct b 0) (= b 1)','sat')
# Oriented g-cycle. Closed walk with a net nonzero winding is required
# for a nonreal product. Allow idle steps (so the bounded challenge includes shorter paths).
for g in range(3,10):
    for n in range(1,g+1):
        v='abcdefghi'[:n]
        terms=[f'(<= (- 1) {x}) (<= {x} 1)' for x in v]
        s='(+ '+' '.join(v)+' 0)'
        terms+=[f'(= (mod {s} {g}) 0)',f'(distinct {s} 0)']
        if n==g: terms+=[f'(= {x} 1)' for x in v]
        case(f'cycle-{g}-{n}',' '.join(terms),'sat' if n==g else 'unsat','Int')
    for n in range(g+7):
        # a = number of sine terms, b = cosine-minus-identity, c = total edge degree
        terms='(>= a 1) (>= b 0) (= (mod a 2) 1) (>= (+ a b) 2)'
        terms+=f' (>= c {g}) (<= (+ c (* 2 a) (* 4 b)) {n})'
        if n==g+6: terms+=' (= a 1) (= b 1)'
        case(f'strobe-{g}-{n}',terms,'sat' if n==g+6 else 'unsat','Int')
# Quantized π/2 phases on all directed edges of one triangle
for u,v,w in product(range(4),repeat=3):
    k=(u+v+w)%4
    case(f'orientation-{u}{v}{w}',f'(= a {u}) (= b {v}) (= c {w}) (= (mod (+ a b c) 4) {(-k)%4})','sat' if k%2==0 else 'unsat','Int')
if '--queries' not in sys.argv: print(counts)
