"""Run the registered finite Z4 bit-vector identities using the system libz3 API."""
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
from pathlib import Path

z = CDLL(find_library("z3"))
for name, args, ret in (("Z3_mk_config",[],c_void_p),("Z3_mk_context",[c_void_p],c_void_p),
                        ("Z3_eval_smtlib2_string",[c_void_p,c_char_p],c_char_p),
                        ("Z3_get_full_version",[],c_char_p)):
    fn = getattr(z,name)
    fn.argtypes = args
    fn.restype = ret
cfg = z.Z3_mk_config()
ctx = z.Z3_mk_context(cfg)
reply = z.Z3_eval_smtlib2_string(ctx,Path(__file__).with_name("closure.smt2").read_bytes())
print("Z3",z.Z3_get_full_version().decode())
print(reply.decode().strip())
if reply.decode().split() != ["unsat"]*3:
    raise SystemExit("Expected all three counterexample searches to be unsatisfiable")
