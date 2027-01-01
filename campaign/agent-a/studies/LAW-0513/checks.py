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
case("gain", "(> a (- 1)) (>= (* b (+ a 3)) (* 1.5 a a)) (< b (- (* 0.42 a a) (* 0.06 a a a)))")
case("young","(> (* 30 a b) (+ (* 9 a a) (* 25 b b)))")
case("scatter","(<= a (* 2 b)) (>= c (- (* 0.42 b) (* 0.06 a))) (<= (* 30 d) (+ (* 9 b) (* 25 e))) (> (* 6 (- d c)) (* 5 e))")
case("bound","(>= a 0.078) (<= a (* 5.0 b)) (<= (* 6 b) 0.0065)")
case("interval","(distinct (- (^ (+ a b) 2) (^ (- a b) 2)) (* 4 a b))")
case("speed","(= a 3) (= (* b a) 1) (distinct (* 3 b) 1)")
case("curvature","(> a 0) (> b 0) (= (* 3 a b) 1) (= c (* 3 a)) (distinct (* c b) 1)")
case("common-shift","(= (+ a c) (+ b c)) (distinct a b)")
case("free-shift","(= a 0.0851427) (= b 0) (= c 0.0851427) (= (+ b c) a)","sat")
case("covariance","(>= a (- 1)) (<= a 1) (> (- (+ (* 120 120) (* 75 75)) (* 2 120 75 a)) (* 195 195))")
case("primary","(= (* 2975 a a) 12996000) (> a 0) (or (<= a 66) (>= a 67))")
case("six-dust","(= a 0.02237) (= b 0.12) (= b (* 5 a))")
case("sbf","(>= a b) (>= b 0) (= (* c c (+ 1 a)) (+ 1 b)) (> c 1)")
case("maser","(= a 1) (= b 1.04375) (= a b)")
case("angular-escape","(= a 0.00001) (= b 0.9245) (= (+ (* (- 1 a) b) (* a c)) 1) (> c 7500)","sat")
# All actual count triples up to 6 axial increments per pair:
# complementary clocks, delays and separations. Each case is a challenge.
for a,b in product(range(7),repeat=2):
    case(f'diamond-{a}-{b}',f'(= c {a}) (= d {b}) (= e (+ c d)) (= f (- c d)) (distinct (- (* e e) (* f f)) (* 4 c d))',domain='Int')
# One through six independent equal-power channels and every domain count 1..16.
# SBF uplift above the true geometric rate must be impossible.
for n,k in product(range(1,7),range(1,17)):
    case(f'fluctuation-{n}-{k}',f'(= (* a {k*(n+1)}) {n*k+1}) (> a 1)')
# All orientation relabelings of three axes (permutation and three signs).
for p in permutations(range(3)):
    for signs in product((-1,1),repeat=3):
        q=['(* %s %s)'%('1' if s==1 else '(- 1)','abc'[j]) for s,j in zip(signs,p)]
        terms=' '.join('(^ %s 2)'%v for v in q)
        case('chart-'+''.join(map(str,p))+''.join('p' if s==1 else 'm' for s in signs),
             '(distinct (+ (^ a 2) (^ b 2) (^ c 2)) (+ '+terms+'))')
# For all integer angular partitions of six units over three modes,
# check the third moment condition and exhibit the possible mass ratio.
for a,b in product(range(7),repeat=2):
    if a+b>6:continue
    c=6-a-b
    case(f'skew-{a}-{b}-{c}',f'(= a {a}) (= b {b}) (= c {c}) (> (+ (^ a 3) (^ b 3) (^ c 3)) (* 6 (+ (^ a 2) (^ b 2) (^ c 2))))')
for n in range(1,13):
    case(f'dark-{n}',f'(= a {n}) (= b (- a 1)) (= b 5)','sat' if n==6 else 'unsat','Int')
if '--queries' not in sys.argv:print(counts)
