"""Run reader.smt2 using the installed libz3 shared library."""
import ctypes as C
import ctypes.util
from pathlib import Path


def verify(filename, expected):
    lib = C.CDLL(ctypes.util.find_library("z3"))

    def bind(name, args, result):
        function = getattr(lib, name)
        function.argtypes = args
        function.restype = result
        return function

    p = C.c_void_p
    config = bind("Z3_mk_config", [], p)()
    ctx = bind("Z3_mk_context", [p], p)(config)
    bind("Z3_del_config", [p], None)(config)
    try:
        evaluate = bind("Z3_eval_smtlib2_string", [p, C.c_char_p], C.c_char_p)
        source = Path(__file__).with_name(filename).read_bytes()
        answers = evaluate(ctx, source).decode().split()
        assert [s for s in answers if s in ("sat","unsat","unknown")] == expected, (filename, answers)
        print(filename, bind("Z3_get_full_version", [], C.c_char_p)().decode(), *answers)
    finally:
        bind("Z3_del_context", [p], None)(ctx)


if __name__ == "__main__":
    verify("reader.smt2", ["unsat"] * 11 + ["sat"] * 2 + ["unsat","unsat","sat"])
