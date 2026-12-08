from pathlib import Path
import ctypes as ct
import ctypes.util
z=ct.CDLL(ctypes.util.find_library("z3"));p=ct.c_void_p
z.Z3_mk_config.restype=p
z.Z3_mk_context.argtypes=[p];z.Z3_mk_context.restype=p
z.Z3_eval_smtlib2_string.argtypes=[p,ct.c_char_p];z.Z3_eval_smtlib2_string.restype=ct.c_char_p
answer=z.Z3_eval_smtlib2_string(z.Z3_mk_context(z.Z3_mk_config()),Path('transport.smt2').read_bytes()).decode().strip()
assert answer=='unsat'
Path('transport-proof.txt').write_text(answer+'\n')
