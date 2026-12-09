"""Test two exact polynomial statements about observing no change."""
import ctypes
import ctypes.util
import json
from pathlib import Path
lib=ctypes.CDLL(ctypes.util.find_library('z3') or 'libz3.so.4')
def fn(name,returns,*args):
    f=getattr(lib,name); f.restype=returns; f.argtypes=list(args); return f
ptr=ctypes.c_void_p
cfg=fn('Z3_mk_config',ptr)()
ctx=fn('Z3_mk_context',ptr,ptr)(cfg)
read=fn('Z3_eval_smtlib2_string',ctypes.c_char_p,ptr,ctypes.c_char_p)
ans=read(ctx,Path('survival.smt2').read_bytes()).decode().strip().splitlines()
assert ans==['unsat','unsat'], ans
get_version=fn('Z3_get_full_version',ctypes.c_char_p)
print(get_version().decode(),ans)
Path('formal-result.txt').write_text('Two SMT queries, identity counterexample and zero gap with unequal mobility and q positive:\n'+'\n'.join(ans)+'\n')
