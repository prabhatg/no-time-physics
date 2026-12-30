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
case('positive energy floor','(> a 0) (<= (* a b) c) (> b (/ c a))')
case('finite directed force arbitrarily split','(= a 1000000000000000) (= b (/ 1 a)) (= (* a b) 1)','sat')
case('opposing gross currents','(= a 1000000) (= b (- a 1)) (= (- a b) 1)','sat')
case('independent record capacity','(>= a 0) (>= b 0) (<= (* a b) c) (<= (* c c) d) (> (* a a b b) d)')
case('balanced split upper bound','(= (+ a b) c) (> (* 4 a b) (* c c))')
case('single phasor disk','(<= (+ (* a a) (* b b)) 1) (= c (- 1 a)) (> (+ (* c c) (* b b)) (* 2 c))')
case('unit phasor saturation','(= a (/ 3 5)) (= b (/ 4 5)) (= c (- 1 a)) (= (+ (* c c) (* b b)) (* 2 c))','sat')
case('exact alias with nonzero impulse in turns','(= a 1) (= b 0) (= c 1) (= (* c (- 1 a)) 0) (= (* c b) 0)','sat')
case('angular drift with no jumps allowed','(= a 0) (= b 1) (= c 0) (= (+ a b) 1)','sat')
case('lossless marks with nonzero response','(= a 0) (> b 0) (<= (+ (* a a) (* b b)) (* 2 a c))')
case('one channel and Xu 90 percent response imply loss above 1','(>= a 0) (<= a 1) (>= b 71970) (<= c 2589000000) (<= (* b b) (* 2 c a))')
case('lower endpoint cannot fit in 20 channels','(<= (* a a) (* 20 2589000000 2589000000)) (>= a 11655000000)')
case('21 channels pass necessary capacity only','(= a 11656000000) (<= (* a a) (* 21 2588500000 2588500000))','sat')
case('cubic witness exact endpoints','(<= (* 2 a) 5) (>= (- (* 32 a) 14 24 (* 18 b)) 0) (> (* 3 b) 7)')
case('sharp boundary point','(= a (/ 5 2)) (= b (/ 7 3)) (= (- (* 32 a) 14 24 (* 18 b)) 0)','sat')
case('tolerance five percent','(<= a (/ 51 20)) (<= b (/ 13 20)) (>= c (/ 39 20)) (>= d (/ 59 20)) (>= (- (+ (* 32 a) b) 14 (* 12 c) (* 18 d)) 0)')
case('third restored at 3','(= a 3) (= b 3) (>= (- (* 32 a) 14 24 (* 18 b)) 0)','sat')
print(counts)
