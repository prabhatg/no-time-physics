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
case('idler','(= (- a b) 1) (> a 1) (<= b 0)')
case('pump','(> a 0) (distinct (* b a (/ c a)) (* b c))')
case('xi','(>= a 1) (> b 1) (= (+ a (* (- 1 a) c)) b) (= (+ a (* (- 1 a) c c)) (* b b))')
case('zero-point','(distinct (- (+ a c) (+ b c)) (- a b))')
case('martingale-cost','(= a (+ b c)) (> b 0) (> c 0) (<= a b)')
case('color-shift','(distinct (* 440 5 (+ 1 a)) (* 550 4 (+ 1 a)))')
case('evolution','(= a 1) (= b (- 1)) (= (+ a b) 0)','sat')
case('noise','(= a 0.01) (= b 0.14) (>= c 1) (<= (+ (* a a) (/ (* b b) c)) (* 0.0082 0.0082))')
case('eta','(= (* a b) 1) (> a 1) (> b 0) (>= b 1)')
case('passive','(>= a 0) (>= b 0) (= (+ a b) 1) (> a 1)')
case('envelope','(>= a c) (>= b c) (>= d 0) (<= d 1) (>= e 0) (< (* e (+ (* d a) (* (- 1 d) b))) (* e c))')
# Pinned witnesses for omitted assumptions
case('negative-slice','(= a (- 1)) (= b 1) (= c 0) (< (* a b) (* a c))','sat')
case('wrong-endpoint','(= a 0) (= b 1) (= c 1) (= d 1) (< (+ (* d a) (* (- 1 d) b)) c)','sat')
case('dark-vacuum','(= a 1) (= b 0) (= c 0) (= (+ (* a b) c) 0)','sat')
# Ratios for 440 and 550 nm at 1/1000 redshift, all integer points in primary range
for i in range(23,451):
    case('passband-'+str(i),f'(= a (+ 1000 {i})) (or (< (* 440 a) 91200) (> (* 550 a) 820800))',domain='Int')
# Increment covariance law in both helicities, all occupied number states up to 49
for n in range(1,50):
    for j in range(n+1):
        case(f'color-{n}-{j}',f'(= a {n}) (= b {j}) (= c (- (* 2 b) a)) (distinct (+ (* (+ b 1) (+ c 1)) (* (+ (- a b) 1) (- c 1))) (* c (+ a 3)))')
# Every excited donor block used in quantum.py. b is transition probability.
for n in range(100):
    case(f'donor-{n}',f'(= a {n}) (<= 0 b) (<= b 1) (distinct (+ (* a (- 1 b)) (* (+ a 1) b) (- 1 b)) (+ a 1))')
case('cold-to-cold','(> a 0) (> b 0) (= c (- a b)) (= (* c c) (+ (* a a) (* b b)))')
case('neutral','(= a b) (distinct (* a c) (* c b))')
case('field-ratio','(> a 0) (> b 0) (distinct (* (/ a b) (/ b a)) 1)')
case('detected','(= a (/ 27 20)) (= b (/ 4 5)) (distinct (+ (* b b a (- a 1)) (* b (- 1 b) a)) (/ 324 625))')
# All shifted 18-bin coverage challenges. q denotes weight to left of an infinitesimal gain.
from json import load
bins=load(open('reduced.json'))['envelope']
for name,zs in [('06',[.06]),('10',[.1]),('15',[.15]),('flow',bins['flow_z'])]:
    edges=bins['edges']
    p=[sum(1.25*(1+x)-1>l for x in zs) if r>.25 else 0 for l,r in zip(edges,edges[1:])]
    w=[0]+[max(x,y) for x,y in zip(p,p[1:])]+[0]
    for j,count in enumerate(p):
        case('weights-%s-%d'%(name,j),f'(>= a 0) (<= a 1) (< (+ (* a {w[j]}) (* (- 1 a) {w[j+1]})) {count})')
if '--queries' not in sys.argv:print(counts)
