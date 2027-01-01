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
from itertools import product,permutations
def norm(x):return f'(ite (< {x} 0) (- {x}) {x})'
for n in range(1,9):
    terms=' '.join(f'(= (mod {x} 8) 0)' for x in 'abc')
    case('distance-'+str(n),terms+f' (= (+ {norm("a")} {norm("b")} {norm("c")}) {n})'+(' (= a 8)' if n==8 else ''),'sat' if n==8 else 'unsat','Int')
for n in range(8):
    good=n in [0,4]
    case('reflect-'+str(n),f'(= a {n}) (= (mod (* 2 a) 8) 0)'+(' (= b 0)' if good else ''),'sat' if good else 'unsat','Int')
for mask in range(256):
    # Bits 0..7 for the surviving binary vectors. Test all cubic subgroups.
    H=[i for i in range(8) if mask>>i&1]
    tests=['(= a 1)','(= b 0)','(= c 0)','(= e 0)','(= d f)','(= f g)']
    for i in H:
        for j in H:
            tests.append('(= '+'abcdefgh'[i^j]+' 1)')
    pins=' '.join(f'(= {x} {(mask>>i)&1})' for i,x in enumerate('abcdefgh'))
    case('subgroup-'+str(mask),pins+' '+' '.join(tests),'sat' if mask in [1,129,105] else 'unsat','Int')
case('matter-fast','(>= a 0) (<= a 92) (>= b 0) (<= b 163) (>= c 90) (>= (* 2187 a a b b) (* 53 64 100 16384 c))')
case('retention','(>= a 128) (>= b 0.5) (>= c 4) (<= (* a b c) 230)')
case('rest-penalty','(>= a (- 27)) (>= b 128) (>= c 10.038) (>= d 0.18) (<= (+ a (* b c d)) 203)')
case('tag-leakage','(>= a 0) (< a 1) (<= (- 1 a) 0)')
case('phase-sharing','(> a 0) (> b 0) (distinct (* 4 a b) (- (* (+ a b) (+ a b)) (* (- a b) (- a b))))')
case('contact','(> a 0) (> b 0) (distinct a b) (<= (* (- a b) (- a b)) 0)')
case('quartic','(distinct a 0) (= (* 64 a a a a) (* a a a a))')
case('disconnected','(= a 0) (= b 1) (= (* a b) 0)','sat')
case('exponents','(= a 4) (= b 0) (= (+ b c) (* 2 a)) (distinct c 8)',domain='Int')
case('mass-identity','(= (* 2 a b c) (* d e)) (distinct (* 128 a b c d) (* 64 d d e))')
if '--queries' not in sys.argv: print('counts',counts)
