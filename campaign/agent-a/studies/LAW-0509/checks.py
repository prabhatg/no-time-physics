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
from itertools import permutations, product
case('ball-potential','(>= a 1) (< (+ 2 (* a a a)) (* 3 a))')
case('max-bound','(>= a 0) (>= b 0) (> (- (* 225 b a a) (* 250 a a a)) (* 27 b b b))')
case('radius','(>= a (/ 281 100)) (>= b (* (/ 27 125) a a)) (< b (/ 17 10))')
case('core','(>= a (/ 98 100)) (>= b (* (/ 27 125) (^ a 5) (^ (/ 281 100) 2))) (<= (* (/ 67 100) b) 1)')
case('tail','(>= a (/ 999 1000)) (>= b (* (/ 27 125) (^ a 5) (^ (/ 2817 1000) 2))) (<= b (/ 17 10))')
case('nonpert','(>= a (/ 61 100)) (>= b (/ 19 100)) (<= (* 12 a b (/ 4802 10000) (/ 17 10)) (/ 113 100))')
case('signed-shell','(= a (/ 4 3)) (= b (- (/ 1 3))) (= (+ a b) 1) (= (+ a (* 4 b)) 0) (= (+ (* a a) (/ 1 2) (- (/ (* a a) 2))) (/ 25 18))','sat')
case('mass-overhead','(>= a 0) (<= (* 1000 a) 846) (>= b 0) (<= b (/ 154 100)) (>= (* a a b b) (/ 171 100))')
case('stress','(<= a (* 3 b)) (<= (+ a b) c) (> (* 4 a) (* 3 c))')
case('chirality','(= (* 4 a) (+ 3 b)) (> b 0) (>= c (- (* 2 a a) 1)) (<= c (/ 1 8))')
case('vector','(> a 0) (>= (* 56 (- b (* 3 a))) (* 8 a)) (= (* 8 a c) (- b (* 3 a))) (< c (/ 1 56))')
case('clock','(distinct (- (- a (/ c 8)) (* (/ 8 27) (- b (* (/ 7 8) c)))) (+ (- a (* (/ 8 27) b)) (* (/ 29 216) c)))')
case('timeless','(distinct a 0) (= (* a b) 0) (distinct b 0)')
case('joint-coherence','(= a 0) (= b 1) (= (* a b) 0)','sat')
case('clock-ruler','(> a 0) (> b 0) (= (* a c) d) (= (* b e) d) (= f (* a g)) (= h (* b g)) (distinct (* c f) (* e h))')
case('two-readers','(= a 4) (= b 1) (= c (/ 1 4)) (= (* a b c) 1) (distinct a b)','sat')
case('eta','(> a 0) (<= a (/ 1 20)) (>= b 0) (<= b (/ 367 100)) (> (* b b (^ a 7)) (* (/ 27 1000000000) (- 1 (* 12 a))))')
case('filter','(<= a 113613891) (>= b 64419331) (<= c 31951452) (>= (+ a (* 4 (- c b))) (- 16000000))')
case('rival','(>= a 147383205) (<= b 63184030) (>= c 28474772) (<= (+ a (* 4 (- c b))) 8000000)')
# 4 edges, each used at most once. Every ordering with both circulation signs.
for direction in (-1,1):
    for p in permutations(range(4)):
        constraints=[]
        for i,j in enumerate(p):
            constraints.append(f'(= {"abcd"[j]} {direction if direction>0 else "(- 1)"})')
        def E(k):
            m=['abcd'[j] if j in p[:k] else '0' for j in range(4)]
            return '(+ '+' '.join(f'(^ (- {x} {m[j-1]}) 2)' for j,x in enumerate(m))+')'
        bad='(or '+' '.join(f'(distinct {E(j)} {v})' for j,v in enumerate((2,4 if abs(p[0]-p[1])==2 else 2,2,0),1))+')'
        case(str(direction)+'-'+''.join(map(str,p)),' '.join(constraints+[bad]),domain='Int')
for p in product([-1,0,1],repeat=4):
    terms=' '.join(f'(= {x} {v if v>=0 else "(- 1)"})' for x,v in zip('abcd',p))
    case('closed-'+''.join(map(str,p)),terms+(' (not (= a b c d))' if len(set(p))==1 else ' (= a b c d)'),domain='Int')

case('required-order','(= a 4) (= (- (* 2 a) b c) 0) (= c 0) (distinct b 8)',domain='Int')
case('pair-only','(= a 1) (= b 0) (= c 0) (= d (- b 1)) (= e (+ c 1)) (or (distinct (+ a d) 0) (distinct e 1) (distinct (- (+ (* a a) (* d d) (* e e)) 1) 2))',domain='Int')
if '--queries' not in sys.argv:print('counts',counts)
