"""Verify exact integer stage-count witnesses through native Z3 or executable."""
import ctypes
import ctypes.util
from pathlib import Path
import shutil
import subprocess

query=Path(__file__).resolve().with_name("response_shape.smt2")
if path:=shutil.which("z3"):
    answer=subprocess.check_output([path,str(query)],text=True).split()
else:
    lib=ctypes.CDLL(ctypes.util.find_library("z3") or "libz3.so.4")
    for name,args,ret in (("Z3_mk_config",[],ctypes.c_void_p),("Z3_mk_context",[ctypes.c_void_p],ctypes.c_void_p),
                          ("Z3_eval_smtlib2_string",[ctypes.c_void_p,ctypes.c_char_p],ctypes.c_char_p),
                          ("Z3_del_context",[ctypes.c_void_p],None),("Z3_del_config",[ctypes.c_void_p],None)):
        f=getattr(lib,name);f.argtypes=args;f.restype=ret
    cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg)
    try: answer=lib.Z3_eval_smtlib2_string(ctx,query.read_bytes()).decode().split()
    finally: lib.Z3_del_context(ctx);lib.Z3_del_config(cfg)
if answer!=["unsat","sat","sat"]: raise ValueError(answer)
print(" ".join(answer))
