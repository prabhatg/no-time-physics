"""Outward-rounded photon Schur envelope in integer ticks, one division per mode."""
import sys
from grid import grid
S=10**10

def envelope(L,J,N,m,d,E,w,b,stop=3):
    # At n=4..N, distribute the lower diagonal across m*n backward channels.
    # For upper energy E, denominators multiplied by n, ticks S.
    # A maximal odd n=N pair has gg only, so eg parent can only emit from e.
    shift=0
    for n in range(N,stop,-1):
        gap=n*S+m*(S+d)-E-shift
        assert gap>0
        f=m*(1 if m==2 and n==N else m)
        def cost(i):
            value=0
            for p in range(L):
                den=gap+n*(w[(i-p)%L]-S)+w[p]-S
                value+=(b[i]**2*b[p]**2+den-1)//den
            return (value*n*f+L*J*J-1)//(L*J*J)
        shift=max(cost(i) for i in range(L))
    return shift

def make(L,J,X,tight=0):
    # Bracket exact rest calibration by opposite corners.
    d,r=(2642400000,5000000) if J==1 else (673740000,100000)
    R=4 if (tight or L==32 or (L==40 and J==1)) else 3
    line=list(map(int,grid(8,L,J,X,2).split()))
    w,b=line[5:5+L],line[5+L:]
    table=[d,r,R]
    # A common upper cutoff for charge energies in each momentum band.
    for t in (0,1):
        for k in range(L//2+1):
            E=w[k]+d+r
            table.extend([E,envelope(L,J,X-1+t,1,d-r,E,w,b)])
    for E in ([183*S//100,274*S//100] if J==1 else [199*S//100,284*S//100]):
        table.extend([E,envelope(L,J,X,2,d-r,E,w,b,R)])
    return line+table

if __name__=='__main__':
    print(*make(*map(int,sys.argv[1:])))
