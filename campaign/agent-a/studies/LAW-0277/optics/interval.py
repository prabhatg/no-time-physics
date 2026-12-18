"""Arb enclosure of exact primary benchmark and a perturbed laboratory version."""
from flint import arb_mat, arb, ctx
ctx.prec=192
def transfer(z):
    k=arb(z)*arb.pi()
    A=arb_mat(9,9)
    for j in range(3): A[j,j+3]=1
    A[3,0]=-k*k-2
    A[3,1]=A[4,0]=-2
    A[4,1]=-k*k-4
    A[4,5]=4
    A[5,2]=A[7,6]=-k*k
    A[5,4]=-4
    A[6,7]=A[7,2]=A[8,2]=1
    E=(A/2).exp()
    b=[E[2,j] for j in (0,3,4)]
    n=[4*E[1,j]+E[5,j] for j in (0,3,4)]
    f=[2*d+6*E[5,j] for d,j in zip(n,(0,3,4))]
    p=[2*(E[7,j]-E[8,j]) for j in (0,3,4)]
    return n,b,f,p
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def test(M,x,res):
    n,b,f,d=[dot(a,x) for a in M]
    assert abs(n)<res and abs(b)<res
    assert arb('.65898')<f<arb('.65900')
    assert arb('-.002426')<d<arb('-.002425')
M=transfer('2.860593306')
a,b=M[:2]
q=[a[i-2]*b[i-1]-b[i-2]*a[i-1] for i in range(3)]
size=dot(q,q).sqrt()
assert size>arb('.002')
q=[u/size for u in q]
test(M,q,arb('1e-40'))
print('Primary cross product norm > .002, residuals < 1e-40, .65898 < focusing < .65900, -.002426 < photon < -.002425')
test(M,[x+arb(0,'1e-7') for x in q],arb('2e-8'))
print('Same signed intervals at ±1e-7 per preparation coordinate, fixed k. Terminal residuals < 2e-8.')
