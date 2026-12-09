"""Evaluate the registered queries with the native Z3 shared library."""
from ctypes import CDLL, c_void_p, c_char_p, c_uint, byref, POINTER
from ctypes.util import find_library
from pathlib import Path
z=CDLL(find_library("z3"))
def fn(name, restype, argtypes):
    f=getattr(z,name)
    f.argtypes=argtypes
    f.restype=restype
    return f
cfg=fn("Z3_mk_config",c_void_p,[])()
ctx=fn("Z3_mk_context",c_void_p,[c_void_p])(cfg)
ev=fn("Z3_eval_smtlib2_string",c_char_p,[c_void_p,c_char_p])
out=ev(ctx,Path("scale.smt2").read_bytes()).decode().split()
if out!=['unsat','unsat']:
    raise RuntimeError(out)
v=[c_uint() for _ in range(4)]
fn("Z3_get_version",None,[POINTER(c_uint)]*4)(*[byref(x) for x in v])
Path("scale-proof.txt").write_text("Z3 "+'.'.join(str(x.value) for x in v)+"\nunchanged dimensionless records: "+out[0]+"\nstrict half-gap simultaneous estimate: "+out[1]+"\n")
