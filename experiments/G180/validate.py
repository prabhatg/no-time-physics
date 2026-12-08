import ctypes
import ctypes.util
import json
import math
from pathlib import Path
from core import SPREAD, fit, calibration, write_table
from refine import *
# Use the C API so no Python wheel or command-line binary is needed.
z3=ctypes.CDLL(ctypes.util.find_library("z3"))
p=ctypes.c_void_p
z3.Z3_mk_config.restype=p
z3.Z3_mk_context.argtypes=[p]
z3.Z3_mk_context.restype=p
z3.Z3_eval_smtlib2_string.argtypes=[p,ctypes.c_char_p]
z3.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
cfg=z3.Z3_mk_config()
ctx=z3.Z3_mk_context(cfg)
answer=z3.Z3_eval_smtlib2_string(ctx,Path("aliases.smt2").read_bytes()).decode().strip()
assert answer=="unsat"
params=json.loads(Path("held-source.json").read_text())
rows=[]
for prep,theta,q in [("forecast",*fit(*calibration()[0])),("evaluator",params["theta_rad"],params["q"])]:
    for source,delta in [("uniform",0.),("mixed",SPREAD)]:
        # A symmetric source produces two possible phase magnitudes after three contacts.
        same=(1-q)**2+delta**2
        third=math.cos(theta)+(math.cos(3*theta)-math.cos(theta))*same
        rows.append((prep,source,q,same,third,answer))
write_table("controls.csv",["stage","source","one_flip_probability","three_equal_probability","third_Ramsey_X","moment_query"],rows)
