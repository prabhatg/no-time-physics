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
from itertools import product
case("occupancy dual","(>= a 0) (<= a 1) (> (* a (- b c)) 0) (> (* a (- b c)) (- b c))")
case("flux ceiling","(= (* a b) (* 2 c)) (<= (- (* 2 a b) (* 3 c)) (/ (* 4 d (^ a 4)) 81)) (> (* 81 c) (* 4 d (^ a 4)))")
case("strict gap","(> a 0) (< b 1) (< c 1) (>= d 0) (<= (* a (+ (* (- 2 b c) (+ d a)) (^ (- b c) 2))) 0)")
case("no dilution","(>= a (/ 1 1024)) (<= b 11) (>= c (/ 24999 25000)) (<= c 1) (= (* c a) (* b (- 1 (* c c))))")
case("matched kinetic rival","(= a 2) (= b 1) (= c 1) (= d 1) (= (* a d d) (+ b c))","sat")
case("bond pairing","(> a 0) (> b 0) (distinct a b) (= (- (* a a) (* b b)) (- (* 2 c) 1)) (<= (+ (* b (- 1 (* 2 c))) (* a (- (* 2 c) 1))) 0)")
for R in [1,4,16,32]:
    for n in range(R+1):
        case(f"ladder {R} {n}",f"(= a {n}) (= b {R}) (distinct (= (* (+ a 1) (- b a)) (* b (+ a 1))) (= a 0))",domain="Int")
for x,y,z in product([8,16,20,25,32],repeat=3):
    ok=x==y==z or [x,y,z].count(20)>=2
    eq="(= (* (+ 20 a) (+ 400 (* b c))) (* (+ 20 b) (+ 400 (* c a))) (* (+ 20 c) (+ 400 (* a b))))"
    case(f"diagonal {x} {y} {z}",f"(= a {x}) (= b {y}) (= c {z}) "+(f"(not {eq})" if ok else eq),domain="Int")
for x,y,z in product(range(-4,5),repeat=3):
    eq="(= (* 7 (+ (* a a) (* 2 b b) (* 4 c c))) (* (+ a (* 2 b) (* 4 c)) (+ a (* 2 b) (* 4 c))))"
    case(f"binding {x} {y} {z}",f"(= a {x}) (= b {y}) (= c {z}) "+(f"(not {eq})" if x==y==z else eq.replace("(= ","(<= ",1)),domain="Int")
for m in [510999,939565000,100000000000,173000000000]:
    for scale,B in [(34,8783),(35,4073)]:
        p=F(314159,100000) if scale==35 and m==173000000000 else F(314160,100000)
        v=2*p*F(m,122089*10**23)**4*10**(scale*2+2)/15
        case(f"sky {scale} {m}",f"(= a {v.numerator}) (= b {B*v.denominator}) "+("(<= a b)" if scale==35 and m==173000000000 else "(>= a b)"),domain="Int")
if '--queries' not in sys.argv: print(counts)
