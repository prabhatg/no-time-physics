"""Replay the retained integer query with the Z3 C API."""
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
answer = z3.Z3_eval_smtlib2_string(ctx, Path(__file__).with_name("selection.smt2").read_bytes()).decode()
print(z3.Z3_get_full_version().decode(), answer, sep="\n")
assert answer.splitlines()[:3] == ["sat", "unsat", "sat"]
assert all(f"({label} {v})" in answer for label,v in zip("ablr",[1,3,4,4]))
