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
case('positive null product','(> a 0) (> b 0) (<= (* a b) 0)')
case('reciprocal boosts','(= (* a b) 1) (not (= (* c d) (* a c b d)))')
case('wrong boost weights','(= a 2) (= b 1) (= c 1) (distinct (* a b c c) (* c c))','sat')
case('convex timelike records','(>= a 1) (>= b 1) (>= c 0) (<= c 1) (< (+ (* a c) (* b (- 1 c))) 1)')
case('radiation is fixed','(= (+ (- 1 a) b) 0) (not (= b (- a 1)))')
case('positive loss','(>= a 1) (> b 0) (= (* b c) (- a 1)) (< c 0)')
case('coast no heat','(= a 1) (= b 3) (= (* b c) (- a 1)) (= c 0)','sat')
case('finite steady torque impossible','(= a (* b c)) (> b 0) (> c 0) (= (* d a) 0) (> d 0)')
case('extra torque','(= a 1) (= b (/ 3 4)) (= c (/ 1 4)) (= a (+ b c))','sat')
case('radar and radial force','(= (- a 1) (* b (- 1 c))) (> b 0) (= c 1) (> a 1)')
case('same clock different range','(= a 2) (= b 3) (= c 3) (= d 2) (= (* a b) (* c d)) (distinct b d)','sat')
case('circle transfer','(= (* a (+ 1 (* b b))) 1) (= c (* a b)) (distinct a (+ (* a a) (* c c)))')
case('rigid pole mismatch','(= (* a (+ 1 (* b b))) 1) (> b 0) (= a 1)')
case('steady box integer turns','(= a 0) (= b 0) (= c 5) (= c (* 5 (- 1 a))) (= (* b c) 0)','sat')
case('boosted clock with reduced radial response','(= a (/ 4 5)) (= b 5) (= c 1) (= (* b (- 1 a)) c)','sat')
case('phase from history can be turned off','(= a 2) (= b 0) (= c (+ 1 (* b (- a 1)))) (= c 1)','sat')
case('centroid velocity','(= (* a b) (- c d)) (distinct (- c (* a b)) d)')
case('mass phase endpoint','(= (* a b) (* 2 (- c d))) (= b 0) (distinct c d)')
case('passive short-memory floor','(>= a 0) (>= b (* (/ 919 1000) a)) (<= b (/ 49 10000)) (>= a (/ 54 10000))')
case('long tail evasion as moment budget','(= a (/ 1 205)) (= b (- 1 a)) (= c a) (<= c (/ 49 10000)) (> b (/ 99 100))','sat')
case('two-pole matched slope different second moment','(= a (/ 1 2)) (= b (/ 3 2)) (= (+ a b) 2) (> (+ (* a a) (* b b)) 2)','sat')
case('electron tenfold scale test','(>= a 350) (<= b 2) (<= a (* 10 b))')
case('LEP gross energy budget','(>= a 173) (<= b 4) (<= a b)')
case('LEP charged budget','(= a (/ 201 100)) (= b (/ 3666 1000)) (<= a b)','sat')
case('pulse derivative','(= (+ a b) 1) (distinct (+ (* c a) (* c b)) c)')
case('coherent count with no accumulated mismatch','(= a 2) (= b 5) (= c 10) (= d 4) (= (* a c) (* d b))','sat','Int')
case('binary on-support cap no correction','(> a 0) (> b 0) (<= c 1) (<= d 0) (= (+ (* a c) (* b d)) a) (or (< c 1) (< d 0))')
case('zero-weight escape','(= a 0) (= b 1) (= c 0) (= d 0) (= (+ (* a c) (* b d)) a)','sat')
case('mean drift escape','(= a 1) (= b 0) (< b a)','sat')
case('advance on closed slot','(= a 1) (= b 0) (= c 0) (= d 1) (= (+ a b) (+ c d))','sat')
case('gain on open slot','(= a (/ 1 5)) (= b (/ 5 3)) (= (* b (- 1 (* a a))) (* 2 (- 1 a))) (> b 1)','sat')
case('catch-up zero veto','(= a 0) (= b 2) (= (* b (- 1 (* a a))) (* 2 (- 1 a)))','sat')
case('catch-up all veto','(= a 1) (= b 1) (= (* b (- 1 (* a a))) (* 2 (- 1 a)))','sat')
case('two directions private streams','(= a 0) (= b 0) (<= (+ a b) 1)','sat')
case('direction split saturated','(= a (/ 1 2)) (= b (/ 1 2)) (= (+ a b) 1)','sat')
case('cannot serve both','(<= (+ a b) 1) (> a (/ 1 2)) (> b (/ 1 2))')
case('carry wrap','(= a 4) (= b 1) (= c 0) (= d 5) (= (+ a b) (+ c d))','sat','Int')
case('carry no wrap','(= a 3) (= b 1) (= c 4) (= d 0) (= (+ a b) (+ c d))','sat','Int')
case('two remainders cannot differ by modulus','(>= a 0) (< a c) (>= b 0) (< b c) (>= (- a b) c)',domain='Int')
case('phase alias','(= a 1) (= b 0) (= (+ (* a a) (* b b)) 1) (= (* 2 (- 1 a)) 0)','sat')
case('phase score contradiction','(> a 0) (>= b 0) (<= (* a b) (- 1 b)) (> (* (+ 1 a) b) 1)')
case('phase score equality','(= a 3) (= b (/ 1 4)) (= (* a b) (- 1 b))','sat')
case('no slope no visibility cap','(= a 0) (= b 1) (= (* a b) (- 1 b))','sat')
case('prior calibrated gain escape','(= a 3) (= b (/ 1 2)) (= c 4) (<= (* a b) (* c (- 1 b)))','sat')
case('count noise','(>= (+ a (* 2 b) c) 0) (= b (- c)) (< a c)')
print(counts)
