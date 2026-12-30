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
case('nonzero geometric tail','(= (* 65536 a) 1) (<= a 0)')
case('constant charge exchange','(>= a b) (>= b 0) (distinct (+ b (- a b)) a)',domain='Int')
case('triad polynomial','(> a 0) (> c 0) (= (+ (* d d) (* e e)) (* a b c)) (= (+ (* (- d (* a c)) (- d (* a c))) (* e e)) (* (- 1 a) (- 1 c) a b c)) (distinct (* 2 d) (- (+ (* a b) (* b c) (* c a)) (* a b c)))')
case('determinant','(= (* 2 d) (- (+ (* a b) (* b c) (* c a)) (* a b c))) (distinct (- (+ 1 (* 2 d)) a b c) (* (- 1 a) (- 1 b) (- 1 c)))')
case('sign ambiguity','(= a (/ 1 25)) (= b (/ 4 75)) (= c (- b)) (= (+ (* a a) (* c c)) (/ 1 225)) (distinct b c)','sat')
case('masked equal magnitude','(= a (/ 1 135)) (= b (/ 16 3645)) (= (+ (* a a) b) (/ 1 225)) (distinct a (/ 1 25))','sat')
case('four Gram passes triads','(= (* 16 a) 1) (= (* 128 b) 47) (distinct (/ (* 2 b) 64) (- (* 3 a a) (* a a a)))')
case('four rank obstruction','(= (* 128 a) 47) (= b (- 1 (/ a 4))) (= c (/ (- 1 (* a a)) 16)) (= (- (* b b) c) (* b (/ 15 16)))')
case('fixed-v-random ramp','(= (* 2 a) 1) (= 0 (- (+ 1 (* 2 a a a)) (* 3 a a)))')
case('uniform-twirl loop fails','(= (* 3 a) 1) (= (/ 2 7) (- (* 3 a a) (* a a a)))')
case('tritter forecast','(= (* 4 a) 1) (= (* 128 b) 11) (distinct (- (+ 2 (* 4 b)) (* 3 a)) (* 9 (/ 17 96)))')
for i in range(8):
    args=' '.join('(= (* 200 %s) %s)'%(v,71 if (i>>k)&1 else 29) for k,v in enumerate('abc'))
    case('tritter box corner '+str(i),args+' (= (* 9 d) (- (+ 2 (* 2 (- (+ (* a b) (* b c) (* a c)) (* a b c)))) a b c)) (or (< d 0.17404) (> d 0.18723))')
case('path-independent rates','(> a 0) (> b 0) (> c 0) (= a (* b d)) (= b (* c e)) (= c (* a f)) (distinct (* d e f) 1)')
case('phase gradient','(distinct (+ (- a b) (- b c) (- c a)) 0)')
case('fixed link bias','(= a 1) (= b 1) (= c 1.01) (distinct (* a b c) 1)','sat')
case('recoil wedge sign','(= a (/ 1 267)) (= b (/ 1 578)) (= c (/ 1 698)) (= d (/ 1 27)) (= e (/ 1 171)) (= f (/ 1 87)) (>= (+ (* a (- e f)) (* b (- f d)) (* c (- d e))) 0)')
case('two way','(distinct (+ (+ a (- b c)) (+ d (- c b))) (+ a d))')
case('reciprocity','(= a (+ c (- d e))) (= b (+ c (- e d))) (distinct (* 2 (- d e)) (- a b))')
case('latency alias','(= a 8) (= b 2) (= c 6) (= d 4) (= (+ a b) (+ c d)) (distinct a c)','sat')
case('negative cycle','(<= (- b a) 5) (<= (- c b) (- 2)) (<= (- a c) (- 4))')
graph='(= a 0) (<= (- b a) 5) (<= (- a b) 3) (<= (- c a) 14) (<= (- a c) 8) (<= (- c b) (- 2)) (<= (- b c) 9)'
case('A-C bounds',graph+' (or (> c 3) (< c (- 8)))')
for x,y in [(1,-8),(5,3)]:
    case('opposite chronology '+str(y),graph+f' (= b {x}) (= c {y if y>0 else "(- 8)"})','sat')
case('forced chronology',graph+' (<= (- 4 c) 0)')
case('metric triangle','(<= a (+ b c)) (<= d (+ e f)) (> (+ a d) (+ b e c f))')
case('two independent scores','(= a 0.8) (>= (- 1 (* a a)) (+ 0.25 0.25))')
case('correlated scores','(= a 0.8) (= b 0.5) (= c 0.5) (= d 0.5) (>= (* (- 1 (* a a)) (- 1 (* d d))) (- (+ (* b b) (* c c)) (* 2 b c d)))','sat')
# Equal delays on both rails at fixed total energy only add a global phase.
case('two rail null','(distinct (+ (* a b) (* (- c a) b)) (* c b))')
case('two rail relative','(distinct (+ (* a b) (* (- c a) d)) (+ (* c d) (* a (- b d))))')
case('half survival quadrature','(= (* 2 a) 1) (= (* b (+ 1 (* a a))) (* (- 1 a) (- 1 a))) (distinct (* 5 b) 1)')
case('same added mean delay','(= a 1) (= b 1) (= c 2) (= d 0) (= (+ a b) (+ c d)) (distinct (- a b) (- c d))','sat')
if '--queries' not in sys.argv: print(counts)
