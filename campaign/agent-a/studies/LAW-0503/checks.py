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
# Cases on pairs of axes, with independent integer signed net kicks
for k in range(1,17):
    parity=(k*k*3)%2
    case('pair sum M='+str(k),f'(= (+ a b) {k*k}) (= (+ c d) {k*k}) (= (+ e f) {k*k}) (distinct (mod (+ (- a b) (- c d) (- e f)) 2) {parity})',domain='Int')
    # Relaxed integer triple count at equal half totals. Feasibility alone does not guarantee a word.
    case('plane order M='+str(2*k),f'(= (* 6 a) {k**3})','sat' if k%6==0 else 'unsat','Int')
for t in range(6):
    case('residue '+str(t),f'(= a {t}) (distinct (mod (* a a a) 6) a)',domain='Int')
for m in range(1,10):
    case('unit flux block '+str(m),f'(= a {m}) (>= b 0) (= (+ (* a a) b) 1)','sat' if m==1 else 'unsat','Int')
case('spin 3/2 allowed','(= a 1) (= b 3) (= (+ a b) 4) (distinct a b)','sat')
case('gain rescales','(= a 2) (= b 3) (= c (/ 1 2)) (= d (/ 1 3)) (= (* a c) (* b d)) (distinct a b)','sat')
case('positive scalar bracket','(> a 0) (= (* a a) a) (distinct a 1)')
case('diagonal contact','(> a 0) (> b 0) (> c 0) (= a (* b c)) (= b (* c a)) (= c (* a b)) (distinct a 1)')
case('dark pair','(= (+ (* a a) (* b b) (* c c)) 0) (or (distinct a 0) (distinct b 0) (distinct c 0))')
case('commuting pencil','(distinct a 0) (distinct (- (* b a) (* a b)) 0)')
case('signed traces','(distinct a 0) (distinct b 0) (distinct c 0) (= (+ d (* a b c)) (- d (* a b c)))')
case('rational witness','(= a (/ 3 5)) (= b (/ 4 5)) (= (- (* 3 a a) (* b b b)) (/ 71 125)) (= (+ (* 3 a a) (* b b b)) (/ 199 125))','sat')
case('visible shear','(= (+ a b c) 0) (= (* 2 (+ (* a a) (* b b) (* c c) (* 2 d d))) (* e e)) (<= (* 4 c c) (* e e)) (< (* 4 (+ (* (- a b) (- a b)) (* 4 d d))) (* e e))')
case('blind quadrupole','(= a 1) (= b 1) (= c (- 2)) (= (+ a b c) 0) (= (- a b) 0)','sat')
case('envelope','(> a 0) (> b 0) (>= c (* a a)) (<= c (* 36 b b)) (> a (* 6 b))')
case('lower modes projected','(= (+ a b) c) (= (+ d e) f) (= (+ (* a b) (* d e)) 0) (< (+ (* c c) (* f f)) (+ (* a a) (* d d)))')
case('0502 cutoff','(>= a 0) (<= a 59) (distinct (<= a 42) (< (* 1000000 a) (* 712245 59)))',domain='Int')
if '--queries' not in sys.argv:print(counts)
