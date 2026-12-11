"""Run registered real-arithmetic queries through libz3's public C API."""
import ctypes
import ctypes.util
from pathlib import Path


def api(library, name, args, result):
    func = getattr(library, name)
    func.argtypes = args
    func.restype = result
    return func


def main():
    path = ctypes.util.find_library("z3")
    if path is None:
        raise SystemExit("libz3 was not found")
    library = ctypes.CDLL(path)
    pointer = ctypes.c_void_p
    version = api(library, "Z3_get_full_version", [], ctypes.c_char_p)
    config = api(library, "Z3_mk_config", [], pointer)()
    context = api(library, "Z3_mk_context", [pointer], pointer)(config)
    api(library, "Z3_del_config", [pointer], None)(config)
    try:
        evaluate = api(library, "Z3_eval_smtlib2_string", [pointer, ctypes.c_char_p], ctypes.c_char_p)
        script = Path(__file__).with_name("force-clock.smt2").read_bytes()
        answers = evaluate(context, script).decode().split()
        assert answers == ["unsat", "sat", "unsat", "unsat", "unsat"], answers
        print(version().decode(), *answers)
    finally:
        api(library, "Z3_del_context", [pointer], None)(context)


if __name__ == "__main__":
    main()
