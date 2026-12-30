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
case("energy-shell","(= c (+ a b)) (distinct c (+ (+ a d) (- b d)))")
case("beam-splitter","(= (+ (* a a) (* b b)) 1) (distinct (+ (^ (- (* a x0) (* b d)) 2) (^ (+ (* b x0) (* a d)) 2)) (+ (* x0 x0) (* d d)))".replace('x0','c'))
case("counting","(= a 3) (= b 4) (= (+ a b) 7) (= (+ (+ a 1) (- b 1)) 7)","sat",domain="Int")
case("no-local-step","(= a b) (distinct (* a c) (* b c))")
case("missing","(= a (/ 1 2)) (= b (^ a 8)) (= (* b 256) 1)","sat")
case("denominator","(>= a 0) (< a 1) (<= b 1) (<= (+ 1 (* a a) (* (- 2) a b)) 0)")
case("circle","(= (* 3 (+ (* a a) (* b b))) (- (* 4 a) 1)) (< (* 3 a) 1)")
case("floor","(>= (* 3 a) 1) (< (* 9 (+ (* a a) (* b b))) 1)")
case("saturation","(= (* 3 a) 1) (= b 0) (= (* 3 (+ (* a a) (* b b))) (- (* 4 a) 1))","sat")
case("pair-cap","(>= (* 9 a) 1) (= (* 2 b) (- 1 a)) (> (* 9 b) 4)")
case("pair-edge","(= (* 9 a) 1) (= (* 9 b) 4) (= (* 2 b) (- 1 a))","sat")
case("unmatched","(= (* 3 (+ (* a a) (* b b))) (- (* 4 a) 1)) (= (+ (* a a) (* b b)) a) (< a 1)")
case("prompt-prob","(= a (/ 1 2)) (= b (/ 1 4)) (= c (/ 3 8)) (= (+ (* (- 1 a) b) c) (- 1 a))","sat")
case("prompt-circle","(= a (+ (* a a) (* b b))) (distinct (+ (^ (- (* 2 a) 1) 2) (^ (* 2 b) 2)) 1)")
case("anchor","(>= a 0) (>= b 0) (<= (- 1 a) (* c (+ 1 a))) (<= (* b (+ 3 c)) (- 3 c)) (> (* b (+ 2 a)) (+ 1 (* 2 a)))")
case("contrast-loss","(= a (/ 1 3)) (= b (/ 3 19)) (= c (/ 9 10)) (= (* c (+ 1 (* a b))) (- 1 (* a b)))","sat")
case("counter-binary","(= (+ (* a a) (* b b)) 1) (distinct (+ (* c (+ (^ (+ 1 a) 2) (* b b))) (^ (- 1 c) 2)) (+ (^ (+ 1 (* c a)) 2) (^ (* c b) 2)))")
case("bright","(= a (/ 1 2)) (= (* b (^ (+ 1 a) 2)) (^ (- 1 a) 2)) (distinct (* 9 (- 1 (* 2 b))) 7)")
case("dark","(= a (/ 1 2)) (= b 1) (= (* b (^ (- 1 a) 2)) (^ (- 1 a) 2))","sat")
case("memory","(>= a 0) (>= b 0) (<= (+ a b) 1) (<= a 1) (> (+ (* 2 a) b) 2)")
case("counter-wrap","(= a 0) (= b 4) (= (mod a 4) (mod b 4)) (distinct a b)","sat",domain="Int")
case("conditioned","(= a 1) (= b 0) (= c (- 1 (* 2 b))) (= c 1)","sat")
case("same-marginals","(= a (/ 1 2)) (= b a) (= c 1) (= d (/ 1 9)) (distinct c d)","sat")
case("harmonic","(= a (* 4 (- 1 b))) (distinct (* 8 (- 1 (* b b))) (- (* 4 a) (/ (* a a) 2)))")
case("harmonic-flat","(> a 0) (= (* 4 a) (- (* 4 a) (/ (* a a) 2)))")
case("continuum","(= a 4) (= b (* 4 a)) (= (* (+ 1 b) c) 1) (= (* 17 c) 1)","sat")
case("geometric","(= a 4) (= b (- (* 4 a) (/ (* a a) 2))) (= (* (+ 1 b) c) 1) (= (* 9 c) 1)","sat")
case("prompt-harmonic","(= a 4) (= (* (^ (- 1 (/ a 9)) 2) b) (* 4 a)) (= (* (+ 1 b) c) 1) (distinct (* 1321 c) 25)")
case("same-step","(= a 1) (= b 1) (= c (+ a b)) (distinct c 2)")
case("opposite-step","(= a 1) (= b (- 1)) (= c (+ a b)) (= c 0)","sat")
case("nonlinear","(= a 2) (= b 4) (= c (/ 36 5)) (distinct b c)","sat")
case("three-settings","(>= a 0) (>= b 0) (>= c 0) (< (* 2 a) 1) (< (* 2 b) 1) (< (* 2 c) 1) (>= (+ a b) 1)")
case("parity-cap","(>= a 0) (<= a 1) (= b (- 1 a)) (<= (+ (* c c) (* d d)) (* a b)) (> (* 4 (+ (* c c) (* d d))) (- 1 (^ (- a b) 2)))")
case("split-no-signal","(= a 0) (<= (+ (* c c) (* d d)) (* a (- 1 a))) (distinct c 0)")
case("shell-one","(= (* 2 a) 1) (= (* 2 b) 1) (= (* 2 c) 1) (= (* a b) (* c c))","sat")
case("leak","(>= a 0) (<= (* 100 a) 1) (> (* 10000 a (- 1 a)) 99)")
case("gap-preserved","(distinct a b) (= (+ a c) (+ b c))")
case("same-energy","(= a 1) (= b 0) (= c 2) (= d 3) (= (+ a c) (+ b d)) (distinct a b)","sat")
case("convex-cap","(>= a 0) (<= a 1) (= b (+ (* a c) (* (- 1 a) d))) (> (+ (* a c (- 1 c)) (* (- 1 a) d (- 1 d))) (* b (- 1 b)))")
if '--queries' not in sys.argv: print(counts)
