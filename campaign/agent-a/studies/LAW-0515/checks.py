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
case('absorb','(distinct (+ a (- b c) (- d e) (- f g)) (+ (+ a (- d e)) (- (+ b f) (+ c g))))')
case('fixed-rate','(distinct (- (- a b) (- a c)) (- c b))')
case('incidence','(distinct (+ (- b a) (- d b)) (+ (- c a) (- d c)))')
case('unique-null','(= (- (+ a c)) 0) (= (- a b) 0) (= (- c d) 0) (= (+ b d) 0) (or (distinct a b) (distinct c d) (distinct a (- d)))')
case('tree','(= a 0) (= b 1) (= d 3) (= c 1) (= e (- 2)) (distinct (+ (- b a) (- d b)) (+ (- c e) (- d c)))','sat')
case('lower','(> a 0) (<= a 133) (>= b 156) (< (* 133 b) (* 156 a))')
case('common-step','(distinct (- (- (+ a e) (+ b f)) (- (+ c e) (+ d f))) (- (- a b) (- c d)))')
case('population-step','(= a 1) (= b 0) (= c (- 1)) (= (+ a c) b)','sat')
case('energy','(distinct (+ a (* (- b 1) a)) (* a b))')
case('elastic-mass','(> a 0) (> b 0) (= c (- a b)) (= (* c c) (+ (* a a) (* b b)))')
case('field','(> a 0) (> b 0) (distinct (* (/ a b) (/ b a)) 1)')
# Order of vertices x, bx, ax, abx. Check every possible step and absorber.
for mask in product([0,1],repeat=4):
    x,y,u,v=mask
    name=''.join(map(str,mask))
    gs=f'(+ (* {u-x} a) (* {v-u} b) (* {x-y} c) (* {y-v} d))'.replace('* -1 ','* (- 1) ')
    def band(k,q):
        return f'(* (- {k} 1) {q})'
    loss='(+ '+' '.join(f'(- {band(i,q)} {band(j,q)})' for i,j,q in [(u,x,'a'),(v,u,'b'),(x,y,'c'),(y,v,'d')])+')'
    case('absorber-'+name,f'(distinct {gs} {loss})')
    ordered=x>=y>=u>=v
    case('cut-'+name,' '.join(f'({("<" if m else ">=")} {i} a)' for i,m in enumerate(mask)) + (' (= a (/ %d 2))'%(2*sum(mask)-1) if ordered else ''),'sat' if ordered else 'unsat')
# Charge and color labels on neutral donors. A donor gives up one quantum per birth.
for n in range(1,33):
    for q in [-1,0,1]:
        case(f'block-{n}-{q}',f'(= a {n}) (= b {str(q) if q>=0 else "(- 1)"}) (or (distinct (+ a 1) (+ (+ a 1) 0)) (distinct (+ b c) (+ b c 0)) (distinct (+ (* a d) e) (+ (* (+ a 1) d) (- e d))))')
if '--queries' not in sys.argv:print(counts)
