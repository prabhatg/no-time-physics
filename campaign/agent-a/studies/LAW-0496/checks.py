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
case('relative kick','(distinct (+ (+ a b) (- c b)) (+ a c))')
case('relative return','(distinct (+ (* (+ a b) c) (* (- a b) c)) (* 2 a c))')
case('curvature','(distinct (- (+ (* (+ a b) (+ a b)) (* (- a b) (- a b))) (* 2 a a)) (* 2 b b))')
case('unknown inertia','(= a 2) (= b 3) (= c 4) (= d 6) (= (* a d) (* b c)) (distinct a b)','sat')
case('pulse mistime','(= a 2) (= b 3) (= c 1) (distinct (* a c) (* b c))','sat')
case('loss by flag','(= a 1) (= b (- 1)) (= (+ a b) 0)','sat')
case('coherent perfect uniform program','(> a 0) (= (* a b) (* a c)) (distinct b c)')
case('ellipse f .8 phase pi/2 V .74','(= (* 100 a) 74) (<= (* 34 a a) 18)')
case('ellipse V .72','(= (* 100 a) 72) (<= (* 34 a a) 18)','sat')
case('herald f .8 pi/2 p .42','(= (* 100 a) 42) (= (* 2 b b) 1) (>= b 0) (<= (* a b) b) (<= (+ (* (- a (* (/ 4 5) b)) (- a (* (/ 4 5) b))) (/ 8 25)) (* (- 1 a) (- 1 a)))')
case('herald f .8 pi/2 p .4 g 1','(= (* 100 a) 40) (= (* 2 b b) 1) (>= b 0) (<= (+ (* (- a (* (/ 4 5) b)) (- a (* (/ 4 5) b))) (/ 8 25)) (* (- 1 a) (- 1 a)))','sat')
case('program peak rational cap','(>= a (/ 292 1000)) (>= b (/ 537 100)) (<= (* a a (+ 1 (* 2 b))) 1)')
case('Li velocity at unit step','(>= a 7) (>= b (/ 337 1000)) (<= (* b b (+ 1 (* a a))) 1)')
case('mass difference order','(> a 0) (> b 0) (< (* a d) (* b c)) (>= (* d a) (* c b))')
case('walk curvature ratio','(= (+ (* a a) (* b b)) 1) (= (+ (* c c) (* d d)) 1) (= (* e e) (- 1 (* a a c c))) (distinct (- (* e e) (* a a d d)) (* b b))')
for n in range(3,19):
    # Integers, E0=0, E1=1-n; homogeneous interior second differences specify the ring.
    # Closed form already checked by Lean. Can a nonzero constant integer
    # second difference telescope to zero? Can a half-turn be scalar?
    case('period '+str(n),f'(not (= a 0)) (= (* {n} a) 0)',domain='Int')
    case('half turn '+str(n),f'(= (* 2 a) {n})','unsat' if n%2 else 'sat','Int')
case('same action cross','(distinct (- (* a (+ b c) (+ b c)) (* a b b) (* a c c)) (* 2 a b c))')
case('lag zero','(= (* 3 a) (* 2 b)) (distinct (- (* 2 b) (* 3 a)) 0)')
case('lag sign reversal','(= a 1) (= b 1) (< (- (* 2 b) (* 3 a)) 0)','sat')
case('notch from five energies','(= (- (+ a e) (* 2 c)) (* 4 (- (+ b d) (* 2 c)))) (distinct (+ (- (+ a c) (* 2 b)) (* 2 (- (* 2 c) b d)) (- (+ e c) (* 2 d))) 0)')
case('nonzero quartic notch','(= a 16) (= b 1) (= c 0) (= d 1) (= e 16) (= (+ (- (+ a c) (* 2 b)) (* 2 (- (* 2 c) b d)) (- (+ e c) (* 2 d))) 24)','sat')
case('sodium conversion','(= (+ a (* 2 b)) (* 2 b c)) (distinct (- a (* 4 b)) (* 2 b (- c 3)))')
print(counts)
