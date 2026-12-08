from common import ROOT, load_cases, write_rows


def G123(L,a,b,offset):
    return ((a**((L+1)//2)*b**(L//2))**2,1.) if offset==0 else (0.,0.)

if __name__=='__main__':
    import sys
    rows=[]
    for case in load_cases():
        value,alternative=G123(**case)
        rows.append(dict(**case,predicted=value,rival=alternative))
    write_rows(sys.argv[1],rows)
