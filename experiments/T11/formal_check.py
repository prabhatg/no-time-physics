"""Run the supplemental SMT-LIB query with the native Z3 API or CLI."""
import ctypes
import ctypes.util
from pathlib import Path
import shutil
import subprocess

query = Path(__file__).with_name("mixture.smt2")
if executable := shutil.which("z3"):
    result = subprocess.check_output([executable, str(query)], text=True).strip()
else:
    z3 = ctypes.CDLL(ctypes.util.find_library("z3") or "libz3.so.4")
    for name, args, ret in [
        ("Z3_mk_config", [], ctypes.c_void_p),
        ("Z3_mk_context", [ctypes.c_void_p], ctypes.c_void_p),
        ("Z3_eval_smtlib2_string", [ctypes.c_void_p, ctypes.c_char_p], ctypes.c_char_p),
        ("Z3_del_context", [ctypes.c_void_p], None),
        ("Z3_del_config", [ctypes.c_void_p], None),
    ]:
        function = getattr(z3, name)
        function.argtypes, function.restype = args, ret
    config = z3.Z3_mk_config()
    context = z3.Z3_mk_context(config)
    try:
        result = z3.Z3_eval_smtlib2_string(context, query.read_bytes()).decode().strip()
    finally:
        z3.Z3_del_context(context)
        z3.Z3_del_config(config)
print(result)
if result != "unsat":
    raise SystemExit("expected unsat for a counterexample to the two-point bound")
