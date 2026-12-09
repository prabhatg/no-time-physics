"""Check the scalar record ambiguity and midpoint bound through the system Z3 C interface."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path
z=C.CDLL(find_library('z3'))
z.Z3_mk_config.restype=C.c_void_p
z.Z3_mk_context.argtypes=[C.c_void_p]
z.Z3_mk_context.restype=C.c_void_p
z.Z3_eval_smtlib2_string.argtypes=[C.c_void_p,C.c_char_p]
z.Z3_eval_smtlib2_string.restype=C.c_char_p
z.Z3_get_full_version.restype=C.c_char_p
cfg=z.Z3_mk_config()
ctx=z.Z3_mk_context(cfg)
res=z.Z3_eval_smtlib2_string(ctx,Path('identities.smt2').read_bytes()).decode().strip()
assert res.split()==['unsat','unsat'],res
print('Z3',z.Z3_get_full_version().decode(),res)
