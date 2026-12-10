"""SMT checks of reset links. h(x,N−x) is a canonical residue, so equality is literal."""
from pathlib import Path
from ctypes import CDLL,c_char_p,c_void_p
from ctypes.util import find_library
ROOT = Path(__file__).resolve().parent
def h(n,x):
    return f'h{n}_{x}' if x else '0'
query=['(set-logic QF_LIA)']
old=[]
flags=[]
any_nonzero=[]
for n in range(2,17):
    for x in range(n-1):
        a,b=h(n,x),h(n,x+1)
        flag=f't{n}_{x}'
        flags.append(flag)
        query.extend([f'(declare-const {b} Int)',f'(assert (and (<= 0 {b}) (< {b} 17)))',
                      f'(declare-const {flag} Bool)', f'(assert (= {flag} (= {a} {b})))'])
        if x==0 or n==16 and x<8 or n==15 and x<7:
            old.append(flag)
        any_nonzero.append(f'(> {b} 0)')
query+=['(assert (or '+' '.join(any_nonzero)+'))']
def check(items):
    return '(check-sat-assuming ('+' '.join(items)+'))'
query+=['(push)','(assert (= h4_2 4))',check(old),'(pop)',check(flags)]
for i in range(120):
    query.append(check(flags[:i]+flags[i+1:]))
text='\n'.join(query)+'\n'
z3 = CDLL(find_library("z3"))
z3.Z3_mk_config.restype = c_void_p
z3.Z3_mk_context.argtypes = [c_void_p]
z3.Z3_mk_context.restype = c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [c_void_p, c_char_p]
z3.Z3_eval_smtlib2_string.restype = c_char_p
z3.Z3_get_full_version.restype = c_char_p
ctx = z3.Z3_mk_context(z3.Z3_mk_config())
ans = z3.Z3_eval_smtlib2_string(ctx,text.encode()).decode().split()
print(z3.Z3_get_full_version().decode(), 'original with kick, all with any defect, satisfiable deletions',*ans[:2],ans[2:].count('sat'))
assert ans==['sat','unsat']+['sat']*120
