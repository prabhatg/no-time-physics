"""SMT independent of the elimination routine. Each nonzero deletion is an explicit lost constraint."""
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
lines=['(set-logic QF_LIA)']
for k in 'ntpruvd':
    lines+= [f'(declare-const {k} Int)',f'(assert (and (<= 0 {k}) (< {k} 17)))']
eqs=['(- (+ n r) u)','(- (+ n u) v)','(- (+ t r) v)','(- t d)','(- (+ p r) d)']
for k,s in enumerate(eqs):
    lines.append(f'(define-fun h{k} () Bool (= (mod {s} 17) 0))')
all5='(and h0 h1 h2 h3 h4)'
def check(goal):
    lines.extend(['(push)',f'(assert {goal})','(check-sat)','(pop)'])
check(f'(and {all5} (= n 1) (= p 8))')
for expr in ['(- v r (* 2 n))','(- (+ p u) n d)','(- (+ t u) n v)','(- t (* 2 n))','(- d (* 2 n))']:
    check(f'(and {all5} (distinct (mod {expr} 17) 0))')
for k in range(5):
    check('(and (= n 1) '+' '.join(f'h{i}' if i!=k else f'(not h{i})' for i in range(5))+')')
text='\n'.join(lines)+'\n'
open('consistency.smt2','w').write(text)
z3 = CDLL(find_library("z3"))
z3.Z3_mk_config.restype = c_void_p
z3.Z3_mk_context.argtypes = [c_void_p]
z3.Z3_mk_context.restype = c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [c_void_p, c_char_p]
z3.Z3_eval_smtlib2_string.restype = c_char_p
z3.Z3_get_full_version.restype = c_char_p
ctx = z3.Z3_mk_context(z3.Z3_mk_config())
ans = z3.Z3_eval_smtlib2_string(ctx,text.encode()).decode().split()
print('Z3',z3.Z3_get_full_version().decode(), ans)
assert ans==['sat']+['unsat']*5+['sat']*5
