"""Exact rational identities and minimax bound via libz3; no experimental input."""
import ctypes
from ctypes.util import find_library
from pathlib import Path

lib=ctypes.CDLL(find_library("z3"))
for func,types,restype in [("Z3_mk_config",[],ctypes.c_void_p),
    ("Z3_mk_context",[ctypes.c_void_p],ctypes.c_void_p),
    ("Z3_eval_smtlib2_string",[ctypes.c_void_p,ctypes.c_char_p],ctypes.c_char_p),
    ("Z3_get_full_version",[],ctypes.c_char_p)]:
    fn=getattr(lib,func);fn.argtypes=types;fn.restype=restype
result=lib.Z3_eval_smtlib2_string(lib.Z3_mk_context(lib.Z3_mk_config()),
   Path(__file__).with_name("half-gap.smt2").read_bytes()).decode()
assert result.split()==["unsat","unsat"],result
print("Z3",lib.Z3_get_full_version().decode(),": exact return/displacement identities and strict minimax bound verified")
