"""Verify the event predictions and exact minimax bounds without a numerical library."""
import csv
from fractions import Fraction as F
from pathlib import Path
from sys import argv

def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))

def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def verify(root):
    refs={r["material"]:r for r in read(root/"calibration.csv") if r["preparation"]=="source_reference"}
    c,d=(F(refs["A"][k]) for k in ("Q_spect","X_jspect"))
    e,f=(F(refs["B"][k]) for k in ("Q_spect","X_jspect"))
    gate={"A":[[c,-d,0],[d,c,0],[0,0,1]],"B":[[e,0,-f],[0,1,0],[f,0,e]]}
    groups={}
    for row in read(root/"predictions.csv"):
        w=row["word"]
        # Build a full word matrix from the right, independent of the incremental
        # state-vector predictor. The rightmost matrix acts on the launch first.
        p=[[1,0,0],[0,1,0],[0,0,1]]
        for letter in reversed(w):
            p=multiply(p,gate[letter])
        s,a,b=(r[0] for r in p)
        truth=(2*s*a,2*s*b,s*s,a*a,b*b)
        axes=("Q_A","Q_B","p_S","p_A","p_B")
        assert all(F(row[k])==v for k,v in zip(axes,truth))
        key=(w.count("A"),w.count("B"))
        groups.setdefault(key,{})[w]=dict(zip(axes,truth))
    for row in read(root/"count_oracle.csv"):
        group=groups[int(row["n_A"]),int(row["n_B"])]
        k=row["observable"]
        lo=group[row["low_word"]][k]
        hi=group[row["high_word"]][k]
        mid,rad=F(row["optimal_prediction"]),F(row["minimax_error"])
        assert F(row["low"])==lo and F(row["high"])==hi
        assert 2*rad==hi-lo and mid==(hi+lo)/2
        assert max(abs(r[k]-mid) for r in group.values())==rad
    print("Exact products, midpoint predictions, attaining pairs and half-ranges verified.")

if __name__=="__main__":
    verify(Path(argv[1]) if len(argv)>1 else Path(__file__).resolve().parent)
