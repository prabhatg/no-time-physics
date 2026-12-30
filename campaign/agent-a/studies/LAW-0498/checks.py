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
case("signed","(distinct (- (+ (^ (+ a (* b c)) 2) (^ (- a (* b c)) 2)) (* 2 a a)) (* 2 b b c c))")
case("odd","(<= (* a a) (* b c)) (> (* 16 a a d d) (* 16 b c d d))")
case("drift","(= a 3) (= b 2) (= c (- 1)) (< (^ (+ a (* b c)) 2) (^ a 2))","sat")
case("recoil","(distinct (- (+ (^ (+ a b) 2) (^ (- a b) 2)) (* 2 a a)) (* 2 b b))")
case("inverse","(> a 0) (= (* a b) (* 2 c d)) (= (* a e) (* 2 c d)) (distinct b e)")
case("blind","(= a 0) (= b 1) (= c 2) (= (* a b) (* a c)) (distinct b c)","sat")
case("tensor-null","(= a 1) (= b 2) (= c 0) (= (* c a a) (* c b b))","sat")
case("energy-only","(= a 0) (= b 1) (= c 4) (= d 4) (< (* c a a) (* d b b))","sat")
case("fourth","(distinct (- (^ (+ a b) 4) (^ (- a b) 4)) (* 8 a b (+ (* a a) (* b b))))")
case("even-alias","(distinct (mod (+ a b) 2) (mod (- a b) 2))",domain="Int")
case("kinetic","(>= a 0) (>= b 0) (> (^ (- a b) 2) (^ (+ a b) 2))")
case("thermal","(= a 3) (= (* a b) 1) (= c 3) (= c (* 9 b))","sat")
case("two-band","(> a 0) (< a 1) (< b c) (= d (+ (* a b) (* (- 1 a) c))) (or (< d b) (> d c))")
case("tangent","(>= a 0) (<= a 1) (= d (+ (* a b) (* (- 1 a) c))) (<= e (+ f (* g (- b d)))) (<= h (+ f (* g (- c d)))) (> (+ (* a e) (* (- 1 a) h)) f)")
case("rotor","(> a 0) (>= (- b (* a c)) d) (> (* a c) (- b d))")
case("disk","(<= (+ (* a a) (* b b)) 1) (> (^ (+ (* c a) (* d b)) 2) (+ (* c c) (* d d)))")
case("disk-edge","(= a 3) (= b 4) (= (* 5 c) 3) (= (* 5 d) 4) (= (+ (* a c) (* b d)) 5)","sat")
case("slope","(>= a 0) (>= b 0) (<= (* a a b b) (- 1 (* a a))) (> (* (+ 1 (* b b)) a a) 1)")
case("coherent-edge","(= (* 5 a) 3) (= (* 3 b) 4) (= (* (+ 1 (* b b)) a a) 1)","sat")
case("product","(>= a 1) (<= (* b b a) 1) (<= (* c c a) 1) (> (* b c a) 1)")
case("product-edge","(= a 4) (= (* 2 b) 1) (= (* 2 c) 1) (= (* b c a) 1)","sat")
case("reversal","(<= (+ a b) 1) (> (* 2 a) 1) (> (* 2 b) 1)")
case("reversal-edge","(= (* 2 a) 1) (= (* 2 b) 1) (= (+ a b) 1)","sat")
case("switch","(= a 1) (= b 0) (= c 0) (= d 1) (> (+ a d) 1)","sat")
base="(> a 0) (<= (* 2 b) (* 5 a)) (>= (* 32 b) (+ (* 38 a) (* 18 c))) "
case("harmonic",base+"(> (* 3 c) (* 7 a))")
case("harmonic-facet",base+"(= a 6) (= b 15) (= c 14)","sat")
case("extra-program","(= a 1) (= b 1) (= c 0) (> (* a a b b) (* c (- 1 (* a a))))","sat")
case("zero-phase","(= a 1) (= b 0) (<= (* a a b b) (- 1 (* a a)))","sat")
case("sector","(distinct (- (^ (+ a b) 2) (* 4 a b)) (^ (- a b) 2))")
case("finite-reference","(>= a 0) (>= (* (- 1 b) (+ 1 (* 4 a))) 1) (> (* b (+ 1 (* 4 a))) (* 4 a))")
case("balanced-ladder","(= a 1) (= (* 5 b) 4) (= (* (- 1 b) (+ 1 (* 4 a))) 1)","sat")
case("single-total-energy","(= a 1) (= b 1) (> (* b (+ 1 (* 4 a))) (* 4 a))","sat")
case("gap-alias","(= (* 1001 (- a b)) 1000)",domain="Int")
case("sodium","(= a 4) (= (* 2 b) (+ a 2)) (distinct b 3)")
if '--queries' not in sys.argv:print(counts)
