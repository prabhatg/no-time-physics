"""Check the homogeneous refinement identity and a width witness using the Z3 C library."""
import ctypes as C
import ctypes.util
from pathlib import Path

lib=C.CDLL(ctypes.util.find_library('z3') or 'libz3.so.4')
def bind(name,restype,*args):
    f=getattr(lib,name)
    f.restype=restype
    f.argtypes=list(args)
    return f
ptr=C.c_void_p
mk_config=bind('Z3_mk_config',ptr)
mk_context=bind('Z3_mk_context',ptr,ptr)
delete_config=bind('Z3_del_config',None,ptr)
delete_context=bind('Z3_del_context',None,ptr)
evaluate=bind('Z3_eval_smtlib2_string',C.c_char_p,ptr,C.c_char_p)
version=bind('Z3_get_full_version',C.c_char_p)
config=mk_config()
context=mk_context(config)
delete_config(config)
try:
    result=evaluate(context,Path('commute.smt2').read_bytes()).decode().split()
    assert result==['unsat','sat'],result
    print('Z3',version().decode(),':',*result)
finally:
    delete_context(context)
