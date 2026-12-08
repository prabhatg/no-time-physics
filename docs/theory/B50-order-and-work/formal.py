"""Replay three local-order and shell identities through the system Z3 shared library."""
import ctypes, ctypes.util
from pathlib import Path
def check():
    z=ctypes.CDLL(ctypes.util.find_library('z3'))
    P=ctypes.c_void_p
    z.Z3_mk_config.restype=P
    z.Z3_mk_context.argtypes=[P];z.Z3_mk_context.restype=P
    z.Z3_eval_smtlib2_string.argtypes=[P,ctypes.c_char_p];z.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
    z.Z3_get_full_version.restype=ctypes.c_char_p
    out=z.Z3_eval_smtlib2_string(z.Z3_mk_context(z.Z3_mk_config()),Path(__file__).with_name('order-and-shell.smt2').read_bytes()).decode().strip()
    assert out.split()==['unsat']*3
    return z.Z3_get_full_version().decode(),out.split()
if __name__=='__main__':print(check())
