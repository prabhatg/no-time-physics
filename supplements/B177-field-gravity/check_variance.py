"""Recheck the post-score symbolic supplement using the system Z3 C API."""
from pathlib import Path
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
root=Path(__file__).resolve().parent
lib=CDLL(find_library("z3"))
lib.Z3_get_full_version.restype=c_char_p
lib.Z3_mk_config.restype=c_void_p
lib.Z3_mk_context.restype=c_void_p
lib.Z3_mk_context.argtypes=[c_void_p]
lib.Z3_eval_smtlib2_string.argtypes=[c_void_p,c_char_p]
lib.Z3_eval_smtlib2_string.restype=c_char_p
ctx=lib.Z3_mk_context(lib.Z3_mk_config())
reply=lib.Z3_eval_smtlib2_string(ctx,(root/"binding-variance.smt2").read_bytes()).decode().strip()
assert reply=="unsat",reply
(root/"proof-log.txt").write_text("Z3 "+lib.Z3_get_full_version().decode()+"\ncounterexample to the fixed-radius binding-variance identity: "+reply+"\n")
