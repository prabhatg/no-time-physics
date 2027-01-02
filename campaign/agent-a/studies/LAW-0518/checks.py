"""Exact real-arithmetic obligations, evaluated by system libz3."""
import ctypes as c
import sys
from fractions import Fraction
z=c.CDLL('libz3.so.4')
def api(name,ret,*args):
    fn=getattr(z,'Z3_'+name); fn.restype=ret; fn.argtypes=args; return fn
P,B=c.c_void_p,c.c_char_p
if '--version' in sys.argv:
    print(api('get_full_version',B)().decode()); sys.exit(0)
cfg=api('mk_config',P)()
ctx=api('mk_context',P,P)(cfg)
run=api('eval_smtlib2_string',B,P,B)
counts={'sat':0,'unsat':0}
def case(label,terms,expected='unsat'):
    query='(reset) (set-option :timeout 5000) '+''.join(f'(declare-const {a} Real)' for a in 'x r f d h g a b c k y u v w s t'.split())+'(assert (and '+terms+')) (check-sat)'
    if '--queries' in sys.argv: print('; '+label+'\n'+query)
    ans=run(ctx,query.encode()).decode().strip()
    assert ans==expected,(label,ans,query)
    counts[ans]+=1
    if '--queries' not in sys.argv: print(label,ans)
model='(> x 0) (> r 0) (= (* r r) (+ 1 (* x x))) (= (* 2 f) (- (+ 1 x) r)) (= (* 2 r d) (- r x))'
case('positive_f',model+' (<= f 0)')
case('half_dust_bound',model+' (>= (* 2 f) x)')
case('positive_derivative',model+' (<= d 0)')
case('deceleration',model+' (<= (+ x (* (- 2) f) (* 3 x d)) 0)')
case('positive_inertia',model+' (<= (* x (+ 1 d)) 0)')
case('negative_curvature',model+' (= (* 2 r r r h) (- 1)) (>= h 0)')
case('negative_speed',model+' (= (* 2 r r r h) (- 1)) (= (* a (+ 1 d)) (* x h)) (>= a 0)')
case('metric_identity',model+' (= (* 2 r r r h) (- 1)) (= (* 4 r r r r g) 1) (distinct h (* (- 2) r g))')
case('stable_root_impossible','(> a 0) (> b 0) (<= y 0) (>= (+ y (* b y y)) 0) (= (+ y (* b y y)) a) (>= y (- (/ 1 b)))')
case('distinct_positive_roots','(> a 0) (> b 0) (>= y 0) (>= u 0) (= (+ y (* b y y)) a) (= (+ u (* b u u)) a) (distinct y u)')
case('relaxed_schur','(> a 0) (= (* a h) (- (* b b))) (distinct b 0) (>= h 0)')
case('affine_two_gap_bound','(> a 0) (> b 0) (<= a b) (>= c 0) (>= d 0) (= g (+ c d)) (= h (* (- 2) (+ (* a c) (* b d)))) (or (> (* (- 2) b g) h) (> h (* (- 2) a g)))')
case('affine_static_no_curvature_control','(= a 1) (= b 0) (= (* a h) (- (* b b))) (= h 0)','sat')
case('growing_mode_control','(= a 2) (= b 1) (= y 1) (= (+ y (* b y y)) a)','sat')
case('positive_direct_stiffness_escape','(= a 1) (= b 1) (= c 2) (= (* a h) (- (* a c) (* b b))) (> h 0)','sat')
for q in ['.001','.01','.1','.25','.5','1','2','4','10','100','1000']:
    F=Fraction(q)
    p=f'(= x (/ {F.numerator} {F.denominator})) '+model
    case('spectrum_'+q,p+' (distinct (* f (- (+ 1 x) f)) (/ x 2))')
    case('accel_'+q,p+' (<= (+ x (* (- 2) f) (* 3 x d)) 0)')
    case('metric_'+q,p+' (= (* 2 r r r h) (- 1)) (= (* 4 r r r r g) 1) (distinct h (* (- 2) r g))')
if '--queries' not in sys.argv: print('total',sum(counts.values()),'unsat',counts['unsat'],'sat',counts['sat'])
