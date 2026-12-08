from common import ROOT, load_cases, write_rows
import math

def G119(d,b):
    return (1-math.exp(-d*d-b*b/4))/2,(1-math.exp(-d*d))/2

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G119(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
