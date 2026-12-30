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
case('three local heights, empty at 1, F=2, pending=0','(= a 1) (= b 2) (= c 0) (= (- b a) 1) (= (- c a) (- 1)) (= (- a b) (- 1)) (= (- a c) 1)','sat')
case('cannot branch on two heights','(= (- b a) 1) (= (- c a) (- 1)) (or (= a b) (= a c) (= b c))')
case('bounded lag on closed path','(= (- (* 2 a) b) (- c c)) (not (= b (* 2 a)))')
for n in (1,3,5,7,9,11):
    case('odd cycle length %d'%n,f'(= (* 2 a) {n})',domain='Int')
for i in range(8):
    a,b,d=(i>>2,i>>1&1,i&1)
    case('gap pair witness %d%d%d'%(a,b,d),f'(= a {a}) (= b {b}) (= d {d}) (= e (+ 2 (- b a))) (= f (+ 2 (- d b))) (= (+ e f) {4+d-a})','sat','Int')
case('two long gaps impossible','(>= a 0) (<= c 1) (= (+ 2 (- b a)) 3) (= (+ 2 (- c b)) 3)')
case('iid can realize two long gaps','(= a 0) (= b 1) (= c 0) (= d 1) (= (+ 2 (- b a)) 3) (= (+ 2 (- d c)) 3)','sat')
case('two identical successive gaps can hide fresh offsets','(= a 0) (= b 0) (= c 0) (= (+ 2 (- b a)) 2) (= (+ 2 (- c b)) 2)','sat')
case('nonnegative branch coefficients','(>= a (- 1)) (<= a 1) (or (< (+ 1 a) 0) (< (- 1 a) 0))')
case('frozen low contact floor','(>= a 79900) (<= b 5178000000) (>= c 0) (<= c (/ 61 100)) (<= (+ (* a a) (* c c)) (* 2 b c))')
case('fixed response incompatible with no damping','(> a 0) (= b 0) (<= (+ (* a a) (* b b)) (* 2 c b))')
case('weak transfer squared norm','(= (- a (* b c c)) d) (= (+ b (* a c c)) e) (not (= (* (+ (* a a) (* b b)) (+ 1 (* c c c c))) (+ (* d d) (* e e))))')
case('iid first interval matched','(= a (/ 1 4)) (= b (/ 1 2)) (= c (/ 1 4)) (= (+ a (* 2 b) (* 3 c)) 2)','sat')
case('echo one-bit lag escape','(= a 1) (= b 0) (= c a) (= (+ 2 (- b a) 2 (- c b)) 4)','sat')
case('positive diffusion for two independent references','(>= a 0) (<= a 1) (< (+ (* a a) (* (- 1 a) (- 1 a))) (/ 1 2))')
case('shared clock variance vanishes','(= a 1) (= (+ (* a (- 1 a)) (* (- 1 a) (- 2 a))) 0)','sat')
case('quarter variance requires high sharing','(<= a (/ 3 4)) (<= (* 2 (- 1 a)) (/ 1 4))')
case('ABAB mass difference sign','(<= (/ 811 8192) (/ 193 2048))')
case('eight-label TV check','(not (= (- (/ 8719485 16777216) (/ 57435 131072)) (/ 1367805 16777216)))')
print(counts)
