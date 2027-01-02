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
# Cross-multiplied comparisons. a,b are efficiencies, c is q-1.
case('split', '(> a 0) (distinct (* 2 (/ a 2) (/ a 2)) (/ (* a a) 2))')
case('thermal-stop','(> a 0) (= b 0) (= a (* b c))')
case('stationary','(< a 1) (= (* a b) (- b 1)) (distinct (* (- 1 a) b) 1)')
case('ordinary-pulse','(>= a 0) (<= a 1) (> (* 4 a (- 1 a)) (* 4 a))')
case('saturation','(= a (/ 3 50)) (= b 1) (= c 2) (= (+ (* (- 1 a) b) (* a c)) (/ 53 50)) (= (* a c (- c 1)) (* 2 a))','sat')
case('partial-collection','(= a (/ 1 2)) (= b (/ 53 100)) (= c 0) (= b (* a (/ 53 50))) (< c (* 2 (- (/ b a) 1)))','sat')
case('prefer-arms','(= a (/ 53 50)) (= b 0) (= c (/ 3 103)) (= (* c (+ 1 a)) (- a 1)) (< b c)','sat')
case('early-late-ideal','(= a (/ 3 50)) (= b (/ 2 5)) (distinct (/ (* a b b) 2) (/ 3 625))')
case('route-range','(>= a (/ 49 100)) (<= a (/ 51 100)) (< (* a (- 1 a)) (/ 2499 10000))')
case('field-control','(> a 0) (> b 0) (distinct (* (/ a b) (/ b a)) 1)')
case('cold-recoil','(> a 0) (> b 0) (= (* (- a b) (- a b)) (+ (* a a) (* b b)))')
case('inversion','(distinct (- 1 (* a (- (* 2 b) (* a b b)))) (* (- 1 (* a b)) (- 1 (* a b))))')
case('all-counts','(> a 0) (>= b 0) (= c (+ 1 (* a b))) (distinct (* a (- (- 1 b) c)) (* (+ 1 a) (- 1 c)))')
case('thermal-mix','(> a 0) (> b 0) (>= c 0) (= d (+ a (* (+ 1 a) b))) (distinct (* d (+ 1 (* a c))) (+ (* a (+ 1 (* d c))) (* (+ 1 a) b)))')
case('weak-drive','(= a 0) (= b 0) (= c 0) (= (* a 4) c) (= (+ a b c) 0)','sat')
case('two-energies','(distinct (+ (* 2 a) b) (+ a (+ a b)))')
case('input-independent','(= a (/ 3 50)) (= b 0) (= c (/ 3 50)) (= (+ a b) c)','sat')
case('charge-off','(= (+ a b) (+ c b)) (distinct a c)')
for n in range(65):
    case('factorial-%d'%n,f'(= a {n}) (< (* a (- a 1)) (* 2 (- a 1)))',domain='Int')
    case('reverse-%d'%n,f'(= a {n}) (= b (* c d)) (distinct (* e a b) (* (* c e) a d))')
# Exact cross multiplication of the splitter pgf for all 190 strictly positive
# disjoint arm fractions in twentieths. Gain q=1+c arbitrary.
for i in range(1,20):
    for j in range(1,21-i):
        # A=q*i/(20+c*i), B=q*j/(20+c*j), S=q*(i+j)/(20+c*(i+j)).
        # (A+B-S)/(AB)=2c/q - S*(c/q)^2.
        case(f'click-{i}-{j}',f'(>= c 0) (= a (+ 20 (* {i} c))) (= b (+ 20 (* {j} c))) (= d (+ 20 (* {i+j} c))) (distinct (- (+ (* {i} b d) (* {j} a d)) (* {i+j} a b)) (* {i*j} (- (* 2 c d) (* {i+j} c c))))')
if '--queries' not in sys.argv:print(counts)
