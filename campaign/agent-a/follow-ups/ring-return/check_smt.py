"""Run the retained SMT-LIB query with the Z3 C API."""
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
from pathlib import Path

z3 = CDLL(find_library("z3"))
z3.Z3_mk_config.restype = c_void_p
z3.Z3_mk_context.argtypes = [c_void_p]
z3.Z3_mk_context.restype = c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [c_void_p, c_char_p]
z3.Z3_eval_smtlib2_string.restype = c_char_p
z3.Z3_get_full_version.restype = c_char_p
ctx = z3.Z3_mk_context(z3.Z3_mk_config())
query = Path(__file__).with_name("projection.smt2").read_bytes()
answer = z3.Z3_eval_smtlib2_string(ctx, query).decode().strip()
print("Z3", z3.Z3_get_full_version().decode(), answer, sep="\n")
assert answer.split() == ["sat", "unsat"]
