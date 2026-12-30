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
# All parameters real. a,b are phase weights, f the shared fraction.
case('reference recursion', '(= (* (+ a b c) d) (+ c (* (+ (* a e) (* b f)) d))) (distinct c (* d (+ c (* a (- 1 e)) (* b (- 1 f)))))')
case('minimum overlap cusp', '(>= a b) (distinct (- (+ a b) (* 2 f b)) (+ (* (- 1 f) (+ a b)) (* f (- a b))))')
case('harmonic imaginary shift', '(> a 0) (< b 1) (= (* a (- 1 b)) 0)')
case('sum loss cannot improve','(>= c 0) (<= c 1) (>= a 0) (< (* 2 a c (- 1 c)) 0)')
case('activity disk','(<= (+ (* (- a b) (- a b)) 1) (* a a)) (< (* 2 b a) (+ 1 (* b b)))')
case('quarter activity saturates','(= a 1) (= b 1) (= (+ (* (- a b) (- a b)) 1) (* a a))','sat')
case('weak transfer sign','(> a 0) (> b 0) (< b 1) (= c (+ 1 (* a b))) (<= (+ (* c c) (* b b)) (* c (+ 1 (* b b))))')
case('common phase hides differential','(= a 1) (= b 1) (= c 1) (= (- (+ a b) (* 2 c)) 0)','sat')
case('balanced count hides updates','(= a 1) (= b 1) (= (mod (- a b) 4) 0) (distinct (mod a 4) 0)','sat','Int')
case('select exactly two','(= a 2) (= (mod a 4) 2)','sat','Int')
case('two rates same fractional loss','(= a 1) (= b 0.75) (= c 0.25) (= d 0) (= (* a (- 1 b)) (* c (- 1 d)))','sat')
case('5 percent hostile contamination','(>= a -0.068) (>= b -1) (>= c 0) (<= c 0.05) (< (+ (* (- 1 c) a) (* c b)) -0.115)')
case('loss only VBC control','(= a 0.01) (= b 1.8328) (= c 1.6) (<= (+ (* a b) (* (- 1 a) c)) 1.75)','sat')
case('mixture budget VBC second','(>= a 0.30) (<= a 1) (<= b 1.75) (<= c 1.853554) (>= (+ (* a b) (* (- 1 a) c)) 1.824)')
case('finite differences with simultaneous errors','(>= a -1) (<= a 1) (>= b -1) (<= b 1) (>= c -1) (<= c 1) (> (- (+ a b) (* 2 c)) 4)')
# Each integer N in 1..9, arbitrary nonnegative loss per stop.
for n in range(1,10):
    case('envelope N=%d'%n,'(>= a 0) (< (* 1 '+' '.join(['(+ 1 a)']*n)+') (+ 1 (* %d a)))'%n)
# a,b,c,d,e,f,g = exact subset rates A B C AB AC BC ABC; h,k loss factors, r=1.
marg='(= (+ a d e g) 1) (= (+ b d f g) 1) (= (+ c e f g) 2) '+ ' '.join('(>= %s 0)'%x for x in 'abcdefg')
case('triangle tradeoff',marg+' (> h 0) (>= i 0) (< (+ (* h (+ a b e f)) (* h (+ a b c g)) (* i d)) (* 2 h))')
case('both protected',marg+' (= (+ a b e f) 0) (= (+ a b c g d) 0)')
for v in (F(0),F(1,2),F(1)):
    case('sharp schedule '+str(v),marg+' (= a 0) (= b 0) (= c %s) (= d 0) (= e %s) (= f %s) (= g %s)'%(frac(v),frac(1-v),frac(1-v),frac(v)),'sat')
case('product stop ceiling','(>= a 0) (>= b 0) (>= c 0) (<= c (+ a b)) (< (* (+ 1 a) (+ 1 b)) (+ 1 c))')
if '--queries' not in sys.argv: print(counts)
