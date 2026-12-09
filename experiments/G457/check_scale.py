"""Post-score exact check of the zero-external-force rescaling; uses the Z3 C API."""
import ctypes as C
from ctypes.util import find_library
from pathlib import Path
lib=C.CDLL(find_library('z3') or 'libz3.so.4')
def api(name,result,*argtypes):
    fn=getattr(lib,name);fn.restype=result;fn.argtypes=list(argtypes)
    return fn
newconfig=api('Z3_mk_config',C.c_void_p);mk=api('Z3_mk_context',C.c_void_p,C.c_void_p)
evaluate=api('Z3_eval_smtlib2_string',C.c_char_p,C.c_void_p,C.c_char_p)
version=api('Z3_get_full_version',C.c_char_p)
cfg=newconfig();ctx=mk(cfg)
result=evaluate(ctx,Path('scale.smt2').read_bytes()).decode().splitlines()
if result!=['unsat','unsat']:raise AssertionError(result)
print(version().decode())
print('hopping equality counterexample:',result[0])
print('scaled zero-force counterexample:',result[1])
