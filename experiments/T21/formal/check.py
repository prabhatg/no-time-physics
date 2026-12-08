"""Run the exact SMT-LIB supplement with the Z3 executable or its C library."""
from ctypes import CDLL, POINTER, byref, c_char_p, c_uint, c_void_p
from ctypes.util import find_library
from pathlib import Path
import shutil
import subprocess

QUERIES = Path(__file__).with_name("route_witnesses.smt2")
EXPECTED = {
    "exact_signed_gap": "unsat",
    "counts_only_unattainable_below_half_gap": "unsat",
    "midpoint_attains_half_gap": "sat",
    "occupied_difference_port_with_zero_B_signal": "unsat",
}


def run_shared_library():
    path = find_library("z3")
    if not path:
        raise SystemExit("Install Z3 to run the exact queries.")
    z3 = CDLL(path)

    def api(name, arguments, result):
        func = getattr(z3, "Z3_" + name)
        func.argtypes = arguments
        func.restype = result
        return func

    version = [c_uint() for _ in range(4)]
    api("get_version", [POINTER(c_uint)] * 4, None)(*[byref(n) for n in version])
    make_config = api("mk_config", [], c_void_p)
    make_context = api("mk_context", [c_void_p], c_void_p)
    free_config = api("del_config", [c_void_p], None)
    free_context = api("del_context", [c_void_p], None)
    evaluate = api("eval_smtlib2_string", [c_void_p, c_char_p], c_char_p)
    config = make_config()
    context = make_context(config)
    free_config(config)
    try:
        responses = evaluate(context, QUERIES.read_bytes()).decode()
    finally:
        free_context(context)
    return "Z3 " + ".".join(str(n.value) for n in version), responses


def main():
    executable = shutil.which("z3")
    if executable:
        version = subprocess.check_output([executable, "-version"], text=True).strip()
        responses = subprocess.check_output([executable, "-smt2", str(QUERIES)], text=True)
    else:
        version, responses = run_shared_library()
    print(version)
    print(responses.strip())
    lines = [line.strip().strip('"') for line in responses.splitlines() if line.strip()]
    expected = [item for pair in EXPECTED.items() for item in pair]
    if lines != expected:
        raise SystemExit("Solver results differ from the expected named sequence.")


if __name__ == "__main__":
    main()
