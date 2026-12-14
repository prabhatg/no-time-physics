"""Rational dephasing from polynomial commutants, without eigenvalue rounding."""
from fractions import Fraction as Q
from math import gcd
import csv
def det(A):
    prev=1
    for j in range(len(A)-1):
        pivot=A[j][j]
        assert pivot
        for i in range(j+1,len(A)):
            v=A[i][j]
            for k in range(j+1,len(A)):
                u,rem=divmod(pivot*A[i][k]-v*A[j][k],prev)
                assert rem==0
                A[i][k]=u
        prev=pivot
    return A[-1][-1]
def sector(L,alpha,sign):
    # Construct half by concatenating flat, ramp and dwell samples.
    top=2*L+8;n=2*top
    z=alpha.denominator
    diag=[0]*(L+8)+[alpha.numerator*j for j in range(1,L+1)]+[L*alpha.numerator]*top
    assert len(diag)==n
    diag[-1]+=sign*z
    P=[[int(i==j) for j in range(n)] for i in range(n)]
    trace=[];task=[];launch=[]
    for k in range(2*n-1):
        v=[P[i][i] for i in range(n)]
        trace.append(sum(v));task.append(sum(v[top:]));launch.append(v[0])
        P=[[diag[i]*x-z*((P[i-1][j] if i else 0)+(P[i+1][j] if i+1<n else 0))
            for j,x in enumerate(row)] for i,row in enumerate(P)]
    G=[trace[i:i+n] for i in range(n)]
    D=det([row[:] for row in G])
    assert D>0
    return Q(-det([row+[t] for row,t in zip(G,launch)]+[task[:n]+[0]]),D)
def main():
    with open('spectra.csv') as f:data=list(csv.DictReader(f))
    for k in [Q(0),Q(1,64),Q(1,16),Q(1,4),Q(1,2)]:
        f=sum(sector(8,4*k,s) for s in [-1,1])/2
        if not k:assert f==Q(48,97)
        if k<=Q(1,4):
            r=next(row for row in data if int(row['L'])==8 and float(row['k'])==k)
            assert abs(float(f)-float(r['rawF']))<1e-12
        print('k',k,'floor(10^26 F)',int(f*10**26),'F',float(f),'48F',float(48*f),
              'fraction (hex)',hex(f.numerator),hex(f.denominator),flush=True)
if __name__=='__main__':main()
