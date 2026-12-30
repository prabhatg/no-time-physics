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
case('positive matched unique','(> a 0) (> b 0) (= (+ (* a a) (* b b)) (* 2 a b)) (distinct a b)')
case('wideband cannot erase interval','(> a 0) (= (+ (* b b) (* a a)) (* c c)) (= (* b b) (* c c))')
case('correlated broad states','(= a 3) (= b (- 3)) (= (* a a) (* b b)) (distinct a b)','sat')
case('independent marginals','(= a 3) (= b 2) (distinct (* a a) (* b b))','sat')
case('band identity','(= (+ (* a a) (* b b)) 1) (distinct (+ (* c c a a) (* c c b b)) (* c c))')
case('broadband unique','(> a 0) (> b 0) (= (* b b) (* d d)) (distinct c 0) (= (+ (* 4 a (- a b) c c) (* b b)) (* d d)) (distinct a b)')
case('port timing conflict','(= a 1) (= b 1) (= (* 2 a b c) 1) (= (* a b d) 1) (distinct c d)','sat')
case('carrier energy shared','(distinct (- (+ a c) (+ b c)) (- a b))')
case('dimer polynomial','(= (+ a b) (+ c d)) (= a c) (= (- (* a b) (* e e)) (- (* c d) (* f f))) (> e 0) (> f 0) (or (distinct b d) (distinct e f))')
case('trimer reconstruction','(= (+ a b c) (+ d e f)) (= (+ a b) (+ d e)) (= (* a b) (* d e)) (= (- (* a b c) a c) (- (* d e f) d f)) (or (distinct a d) (distinct b e) (distinct c f))')
case('identical spectra reversal','(= a 1) (= b 2) (= c 2) (= d 1) (= (+ a b) (+ c d)) (= (* a b) (* c d)) (distinct a c)','sat')
case('opposite link twists','(= a 1) (= b (- 1)) (= (* a a) (* b b)) (distinct a b)','sat')
case('dwell shifts cannot cancel cost','(= (* 3 a) 1) (>= (+ (- b (* 2 c c a)) (* c c a)) 0) (< b (* a c c))')
case('assigned phase no dwell','(= a 0) (= b 1) (= c 0) (< (* 3 a) (* (+ b c) (+ b c)))','sat')
case('ratio ceiling','(>= a 0) (<= b c) (= (* d d) (+ a (* g b))) (= (* e e) (+ a (* g c))) (> (* e e b) (* d d c))')
case('detector slower than optimum','(> a 0) (distinct a 2) (<= (+ 4 (* a a)) (* 4 a))')
case('calibration not universal','(= a 1) (= b 4) (= (+ (/ 1 a) (/ a 4)) (+ (/ 1 b) (/ b 4))) (distinct a b)','sat')
for k in range(1,9):
    case('quadratic endpoint '+str(k),f'(= (* a {k*k+2}) 2) (= (* b {k}) 1) (= d (+ b (/ {k} 4))) (distinct (+ (* d a {k}) (* b a (/ {k**3} 4))) 1)')
    case('extra hop pair '+str(k),f'(= (* a a) 1) (= b (* a {k} a)) (distinct b {k})',domain='Int')
print(counts)
