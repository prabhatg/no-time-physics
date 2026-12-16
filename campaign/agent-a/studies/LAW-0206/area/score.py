import contextlib,io
from flint import arb as A
with contextlib.redirect_stdout(io.StringIO()):
    import ident as old
with contextlib.redirect_stdout(io.StringIO()):
    from certify import n,m,d
X=[A(2)**j for j in (-1,0,1,2,3)]
U=list(map(A,[3,4.25,5,6,9,12,20,10**8]))
norm=48*A.pi()
target=8*A(2).log()/(24*A.pi())
def reading(weights,mode):
    row=old.summarize(weights)
    if mode in (1,4):
        pairs=[(t[10]*w,mode/u) for t,w,u in zip(old.cols,weights,U)]
    else:
        pairs=[(A(1),1/A(16) if mode==0 else 1/row[11].sqrt())]
    def J(x):
        return sum(a*(x*h).expint(2)/h for a,h in pairs)
    g=[J(x) for x in X]
    e=sum(2*(s+t)*j for s,t,j in zip(n,m,g))/norm
    c=sum(2*(A(str(v))-s-t)*j for s,t,v,j in zip(n,m,d,g))/norm
    net=sum(2*A(str(v))*j for v,j in zip(d,g))/norm
    assert (net-e-c).contains(0) and e>0 and c<0
    if mode in (1,4):
        # Unweighted h -> 0 coefficient depends on the zeroth moment of the filter
        assert row[10]<1
    vec=6*(J(A(1)/4)+J(A(1)))/norm
    light=6*J(1/A(10000))/norm
    assert vec>0 and light>0
    return [e,c,net,target-net,vec,light]
def tick(v):
    n=(v*10**10).floor().unique_fmpz()
    assert n is not None,v
    return n
def emit(*args):
    print(*[a if isinstance(a,str) else tick(a) for a in args],sep=',')
if __name__=='__main__':
    emit('target',target)
    print('bridge,case,entropy,contact,conical,needed_local,extra_vector_entropy,extra_light_entropy')
    for mode,name in [(1,'direct'),(4,'threshold'),(0,'fixed'),(-1,'rate')]:
        a=reading(old.w,mode)
        b=reading(old.v,mode)
        emit(name,'base',*a)
        emit(name,'rival',*b)
        if mode==0:
            assert all(i.overlaps(j) for i,j in zip(a,b))
        else:
            assert all(abs(i-j)>0 for i,j in zip(a,b))
            emit(name,'relative_change',*[y/x-1 for x,y in zip(a,b)])
