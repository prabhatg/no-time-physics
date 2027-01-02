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
case('work','(distinct (- (* a (+ b c)) (+ (* a b) d)) (- (* a c) d))')
case('crossing','(> a 0) (> b 0) (> c 0) (= (* b d) (* (- 3) a a e)) (> d 0) (= (* c f) (* a e)) (>= f 0)')
case('downward_stable','(= a 1) (= b 1) (= c 1) (= d (- 3)) (= e 1) (= f 1) (= (* b d) (* (- 3) a a e)) (= (* c f) (* a e))','sat')
case('visibility','(> (* 2 a) (+ 1 (* a a)))')
case('positive_enthalpy','(> a 0) (<= (+ (* a (+ 1 (* a a)) (+ 1 (* a a))) 1 (- (* a a))) 0)')
case('crossing_speed','(= (* a 16) (- 4)) (distinct (* 4 a) (- 1))')
case('phase_bound','(= (+ (* a a) (* b b)) 1) (> (* b b) (* 2 (- 1 a)))')
case('common_tick','(= a 0) (= b 1) (= c 0) (= (+ (* a a) (* b b)) 1) (= c (- 1 (+ (* a a) (* b b))))','sat')
case('mass_dilution','(> a b) (> b 0) (<= (* a (+ 1 (* a a))) (* b (+ 1 (* b b))))')
case('neutral_exchange','(= (+ a b) (+ a c)) (= c 0) (distinct b 0)','unsat','Int')
case('spectator_singlet','(= (mod (+ a b) 3) 0) (= b 0) (= a 1)','unsat','Int')
case('field_identity','(> a 0) (> b 0) (= (* c a) b) (= (* d b) a) (distinct (* c d) 1)')
case('field_control','(= a 1) (= b 1) (= c 1) (= d (/ 118478 100000)) (= (* c d) (/ 118478 100000))','sat')
for k in range(1,65):
    case('copies_%d'%k,f'(= (* {2**k} a) 1) (>= (- 1 a) 1)')
# Exact rational witnesses at the sampled rational densities (square roots cleared).
for x in map(F,['.01','.1','.25','.5','1','2','3','10','100']):
    n=3*x*x-6*x-1
    case('speed_sign_'+str(x),f'(= a (/ {x.numerator} {x.denominator})) ({"<=" if n>0 else ">="} (- (* 3 a a) (* 6 a) 1) 0)')
    for L in [2,100]:
        case('clump_'+str(x)+'_'+str(L),f'(= a (/ {x.numerator} {x.denominator})) (= (* b b) {L}) (> b 0) (>= (+ 1 a) (* b (+ 1 (* {L} a))))')
# Exact prospective binomial rejection set and four independent tails.
for distance in (44,45):
    for sign in (-1,1):
        case(f'parity_{distance}_{sign}',f'(= a {500+sign*distance}) '+('(and (< 455 a) (< a 545))' if distance==45 else '(or (<= a 455) (>= a 545))'),domain='Int')
if '--queries' not in sys.argv: print('total',sum(counts.values()),'sat',counts['sat'],'unsat',counts['unsat'])
