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
case('same-clock difference','(distinct (- (+ a b) (+ a c)) (- b c))')
case('common bias','(= a 0) (= b 10368) (= c 10368) (= d 0) (= (+ a b) (+ c d)) (distinct a c)','sat')
case('tap','(= (+ a b) (+ c d)) (= b d) (distinct a c)')
case('uncalibrated tap','(= a 1) (= b 0) (= c 0) (= d 1) (= e 1) (= f 0) (= (+ b e) (+ d f)) (= (+ a b) (+ c d)) (distinct a c)','sat')
case('two routes, even and odd','(= (+ a b) 0) (= (- a c) 0) (= a 1) (= b (- 1)) (= c 1)','sat')
case('reciprocal loop','(= (+ a b) 0) (= a b) (distinct a 0)')
case('observed scaled endpoints','(= a (- 45)) (= b 61) (<= (- a (* 3 b)) (- 10368))')
case('local fixed delay','(= a b) (distinct (- (- c a) (- d b)) (- c d))')
case('mirror drift','(distinct (+ (+ a (* b c)) (- a (* b c))) (* 2 a))')
case('gravity alias','(= a 1) (= b 0) (= c 0) (= d 1) (= (+ a b) (+ c d)) (distinct a c)','sat')
case('cross response','(= a 10) (= b 0) (distinct (- (- c a) (- c b)) (- 10))')
for k in range(8):
    def term(i,j):
        return ('(- '+i+')' if j%2 else i)
    walsh=lambda r,c:(r&c).bit_count()
    rows=['(+ '+' '.join(term(v,walsh(i,j)) for j,v in enumerate('abcdefgh'))+')' for i in range(8)]
    case('recover coefficient '+str(k),'(distinct (+ '+' '.join(term(v,walsh(i,k)) for i,v in enumerate(rows))+') (* 8 '+'abcdefgh'[k]+'))')
case('H versus Q','(> a 0) (> b a) (> c 0) (< c 1) (<= (* (+ (* c a) (* (- 1 c) b)) (+ (* c b) (* (- 1 c) a))) (* a b))')
case('equal bare masses','(= a b) (distinct (* (+ (* c a) (* (- 1 c) b)) (+ (* c b) (* (- 1 c) a))) (* a b))')
case('H pair at two','(> b 3) (= (+ c (* (- 1 c) b)) 2) (= (+ (- 1 c) (* c b)) 2)')
case('slope trace','(distinct (+ (+ (* c a) (* (- 1 c) b) d) (- (+ (* (- 1 c) a) (* c b)) d)) (+ a b))')
case('activation D','(= a (/ 5 9)) (= b (/ 16 45)) (= (- a b) (/ 1 5))','sat')
case('activation E','(= a (/ 5 9)) (= b (/ 16 45)) (= (+ a b) (/ 41 45))','sat')
case('fresh D failure','(= (- (/ 13 45) (/ 16 45)) (/ 5 37))')
case('Steger conservative H dimensionless','(>= a 0) (<= a 0.9) (>= b 0.01) (> c 0) (= d (+ (* a c) (* (- 1 a) b))) (< d 0.001)')
case('rotation phase gauge','(= (+ (* a a) (* b b)) 1) (distinct (+ (* a a c c) (* b b c c)) (* c c))')
case('two detunings','(> d 0) (= (+ (* (+ a d) (+ a d)) c) (+ (* (+ b d) (+ b d)) e)) (= (+ (* (- a d) (- a d)) c) (+ (* (- b d) (- b d)) e)) (or (distinct a b) (distinct c e))')
for d in ('(- 1)','0','1'):
    case('dressing witness '+d,f'(= a {d}) (= b (- 15 (* 2 a))) (> b 0) (= (+ 16 (* a a)) (+ b (* (+ 1 a) (+ 1 a))))','sat')
case('fraction distinguishes rival','(= (* 8 a) 3) (= a (/ 1 2))')
case('gap square test','(= a (/ 4 3)) (= (* a a) 2)')
case('equal mix phase principal cosine','(= (* 2 a) 1) (= (* 2 b) 1) (= (* c c) (* a b)) (> c 0) (distinct c (/ 1 2))')
case('old budget','(>= (- 1 (* 0.8 0.8)) (+ 0.25 0.25))')
case('old packet','(= a (/ 1 9)) (= b (/ 1 5)) (distinct (- (+ (* 2 a b) (* b b)) (* a b b)) (/ 2 25))')
if '--queries' not in sys.argv: print(counts)
