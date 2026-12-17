from kinetic import *
# A Legendre transform with L normalized as v'P v+2v'R a+a'D a.
# Momenta are divided by two. Compare Hessian in momenta with inverse kinetic.
def flow(q):
    D,R,P,scale,weight=blocks(100000,q)
    full=m.zeros(8)
    full[:4,:4]=P
    full[:4,4:]=R
    full[4:,:4]=R.T
    full[4:,4:]=D
    return m.det(D),m.det(full),(full**-1)[:4,:4]
lo=z('.01')
hi=z('.1')
assert flow(lo)[0]<0<flow(hi)[0]
for _ in range(130):
    mid=(lo+hi)/2
    if flow(mid)[0]>0:hi=mid
    else:lo=mid
print('F=100000, q pole',m.nstr(mid,24))
print('offset, det auxiliary, det bordered, momentum block eigenvalues')
for offset in map(z,['-1e-4','-1e-9','0','1e-9','1e-4']):
    d,f,T=flow(mid+offset)
    vals=m.eigsy(T,eigvals_only=True)
    print(fmt([offset,d,f,*vals]))
    assert f>0 and abs(f/flow(lo)[1]-1)<z('1e-48')
    if offset:assert (vals[0]>0)==(offset>0)
