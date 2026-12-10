"""Build and check exact real interval bounds in units of one link error."""
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def problem(name, pairs, bound):
    # Variables e_i are increment errors relative to the known unit increment.
    lines = [f"; {name}, units of epsilon", "(push)", "(assert (= e1 0))"]
    for i, j in pairs:
        lines.extend([f"(assert (<= (- e{i} e{j}) 1))", f"(assert (<= (- e{j} e{i}) 1))"])
    for test in [f"(= total {bound})", f"(= total (- {bound}))",
                 f"(or (> total {bound}) (< total (- {bound})))"]:
        lines.extend(["(push)", f"(assert {test})", "(check-sat)", "(pop)"])
    lines.append("(pop)")
    return lines


adjacent = [(i,17-i) for i in range(1,9)] + [(i,16-i) for i in range(1,8)]
vacuum = [(1,i) for i in range(2,17)]
variables = [f"e{i}" for i in range(1,17)]
query = ["(set-logic QF_LRA)", *[f"(declare-const {x} Real)" for x in variables],
         "(define-fun total () Real (+ " + " ".join(variables) + "))"]
query += problem("adjacent totals, registered", adjacent, 120)
query += problem("adjacent totals, corrected", adjacent, 106)
query += problem("empty first mode", vacuum, 15)
text = "\n".join(query)+"\n"
(ROOT/"bounds.smt2").write_text(text)
z3 = CDLL(find_library("z3"))
z3.Z3_mk_config.restype = c_void_p
z3.Z3_mk_context.argtypes = [c_void_p]
z3.Z3_mk_context.restype = c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [c_void_p, c_char_p]
z3.Z3_eval_smtlib2_string.restype = c_char_p
z3.Z3_get_full_version.restype = c_char_p
ctx = z3.Z3_mk_context(z3.Z3_mk_config())
ans = z3.Z3_eval_smtlib2_string(ctx,text.encode()).decode().split()
print(z3.Z3_get_full_version().decode(), ans)
assert ans == ["unsat"]*3 + ["sat","sat","unsat"]*2
