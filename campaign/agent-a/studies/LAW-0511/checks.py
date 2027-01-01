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
case('positive-current','(> a 0) (<= (* b b) (* 2 a c)) (<= c d) (> (* b b) (* 2 a d))')
case('weight','(>= a 0) (>= b 0) (>= c 0) (or (= a 0) (>= a b)) (< (* a a c) (* b a c))')
case('leak','(> a 0) (>= e 0) (<= (* a b) c) (<= c (* e d)) (<= d f) (> (* a b) (* e f))')
case('zero-pair','(= a 0) (= b 1) (= c 1) (<= (* a a) (* b c))','sat')
case('wilson','(>= a 0) (>= b 0) (>= c 0) (> (+ a b c) 0) (<= (+ a b c (* a b) (* a c) (* b c)) 0)')
case('scalar-gap','(<= a 0.05) (>= a 0) (or (< (- 0.5 a) 0.45) (< (- 1 (* 8 a)) 0.45))')
case('residue-factor','(> a 0) (> b 0) (= (* c (+ a b)) a) (>= c 1)')
case('renormalization','(= (* a b) (* c d d)) (= e (* c d)) (distinct (* e e) (* a b c))')
case('response','(>= a 0) (<= a 0.01) (<= b 1.01) (>= b (- 1.01)) (>= (+ (/ (* b b) 3) (/ a 4)) 0.343)')
case('passive','(> a 0) (<= b a) (= b (* c c a)) (> c 1)')
case('loss','(>= a 1.04) (> b 0.925) (<= (* a a b) 1)')
case('regeneration','(= a (/ 625 676)) (= b 1) (= c (/ 26 25)) (= b (* a c c))','sat')
case('landau','(> a 0) (>= b 1) (<= (* 2 b a a a) 0)')
case('power','(> a 0) (= b (* 4 a)) (= (* 2 a) (* 2 b))',domain='Int')
# Displacement costs in A and B. Weight-1 walk in the 5-orbital chain
# leaves 0, touches 4 via 3, returns. All other self-loops except 4 absent.
for n in range(1,9):
    letters='abcdefghi'[:n+1]
    steps=['(= a 0)','(= '+letters[-1]+' 0)']
    for x,y in zip(letters,letters[1:]):
        steps += [f'(>= {y} 0) (<= {y} 4)',f'(or (= {x} (+ 1 {y})) (= {y} (+ 1 {x})) (and (= {x} 4) (= {y} 4)))']
    steps+=['(or '+' '.join(f'(= {x} 4)' for x in letters)+')']
    case('walk-'+str(n),' '.join(steps),'sat' if n==8 else 'unsat','Int')
# Enumerate mandatory and optional flips on each oriented vacuum plaquette.
# Mask bit i chooses the head of edge i, otherwise the tail.
for i,order in enumerate(permutations(range(4))):
    for mask in range(16):
        tail=[(k+((mask>>k)&1))%4 for k in order]
        terms=' '.join(f'(= {x} {tail.count(j)}) (= (mod {x} 2) 0)' for j,x in enumerate('abcd'))
        case(f'square-{i}-{mask}',terms,'sat' if mask in (5,10) else 'unsat','Int')
for n in range(8):
    # Link memory. A single reflection after n neutral steps cannot reset under 7.
    a='abcdefgh'[:n+1]
    for j in range(n+1):
        terms=[f'(= a {7 if j==0 else 0})']
        for i,(p,q) in enumerate(zip(a,a[1:])):
            u=f'(- 7 {p})' if j==i and j>0 else p
            terms.extend([f'(>= {q} 0) (<= {q} 7)',f'(or (= {q} (+ {u} 1)) (= {q} (- {u} 1)))'])
        terms+=[f'(= {a[-1]} {7 if j==n and n!=0 else 0})']
        # If j=n>0 the reflection is after the last step rather than before it.
        if j==n and n>0: terms=[s.replace(f'(- 7 {a[-2]})',a[-2]) for s in terms]
        case(f'reflect-{n}-{j}',' '.join(terms),'sat' if n==7 else 'unsat','Int')
if '--queries' not in sys.argv: print(counts)
