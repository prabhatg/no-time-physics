"""Run this directory's SMT-LIB queries using libz3's C API."""
import ctypes as c
import ctypes.util
import pathlib
lib=c.CDLL(ctypes.util.find_library("z3"))
def api(name, restype, args):
    fn=getattr(lib,name)
    fn.argtypes=args
    fn.restype=restype
    return fn
void=c.c_void_p
cfg=api('Z3_mk_config',void,[])()
ctx=api('Z3_mk_context',void,[void])(cfg)
run=api('Z3_eval_smtlib2_string',c.c_char_p,[void,c.c_char_p])
version=api('Z3_get_full_version',c.c_char_p,[])().decode()
out=run(ctx,pathlib.Path('moments.smt2').read_bytes()).decode().split()
assert out==['unsat','unsat','unsat'],out
print('Z3',version,*out)
