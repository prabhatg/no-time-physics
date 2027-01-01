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
# All p e g h outcomes conditional on kinematics.
def term(x,b):return x if b else '(- 1 '+x+')'
terms=[]
for m in product([0,1],repeat=4):
    row=' '.join(term(x,b) for x,b in zip('abcd',m))
    terms.append('(* '+row+')')
    u=term('(* e (* f g))',m[0])
    v=term('(* (* e f) g)',m[0])
    rest=' '.join(term(x,b) for x,b in zip('bcd',m[1:]))
    case('thinning-'+''.join(map(str,m)),f'(distinct (* {u} {rest}) (* {v} {rest}))')
case('normalization','(distinct (+ '+' '.join(terms)+') 1)')
case('electron-only','(distinct (+ (* a b) (* (- 1 a) b)) b)')
case('common-loss','(= (* 8881 a) 8778) (= b (/ 97 100)) (= c (* b a)) (> c 0) (< c b)','sat')
case('dark','(= (* a 8881) 8778) (= (* a b) 8778) (distinct b 8881)')
case('atom','(>= a 0) (<= (* a 7457 7457) 40000) (>= (- 1 (/ 1 (^ (+ 1 a) 4))) (/ 29 10000))')
case('transfer','(>= a 0) (<= (* 2 a a (/ 895 1000)) 40000) (>= (* a (/ 461 100000000)) (/ 69 100000))')
case('visibility-bound','(>= a 0) (<= a (/ 29 10000)) (>= b (/ 22 100)) (<= b a)')
case('scale-break','(= a (/ 108 1000)) (< (- 1 (* a a)) 1) (> (- 1 (* a a)) (/ 926 1000)) (> (* a a) (/ 115 10000))','sat')
case('pole','(distinct (- (* (+ 1 (* 3 a)) (+ 1 (* 8 a))) (* 4 a 6 a)) (+ 1 (* 11 a)))')
case('slope','(> a 0) (>= b 0) (<= (+ a b) 0)')
case('source','(>= a 0) (>= b 0) (> c 0) (<= (+ a (* c b)) 0) (> b 0)')
case('inverse','(>= a 0) (<= a 2) (<= b 1) (< (* a (- 1 (/ a 2)) (- 1 b)) 0)')
case('slope-cross','(<= (- (/ 105000 1002001) (/ 2 134217728) (/ 1 10000) (/ 204 550000)) (/ 1 10))')
case('mass-cross','(<= (- (/ 99 2000) (/ 18 550)) (/ 1001 100000))')
for i,j in product([0,1],repeat=2):
    W=[48,72][i]
    v=[537,1137][j]
    case('positive-edge-%s%s'%(i,j),f'(= (* 8881 800 a) (* 60 103)) (>= (* a {v}) {W})')
    case('positive-space-%s%s'%(i,j),f'(= (* 8881 a) (* 60 103)) (>= a {W})')
def y(w,v,A='a',B='b',D='c'):return f'(- (* {w} {A}) {B} (* {D} {v}))'
v=[(48,537),(48,1137),(72,537),(72,1137)]
r=[y(*x) for x in v]
case('crossed-unique',' '.join(f'(= {y(*x)} {y(*x,"d","e","f")})' for x in v[:3])+' (or (distinct a d) (distinct b e) (distinct c f))')
case('closure',f'(distinct (+ {r[0]} {r[3]}) (+ {r[1]} {r[2]}))')
for i in (0,1):
    case('fixed-arm-'+str(i),' '.join(f'(= {y(*x)} {y(*x,"d","e","f")})' for x in v if x[i]==v[0][i])+
         ' (= a 1) (= b 1) (= c 0) '+['(= d (/ 99 100)) (= e (/ 52 100)) (= f 0)','(= d 1) (= e (/ 463 1000)) (= f (/ 1 1000))'][i],'sat')
# Exact rational independent reconstruction of the published BL1 intercept weights.
import ast
from pathlib import Path
src=ast.parse(Path('trap.py').read_text())
def table(n):
    obj=next(t.value.args[0] for t in src.body if isinstance(t,ast.Assign) and getattr(t.targets[0],'id','')==n)
    return ast.literal_eval(obj)
rows=table('a')
ep,eh=[[F(str(t)) for t in table(n)] for n in ('ep','eh')]
w=[1/F(str(r[8]))**2 for r in rows]
x=[F(str(r[9])) for r in rows]
S,T,U=[sum(b*c**k for b,c in zip(w,x)) for k in (0,1,2)]
weights=[b*(U-T*c)/(S*U-T**2)*F(str(r[7])) for b,c,r in zip(w,x,rows)]
def smt(a):
    t=f'(/ {abs(a.numerator)} {a.denominator})'
    return t if a>=0 else '(- '+t+')'
for rounded in [False,True]:
    h=F(1,20) if rounded else 0
    constraints=[]
    for i,(m,p,t) in enumerate(zip(weights,ep,eh)):
        vals=[0,m*((t-h)/(p+h)-1)/100,m*((t+h)/(p-h)-1)/100]
        constraints.append(f'(<= {smt(min(vals))} x{i} {smt(max(vals))})')
    aggregate='(+ '+' '.join(f'x{i}' for i in range(13))+')'
    formula='(and '+' '.join(constraints)+f' (< {aggregate} (- {smt(F(29 if rounded else 285,100 if rounded else 1000))})))'
    case('all-8192-corners-'+str(rounded),'(exists ('+' '.join(f'(x{i} Real)' for i in range(13))+') '+formula+')')
if '--queries' not in sys.argv:print('counts',counts)
