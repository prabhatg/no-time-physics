from common import ROOT, load_cases, write_rows


def T60(M,r):
    return 1/sum(r**(2*j) for j in range(M+1)),1/(M+1)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=T60(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
