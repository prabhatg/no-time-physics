from pathlib import Path
from fractions import Fraction
import ctypes
import ctypes.util
import math
from decimal import Decimal,getcontext
root=Path(__file__).resolve().parent
lib=ctypes.CDLL(ctypes.util.find_library('z3'))
lib.Z3_mk_config.restype=ctypes.c_void_p
lib.Z3_mk_context.argtypes=[ctypes.c_void_p];lib.Z3_mk_context.restype=ctypes.c_void_p
lib.Z3_eval_smtlib2_string.argtypes=[ctypes.c_void_p,ctypes.c_char_p];lib.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
cfg=lib.Z3_mk_config();ctx=lib.Z3_mk_context(cfg)
answer=lib.Z3_eval_smtlib2_string(ctx,(root/'fixedspaces.smt2').read_bytes()).decode().strip()
assert answer=='unsat'
# At two pi phase shifts on perpendicular axes, the sum of negative-port
# operators has trace 1, determinant 1/8 after equiprobable arm selection.
getcontext().prec=48
p=(1-1/Decimal(2).sqrt())/2
assert abs(p*(1-p)-Decimal(1)/8)<Decimal('1e-45')
print('normalized simultaneous dark state:',answer)
print('minimum negative-port probability:',p)
