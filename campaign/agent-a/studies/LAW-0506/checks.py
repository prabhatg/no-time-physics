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
case('positive_m_singlet_zero','(>= a 0) (>= b 0) (>= c 0) (>= d 0) (>= e 0) (= (+ a b c d e) 0) (> (+ b c d e) 0)')
case('triplet_floor','(>= a 0) (>= b 0) (<= (* 3 c) (* 4 b)) (< (* 3 (- (* (+ 4 a) b) c)) (* 8 b))')
case('tuned_escape','(= a (- 1)) (= b 1) (= c 0) (< (+ (* a b) c) 0)','sat')
case('mass_clash','(>= a (/ 1 1000000000000)) (<= (* a 12208900000000000000) (/ 510999 1000000000))')
case('parity_majority','(>= a 0) (>= b 0) (= (+ a b) c) (< (* 2 a) c) (< (* 2 b) c)',domain='Int')
case('min_cost','(>= a 1) (<= (* 8 b) (* 3 a)) (>= c (- a (* 2 b))) (< (* 4 c) a)',domain='Int')
case('series_tail','(>= a 0) (<= a (/ 98 100)) (< (* 50 (- 7 (* (/ 49 8) a))) 16)')
case('holder_prefactor','(>= a 0) (<= (* a a) 3) (>= b 0) (<= (* b b) 50) (> (* 16 a (/ 289 4) (+ 1 b)) 20000)')
case('endpoint','(>= a 0) (>= b 0) (>= c 0) (<= a (* 16 b)) (<= (* c b) 16) (> (* a c) 256)')
case('uniform_rate','(>= a 0) (<= a 1) (< (* 10000 a) (* 4 a (+ 2000 a)))')
case('energy_preserved','(>= a 0) (<= a (* 64 b)) (<= (* 2000 c) (* 8 a)) (< (* 2 (- b c)) b)')
case('negative_mixed_reflection','(= a 4) (= (* b 3 a a a a) (- 2)) (< b 0)','sat')
case('finite_losses','(not (= (+ (* a b) (- (* a (+ a b (* a b)))) (* a a (+ 1 a b)) (- (* a a a))) 0))')
case('relative_sign','(= a 1) (= b (- 1)) (= (* a a) (* b b)) (distinct a b)','sat')
# Every sign pattern on a four-edge temporal/space corner and each ordered label pair.
from itertools import product, combinations
for k in product(range(2),repeat=4):
    n=sum(k)
    case('corner'+''.join(map(str,k)),f'(= a 0) (= (+ a {2*n}) 0) (distinct {n} 0)')
def sm(x):
    return str(x) if x>=0 else '(- '+str(-x)+')'
for u,w in product(range(4),repeat=2):
    # Entries of 3 T_i are 3 on the retained coordinate, 1 in the other block.
    def T(i,j,k):return 3 if i==j==k else int(j!=i and k!=i)
    for j,k in product(range(4),repeat=2):
        word=lambda i,h:sum(T(i,j,l)*T(h,l,k) for l in range(4))
        expected=9*(u==j==k)+3*(u!=j and u!=k)
        if w==u:
            bad=f'(distinct {word(u,w)} {expected})'
        else:
            # (v_u v_u^t v_w v_w^t)_{jk} with v_i=(4e_i-1)/sqrt(12)
            val=F((4*(w==j)-1)*(4*(u==k)-1)-(4*(u==j)-1)*(4*(w==k)-1),4)
            assert val.denominator==1
            bad=f'(distinct (- {word(u,w)} {word(w,u)}) {sm(int(val))})'
        case('matrix%d%d%d%d'%(u,w,j,k),bad)
# Private edges of the six faces cannot occur on any other face at this origin.
for i,j in combinations(range(4),2):
    for u,v in combinations(range(4),2):
        if (i,j)==(u,v):continue
        case('edge%d%d%d%d'%(i,j,u,v),f'(or (= {i} 4) (and (= {i} {u}) (= {j} {v})) (and (= {i} {v}) (= {j} {u})))',domain='Int')
print('results',counts)
