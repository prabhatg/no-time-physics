"""Integer SMT. Use the independently listed periodic energy values."""
from ctypes import CDLL,c_char_p,c_void_p
from ctypes.util import find_library
q=['(set-logic QF_LIA)','(declare-const d Int)','(declare-const a Int)','(declare-const b Int)']
v='0'
for k,c in enumerate([0,1,4,9,16,25,36,25,16,9,4,1]):
    v=f'(ite (= (mod z 12) {k}) {c} {v})'
q.append(f'(define-fun e ((z Int)) Int {v})')
q.append('(define-fun A () Bool (<= (- (e (+ d 3)) (e d)) a))')
q.append('(define-fun B () Bool (<= (- (e (- d 2)) (e d)) b))')
def query(test):
    q.extend(['(push)',f'(assert {test})','(check-sat)','(pop)'])
for lo,hi,qa,qb in [(-4,3,14,15),(-3,3,14,11)]:
    query(f'(and (<= {lo} d {hi}) (<= a {qa}) (<= b {qb}) (or (and A (> (+ d 3) {hi})) (and B (< (- d 2) {lo}))))')
query('(and (<= -4 d 3) (>= a 9) (>= b 4) (not A) (not B))')
query('(and (= d 1) (= a 15) A)')
query('(and (= d -3) (= b 16) B)')
# In hotB, d cannot exceed 3 at any step. Only A could first cross.
query('(and (<= d 3) (<= a 14) A (> (+ d 3) 3))')
# a,b now count positive whole turns. Shorter-than-witness obstructions.
query('(and (> a 0) (> b 0) (distinct a b) (< (+ (* 4 a) (* 6 b)) 14))')
query('(and (> a 0) (> b 0) (distinct a b) (<= (* 12 (- a b)) 3) (< (+ (* 4 a) (* 6 b)) 16))')
text='\n'.join(q)+'\n'
open('bounds.smt2','w').write(text)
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
assert ans==['unsat']*3+['sat']*2+['unsat']*3
