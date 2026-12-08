"""Check every calibration word, the fourth reference contrast, and a moment identity."""
import ctypes,ctypes.util,itertools,json,math
from pathlib import Path
import numpy as np
from core import rates,write
p=json.loads(Path("held.json").read_text())
def words(n,law):
    table={}
    for seq in itertools.product((-1,1),repeat=n):
        k=sum(a!=b for a,b in zip(seq,seq[1:]))
        table[seq]=sum(.5*w*q**k*(1-q)**(n-1-k) for w,q in rates(p["q"],p["radius"],law))
    return table
rows=[]
for n in (1,2,3,4,5):
    a,b=words(n,"symmetric"),words(n,"skew")
    d=max(abs(v-b[k]) for k,v in a.items())
    if n<=3:assert d<2e-15
    def contrast(tbl):return sum(np.cos(p["theta"]*sum(k))*v for k,v in tbl.items())
    rows.append((n,d,contrast(a),contrast(b),abs(contrast(a)-contrast(b))))
write("controls.csv",["contacts","largest_word_probability_difference","symmetric_ramsey_X","skew_ramsey_X","fringe_difference"],rows)
z=ctypes.CDLL(ctypes.util.find_library("z3"))
ptr=ctypes.c_void_p
z.Z3_mk_config.restype=ptr
z.Z3_mk_context.argtypes=[ptr]
z.Z3_mk_context.restype=ptr
z.Z3_eval_smtlib2_string.argtypes=[ptr,ctypes.c_char_p]
z.Z3_eval_smtlib2_string.restype=ctypes.c_char_p
reply=z.Z3_eval_smtlib2_string(z.Z3_mk_context(z.Z3_mk_config()),Path("moments.smt2").read_bytes()).decode().strip()
assert reply=="unsat"
Path("proof-result.txt").write_text(reply+"\n")
