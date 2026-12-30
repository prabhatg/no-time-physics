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
case('clock bigger than joint is necessary','(>= a 0) (>= b 0) (>= c 0) (>= d 0) (= (+ a b c d) 1) (= e (+ a b)) (> a e)')
case('local cone ratio','(> a 0) (> b 0) (= (* b c) a) (not (= (/ (* b c) a) 1))')
case('unit ruler with private openings','(> a 0) (< a 1) (= b (* a a)) (= b a)')
case('one endpoint means no spatial scale','(= a (/ 4 5)) (= b a) (= (/ a b) 1)','sat')
case('two endpoints','(= a (/ 4 5)) (= b (* a a)) (= (/ a b) (/ 5 4))','sat')
case('positive lapse slower toward compact source','(> a b) (> b 0) (> c 0) (<= (* c a) (* c b))')
case('gamma overlap conflict outward-rounded','(>= a (/ 99996 100000)) (= a (- 1 b)) (>= c (/ 799 1000)) (<= c b)')
case('gamma without monotonicity','(= a 1) (= b 0) (= c 1) (= a (- 1 b))','sat')
case('three common-parent readers incompatible','(>= a (/ 799 1000)) (>= b (/ 799 1000)) (<= c (/ 4 100000)) (<= (+ a b) (+ 1 c))')
case('same-load triangle smoothness','(>= a (/ 799 1000)) (<= (- a b) (/ 59 100)) (<= c (/ 4 100000)) (<= (+ a b) (+ 1 c))')
case('triangle saturates','(= a (/ 1 2)) (= b (/ 1 2)) (= c 0) (= (+ a b) (+ 1 c))','sat')
case('shared label triple two assemblies zero triple','(= a (/ 1 2)) (= b 0) (>= (- a b) 0) (>= (+ 1 b (- (* 2 a))) 0)','sat')
case('shared label triple two assemblies nonzero','(= a (/ 1 2)) (= b (/ 1 2)) (>= (- a b) 0) (>= (+ 1 b (- (* 2 a))) 0)','sat')
case('wrong phase mismatch','(= a (- c d)) (= b (- c d)) (not (= (+ a b) (* 2 (- c d))))')
case('nonzero phase unavoidable if unequal openings','(> a b) (> c 0) (= (* (- a b) c) 0)')
case('short memory lag bound','(>= a 0) (<= a (/ 7 10000000000)) (<= b 500000000) (<= (- 1 (* (+ (* 2 b) 1) a)) (/ 21 100))')
case('Ramsey and echo cannot both lose variance','(> a 0) (= (+ b c) (* 4 a)) (< b (* 2 a)) (< c (* 2 a))')
case('three clocks two-layer averaging','(>= a 0) (<= a (/ 1 1000000)) (>= b (- (- (/ 1 2)) a)) (<= (+ 1 b) (/ 21 100))')
case('filtering cannot save high yield','(>= a (/ 49 10000)) (>= b (/ 1 1000000)) (<= (* a b) (/ 31 10000000000000))')
case('history preserving real signal','(= a 1) (= b 1) (= c 0) (= (+ a c) b)','sat')
case('integer count spread support','(>= a 0) (< (* a a) a)',domain='Int')
case('independent tapes versus one translated tape','(= a 0) (= b 1) (= c 1) (= d 0) (= (+ a b) (+ c d))','sat')
case('independent three-layer equal totals','(= a 1) (= b 0) (= c 0) (= (+ a b c) (+ b c a)) (= (+ c a b) 1)','sat')
case('common dilution of missing records','(> a 0) (< a 1) (> b 0) (not (= (/ (* b a) a) b))')
case('echo-preserving phase with equal potential','(= a 3) (= b 3) (= (- a b) 0)','sat')
case('opposite sweeps cannot both share most tags','(<= (+ a b) 1) (> a (/ 1 2)) (> b (/ 1 2))')
print(counts)
