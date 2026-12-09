from pathlib import Path
import ctypes,ctypes.util,subprocess,sys
p=Path(__file__).resolve().parent
lean=sys.argv[1] if len(sys.argv)>1 else 'lean'
print(subprocess.check_output([lean,'--version'],text=True).strip())
subprocess.run([lean,str(p/'Contacts.lean')],check=True)
lib=ctypes.CDLL(ctypes.util.find_library('z3') or 'libz3.so.4')
lib.Z3_mk_config.restype=ctypes.c_void_p
lib.Z3_mk_context.argtypes=[ctypes.c_void_p]
lib.Z3_mk_context.restype=ctypes.c_void_p
lib.Z3_get_full_version.restype=ctypes.c_char_p
lib.Z3_eval_smtlib2_string.argtypes=[ctypes.c_void_p,ctypes.c_char_p]
lib.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
res=lib.Z3_eval_smtlib2_string(lib.Z3_mk_context(lib.Z3_mk_config()),(p/'contacts.smt2').read_bytes()).decode().split()
assert res==['unsat','unsat']
print('Lean accepted Contacts.lean; Z3',lib.Z3_get_full_version().decode(),*res)
