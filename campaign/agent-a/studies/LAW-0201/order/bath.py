from flint import arb as A,ctx
from fractions import Fraction as F
from math import prod
ctx.prec=130
def strength(N,k):
    assert N%400==0 and 0<k<=1000
    J=N//400*199
    a=prod(range(J-k+1,J+1));b=prod(range(N-J+1,N-J+k+1))
    return (A(b)/a).log()
def tick(x):return int((x*10**7).floor().unique_fmpz())
def compare(N,i,j):
    if not i*j:return 'empty'
    vals=[]
    for m in [100,150,199]:
        k=(2*m*j+i)//(2*i)
        assert abs(F(m*j,i)-k)<=F(1,2)
        vals.append(strength(N,k)/strength(N,m))
    err=max(abs(x/2-1) for x in vals)
    spread=max(vals)/min(vals)-1
    assert err<A('.1') or err>A('.1')
    assert spread<A('.01') or spread>A('.01')
    return (*map(tick,vals),int(err<A('.1')),int(spread<A('.01')))
for N in [10**5,10**7]:
    print('control',N,compare(N,1,2))
    for line in open('tolman.log'):
        if line.startswith('readings'):
            d,n,i,j,*_=map(int,line.split()[1:])
            print(N,d,n,compare(N,i,j))
