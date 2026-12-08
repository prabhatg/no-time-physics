from common import ROOT, load_cases, write_rows


def G120(a,w):
    return w*w+a*a,w*w

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G120(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
