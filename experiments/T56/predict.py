from common import ROOT, load_cases, write_rows
import math

def T56(d,f,h):
    return (1+h*math.cos(f)*math.exp(-d*d/2))/2,0.5

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T56(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
