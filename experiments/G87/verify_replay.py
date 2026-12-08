"""Compare generated numerical tables with the published checkpoint."""
import csv
import math
from pathlib import Path
import sys

TABLES = ('records','checks','predictions','prior_control','late_gates','late_gates_first',
          'domain_check','ack_ledger','ack_heads','audit_checks')
def read(path):
    with path.open(newline='') as f:
        rdr=csv.reader(f);return list(rdr)
def main():
    ref, generated = map(Path, sys.argv[1:])
    for name in TABLES:
        a,b=read(ref/f'{name}.csv'),read(generated/f'{name}.csv')
        if a[0]!=b[0] or len(a)!=len(b): raise ValueError(name+' has a different schema or row count')
        for row,(x,y) in enumerate(zip(a[1:],b[1:]),1):
            if len(x)!=len(y): raise ValueError((name,row))
            for field,left,right in zip(a[0],x,y):
                if left==right: continue
                try:
                    l,r=float(left),float(right)
                except ValueError:
                    raise ValueError((name,row,field,left,right))
                atol=3e-15 if name=='ack_heads' else 3e-10
                if not math.isclose(l,r,rel_tol=3e-10,abs_tol=atol):
                    raise ValueError((name,row,field,l,r))
    print(f'{len(TABLES)} numerical tables match the checkpoint within the documented tolerances.')
if __name__=='__main__': main()
