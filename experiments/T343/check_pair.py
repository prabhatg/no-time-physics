"""Check the algebraic transfer between two static pressures with system Z3."""
import ctypes as ct
from ctypes.util import find_library
from pathlib import Path
import json

def library_call(lib,name,restype,argtypes):
    fun=getattr(lib,name);fun.restype=restype;fun.argtypes=argtypes
    return fun

def main():
    lib=ct.CDLL(find_library("z3") or "libz3.so.4")
    ptr=ct.c_void_p;s=ct.c_char_p
    config=library_call(lib,"Z3_mk_config",ptr,[])()
    ctx=library_call(lib,"Z3_mk_context_rc",ptr,[ptr])(config)
    evals=library_call(lib,"Z3_eval_smtlib2_string",s,[ptr,s])
    ver=library_call(lib,"Z3_get_full_version",s,[])().decode()
    answer=evals(ctx,Path("pair.smt2").read_bytes()).decode().strip()
    if answer!="unsat":raise ArithmeticError(f"pair proof returned {answer!r}")
    Path("pair-proof.json").write_text(json.dumps(dict(query="negated paired-law consequence",result=answer,solver_version=ver),indent=2)+"\n")
    library_call(lib,"Z3_del_context",None,[ptr])(ctx)
    library_call(lib,"Z3_del_config",None,[ptr])(config)
if __name__=="__main__":main()
