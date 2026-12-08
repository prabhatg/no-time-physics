"""Run the orthogonal response identities over exact reals in a Z3 library or executable."""
import ctypes
from ctypes.util import find_library
from pathlib import Path
import shutil
import subprocess

query=Path(__file__).with_name("angular.smt2")
if binary:=shutil.which("z3"):
    ans=subprocess.check_output([binary,str(query)],text=True)
else:
    z=ctypes.CDLL(find_library("z3") or "libz3.so.4")
    for name,args,result in (("Z3_mk_config",[],ctypes.c_void_p),
                            ("Z3_mk_context",[ctypes.c_void_p],ctypes.c_void_p),
                            ("Z3_eval_smtlib2_string",[ctypes.c_void_p,ctypes.c_char_p],ctypes.c_char_p),
                            ("Z3_del_context",[ctypes.c_void_p],None),
                            ("Z3_del_config",[ctypes.c_void_p],None)):
        fn=getattr(z,name)
        fn.argtypes=args
        fn.restype=result
    cfg=z.Z3_mk_config()
    ctx=z.Z3_mk_context(cfg)
    try:
        ans=z.Z3_eval_smtlib2_string(ctx,query.read_bytes()).decode()
    finally:
        z.Z3_del_context(ctx)
        z.Z3_del_config(cfg)
print(ans.strip())
assert ans.strip()=="unsat"
