"""Independent necessary conditions for the two-history ambiguity with no refusals.
Relax all intermediate capacity limits. UNSAT here excludes all physical paths.
Concrete trace replay supplies sufficiency at the SAT bounds.
"""
from ctypes import CDLL,c_char_p,c_void_p
from ctypes.util import find_library
q=['(set-logic QF_LIA)']
def declare(var,limit):
    q.extend([f'(declare-const {var} Int)',f'(assert (and (<= 0 {var}) (<= {var} {limit})))'])
for v,cap in zip('abrs',[3,3,3,4]):
    declare(v,cap)
for k in '12':
    for var,mult in zip('abrs',[1,2,1,1]):
        declare(var+k,4)
        q.append(f'(assert (<= {var+k} {var}))')
        q.append(f'(define-fun {var.upper()+k} () Int (* {mult} (- (* 2 {var+k}) {var})))')
    q.extend([f'(assert (= A{k} R{k}))',f'(assert (= A{k} (+ B{k} S{k})))'])
q.extend(['(assert (= A1 A2))','(assert (> A1 0))','(assert (< B1 B2))',
          '(define-fun used () Int (+ a b r s))'])
for expr in ['(< used 6)','(= used 6)','(and (>= B1 0) (< used 7))',
             '(and (>= B1 0) (= used 7))','(and (> B1 0) (< used 11))','(and (> B1 0) (= used 11))',
             '(and (= A1 2) (= B1 0) (= B2 4) (< used 8))',
             '(and (= a 2) (= b 2) (= s 2) (= r 2) (= A1 2) (= B1 0) (= B2 4))']:
    q.extend(['(push)',f'(assert {expr})','(check-sat)','(pop)'])
text='\n'.join(q)+'\n'
open('limits.smt2','w').write(text)
z3 = CDLL(find_library("z3"))
z3.Z3_mk_config.restype = c_void_p
z3.Z3_mk_context.argtypes = [c_void_p]
z3.Z3_mk_context.restype = c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [c_void_p, c_char_p]
z3.Z3_eval_smtlib2_string.restype = c_char_p
z3.Z3_get_full_version.restype = c_char_p
ctx = z3.Z3_mk_context(z3.Z3_mk_config())
ans = z3.Z3_eval_smtlib2_string(ctx,text.encode()).decode().split()
print('Z3',z3.Z3_get_full_version().decode(),ans)
assert ans==['unsat','sat']*4
