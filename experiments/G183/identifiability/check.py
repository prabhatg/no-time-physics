"""Use Z3's C API for a cell-local optical and ruler degeneracy check."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path

z3 = C.CDLL(find_library("z3") or "libz3.so.4")
z3.Z3_mk_config.restype = C.c_void_p
z3.Z3_mk_context.argtypes = [C.c_void_p]
z3.Z3_mk_context.restype = C.c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [C.c_void_p, C.c_char_p]
z3.Z3_eval_smtlib2_string.restype = C.c_char_p
z3.Z3_del_config.argtypes = [C.c_void_p]
z3.Z3_del_context.argtypes = [C.c_void_p]
conf = z3.Z3_mk_config()
ctx = z3.Z3_mk_context(conf)
here = Path(__file__).resolve().parent
answer = z3.Z3_eval_smtlib2_string(ctx, (here/"cell.smt2").read_bytes()).decode().strip().splitlines()
assert answer == ["unsat", "sat", "unsat", "sat"], answer
(here/"answers.txt").write_text("\n".join(answer)+"\n")
z3.Z3_del_context(ctx)
z3.Z3_del_config(conf)
