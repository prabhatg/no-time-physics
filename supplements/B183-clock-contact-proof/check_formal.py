"""Check the two algebraic counterexample queries and the two Lean lemmas."""
import ctypes
import ctypes.util
from pathlib import Path
import subprocess
import sys
p=Path(__file__).resolve().parent
lean=sys.argv[1] if len(sys.argv)>1 else 'lean'
print(subprocess.check_output([lean,'--version'],text=True).strip())
subprocess.run([lean,str(p/'Clock.lean')],check=True)
z=ctypes.CDLL(ctypes.util.find_library('z3') or 'libz3.so.4')
z.Z3_mk_config.restype=ctypes.c_void_p
z.Z3_mk_context.argtypes=[ctypes.c_void_p]
z.Z3_mk_context.restype=ctypes.c_void_p
z.Z3_get_full_version.restype=ctypes.c_char_p
z.Z3_eval_smtlib2_string.argtypes=[ctypes.c_void_p,ctypes.c_char_p];z.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
res=z.Z3_eval_smtlib2_string(z.Z3_mk_context(z.Z3_mk_config()),(p/'clock.smt2').read_bytes()).decode().split()
assert res==['unsat','unsat'],res
print('Lean accepted both lemmas; Z3',z.Z3_get_full_version().decode(),*res)
