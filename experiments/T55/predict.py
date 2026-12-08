from common import ROOT, load_cases, write_rows, calibration
import math
import numpy as np

def T55(d,f):
    p=calibration()
    a=p*np.exp(1j*f)
    return abs(1-p-a*math.exp(-d*d/2))**2,abs(1-p-a)**2

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T55(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
