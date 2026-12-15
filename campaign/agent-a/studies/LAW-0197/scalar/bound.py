from grid import grid
S=10**10
def penalty(L,J,m,E,w,b,R):
    # All propagated losses for n>=24 are bounded by 8 in energy units.
    shift=8*S
    for n in range(24,R,-1):
        gap=n*S+m*S-E-shift
        assert gap>0
        def cost(i):
            value=0
            for p in range(L):
                den=gap+n*(w[(i-p)%L]-S)+m*(w[p]-S)
                value+=(b[i]**2*b[p]**2+den-1)//den
            return (value*n*m*m+L*J*J-1)//(L*J*J)
        shift=max(cost(i) for i in range(L))
    return shift
def make(L,J,R):
    line=list(map(int,grid(8,L,J,0,2).split()))
    w,b=line[5:5+L],line[5+L:]
    table=[R]
    for k in range(L//2+1):table+=[w[k],penalty(L,J,1,w[k],w,b,3)]
    for E in ([131*S//100,222*S//100] if J==1 else [186*S//100,271*S//100]):
        table.extend([E,penalty(L,J,2,E,w,b,R)])
    return line+table
if __name__=='__main__':
    import sys
    print(*make(*map(int,sys.argv[1:])))
