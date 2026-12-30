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
# Polynomial encodings. No divisions in variable denominators.
case('composition gap', '(distinct (* (- (+ (* w0 a) (* (- 1 w0) b)) 0) (+ (* (- 1 w0) a) (* w0 b))) (+ (* a b) (* w0 (- 1 w0) (- a b) (- a b))))'.replace('w0','c'))
case('matching labels imply odds', '(= (* a (+ c d)) (* c (+ a b))) (distinct (* a d) (* c b))')
case('identical total, different labels', '(= a 1) (= b 1.25) (= c 1.125) (= d 1.125) (= (+ a b) (+ c d)) (distinct (* a d) (* c b))','sat')
case('conserved exchange path', '(> a 0) (> b 0) (= (* a c) (* a d)) (= (* b d) (* b e)) (distinct c e)')
case('unconnected degree', '(= a 1) (= b 1) (= c 2) (= a b) (distinct a c)','sat')
case('faster decay cannot be lab shutter', '(> a 1) (>= b 0) (> (+ 1 b) (+ a b))')
case('finite gate lower limit', '(>= a 1) (>= b 0) (< (* a (+ 1 b)) (+ a b))')
case('odds collinearity', '(distinct (* (- (+ a c) (+ a b)) (- d b)) (* (- (+ a d) (+ a b)) (- c b)))')
case('two boosts identify gate', '(> a b) (= (* (+ b c) (+ a d)) (* (+ b d) (+ a c))) (distinct c d)')
case('single boost only', '(= a 1.43) (= b 1) (= c 2) (= d 2.43) (= e 3.43) (= (* d (+ a c)) (* e (+ a b)))','sat')
case('false relative efficiency', '(= a 10) (= b 13) (= c 0.65) (= d 0.5) (= (* a c) (* b d))','sat')
case('ranging rank one', '(distinct (* (- (* a (+ c g)) (* a (+ d g))) (- (* b (+ e h)) (* b (+ f h)))) (* (- (* b (+ c h)) (* b (+ d h))) (- (* a (+ e g)) (* a (+ f g)))))')
case('two travel delays same log path', '(= a 1) (= b 2) (= c 2) (= d 1) (= (+ a b) (+ c d))','sat')
case('two-ray reciprocity not guaranteed', '(= a 2.5) (= b 1.6) (= (* a b) 4) (distinct a b)','sat')
if '--queries' not in sys.argv: print(counts)
