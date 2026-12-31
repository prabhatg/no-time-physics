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
# Integer cycle by two perfect swaps. Exhaust all initial ports, no extension past a boundary.
for n in (3,5,9):
    for i in range(n):
        for direction in (-1,1):
            dest=(i+direction)%n
            dx=i+direction
            case('cyclic translation %d %d %+d'%(n,i,direction),
                 f'(= a {i}) (= b (mod (+ a {1 if direction==1 else "(- 1)"}) {n})) (distinct b {dest})',domain='Int')
    case('unwrap impossible '+str(n),f'(= (* {n} a) 0) (> a 0)')
case('reindex','(distinct (- (+ a c) (+ b c)) (- a b))',domain='Int')
case('telescoping','(distinct (+ (- a b) (- b c) (- c d)) (- a d))')
case('support recoil','(> a 0) (> b 0) (= (- c d) e) (= (+ (* a c) (* b d)) 0) (distinct (* (+ a b) c) (* b e))')
case('boost','(distinct (+ (+ a b) (- c b)) (+ a c))')
case('internal phase','(distinct (* a (+ b (* c d))) (+ (* a b) (* a c d)))')
case('position and support','(= a 1) (= b 4) (= c 4) (= d (- 1)) (= (+ (* a c) (* b d)) 0) (= (- c d) 5)','sat')
case('response aliases','(= a 0) (= b 1) (= c 1) (= d 0) (= (+ a b) (+ c d)) (distinct a c)','sat')
case('reference separates','(= a 0) (= b 1) (= c 1) (= d 0) (= (+ a b) (+ c d)) (= a c)')
case('rescaled length','(= a 2) (= b 3) (= c 6) (= d 1) (= (* a b) (* c d)) (distinct a c)','sat')
case('relative action','(= (* a b) c) (= (* b b) (* 2 d e)) (distinct (* 2 d e a a) (* c c))')
case('universal lock','(> a 0) (> b 0) (= (* 2 a c b b) (* d d)) (= (* 8 a e b b) (* d d)) (distinct c (* 4 e))')
case('gap-only change','(> a 0) (= a (* c b b)) (= a (* d b b)) (distinct c d)')
for i in (1,4,16):
    case('dimer 2g times 2 = '+str(i),f'(= (* 4 a) {i}) (= b 1) (= c (* 2 a)) (> c 0) (= (* 2 c) {i})','sat')
case('Gram','(< (* (+ (* a a) (* b b)) (+ (* c c) (* d d))) (* (+ (* a c) (* b d)) (+ (* a c) (* b d))))')
case('spectral cross','(distinct (- (+ (* (+ a b) (+ a b)) (* (+ c d) (+ c d))) (* a a) (* b b) (* c c) (* d d)) (* 2 (+ (* a b) (* c d))))')
case('trace curvature','(= (+ a b c) 0) (distinct (+ (- d a) (- d b) (- d c)) (* 3 d))')
case('tag contamination','(= a 1) (= b 1) (= c 1300) (= d 0.001) (> (+ b (* c d)) (* 2 (+ a (* 2 d b) (* d d c))))','sat')
case('invisible internal sector','(= a 1) (= b 0) (= c 1) (= (+ b c) a) (distinct a b)','sat')
case('sharp response','(> a 0) (> b 0) (= c (* a b b)) (= d (* a b e)) (distinct (* b d) (* c e))')
case('fractional average','(= a 1) (= b 0) (= c 0.5) (= (+ (* a c) (* b (- 1 c))) 0.5)','sat')
case('nonzero miss','(> a 0) (< a 1) (= (* (- 1 a) (- 1 a)) 1)')
case('0501 control','(= (* 3 a) 4) (= (* a a) 2)')
case("unique rigid direction","(distinct (* a d) (* b c)) (= (+ (* a e) (* b f)) 0) (= (+ (* c e) (* d f)) 0) (or (distinct e 0) (distinct f 0))")
case("tag cancellation","(distinct (+ a (* 2 b c) (* b b d) (- (* 2 b (+ c (* b d)))) (* b b d)) a)")
case("sliding ambiguity","(= a 1) (= b 1) (= c 1) (= (* a c) (* b b))","sat")
if '--queries' not in sys.argv:print(counts)
