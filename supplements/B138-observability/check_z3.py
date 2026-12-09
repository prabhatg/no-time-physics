"""Run the real-arithmetic query against the installed Z3 shared library."""
import ctypes as C
import ctypes.util
from pathlib import Path
lib = C.CDLL(ctypes.util.find_library("z3"))
for name, result, args in [
    ("Z3_mk_config", C.c_void_p, []),
    ("Z3_mk_context", C.c_void_p, [C.c_void_p]),
    ("Z3_get_full_version",C.c_char_p,[]),
    ("Z3_eval_smtlib2_string",C.c_char_p,[C.c_void_p,C.c_char_p]),
]:
    proc = getattr(lib,name)
    proc.restype = result
    proc.argtypes = args
context = lib.Z3_mk_context(lib.Z3_mk_config())
answer = lib.Z3_eval_smtlib2_string(context,Path("bands.smt2").read_bytes()).decode().strip()
assert answer == "unsat", answer
print(lib.Z3_get_full_version().decode(), answer)
