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
case('flat-sign','(<= (+ a (/ 5268 1000000)) (/ 84 100)) (<= b (/ 5268 1000000)) (> (+ a b) (/ 84 100))')
case('critical-angle','(= (* 2 a) 1) (= (+ (* a a) (* b b)) 1) (distinct (+ (* (- 1 a) (- 1 a)) (* b b)) 1)')
case('transverse','(>= a (- 0.014)) (>= b 0.053) (<= (+ a b) 0)')
case('det-flip','(<= a 0.102) (<= b (- 0.250)) (>= (+ a b) 0)')
case('wrap','(>= a 50) (<= b 24) (>= (+ (* 2 b) 1) a)',domain='Int')
case('bounds','(>= a 1) (<= a 49) (= (* b 24) (- 25 a)) (> (* b b) 1)')
case('chord','(>= a 0) (<= a 1) (>= b 0) (<= b 2) (< (+ 2 (* 2 a) (* 0.5 b b (- 1 a))) 2)')
case('det-order','(> a 0) (< b 0.84) (> c 0.9) (<= d (* (- 2) a (- 1 b))) (>= e (* (- 2.8) a (- 1 c))) (<= (- e d) (* 0.04 a))')
case('mass-two','(= a 2) (= b (* 0.5 (- 1 (* 0.25 a a)))) (= b 0)','sat')
case('entropy','(= a (* 320 320 320 320 320)) (>= a (* 25000 25000 25000))')
case('bary','(> a 0) (<= (* 9 a a) (* 13 a b)) (< (* 13 b) (* 9 a))')
case('gauge','(>= b 0) (<= b 7) (>= (* a b) 1) (< (* 7 a) 1)')
case('covariance','(distinct (* (* a b) c) (* (* a c) b))')
case('crossover','(= b (+ a e)) (= c (+ a f)) (= d (+ a e f)) (distinct (- (+ c d) (+ a b)) (* 2 f))')
case('common-record','(= a 0) (= b 2.331) (= c 0) (= d 2.331) (= b d) (= a c)','sat')
case('matched-phase','(= a 1) (= b (- 1)) (= (* a a) (* b b)) (distinct a b)','sat')
from itertools import product,combinations
for bits in product([0,1],repeat=4):
    k=sum(bits)
    # corner zero iff scalar B=-1, all others are positive
    case('corner'+''.join(map(str,bits)),f'(= a (- {2*k} 1)) (distinct (< a 0) (= {k} 0))')
    for i,j in combinations(range(4),2):
        for s,t in product([-1,1],repeat=2):
            # product signs of forward/backward link shifts in either order on any parity site
            u=list(bits); v=list(bits)
            u[i]+=s; v[j]+=t
            left=(sum(bits[:i])+sum(u[:j]))%2
            right=(sum(bits[:j])+sum(v[:i]))%2
            case('twist%s%d%d%d%d'%(''.join(map(str,bits)),i,j,s,t),f'(= {left} {right})')
print('results',counts)
