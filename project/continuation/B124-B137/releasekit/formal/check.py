"""Run the three post-scoring exact-real queries against the Z3 C API."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path

z3 = C.CDLL(find_library("z3") or "libz3.so.4")
z3.Z3_mk_config.restype = C.c_void_p
z3.Z3_mk_context.argtypes = [C.c_void_p]
z3.Z3_mk_context.restype = C.c_void_p
z3.Z3_eval_smtlib2_string.argtypes = [C.c_void_p, C.c_char_p]
z3.Z3_eval_smtlib2_string.restype = C.c_char_p
z3.Z3_get_full_version.restype = C.c_char_p
z3.Z3_del_context.argtypes = [C.c_void_p]
z3.Z3_del_config.argtypes = [C.c_void_p]
config = z3.Z3_mk_config()
context = z3.Z3_mk_context(config)
response = z3.Z3_eval_smtlib2_string(context, Path(__file__).with_name("check.smt2").read_bytes()).decode().split()
z3.Z3_del_context(context)
z3.Z3_del_config(config)
if response != ["unsat"] * 3:
    raise SystemExit(f"unexpected Z3 result: {response}")
print("Z3", z3.Z3_get_full_version().decode())
for label, result in zip(("Rodrigues reflection", "common 0.01 estimate", "rectangular action reversal"), response):
    print(f"{label}: {result}")
