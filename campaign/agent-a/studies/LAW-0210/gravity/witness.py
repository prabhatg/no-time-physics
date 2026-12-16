from cuts import *
from fine import calc
from flint import arb_mat
ctx.prec=560
B=8*A(2).log()/3
def col(u):
    U=common(u)
    b,z=totals(U)
    l=B/b
    vals=[A(1),l*z]
    for q in [A(1)/4,A(1),A(4)]:
        vals.extend([l*calc(U,lambda t,T,J:T*q/(t+q))/B,l*calc(U,lambda t,T,J:J/(t+q))])
    moments=[u*(A(a)/(4*u)).expint(2) for a,_,_ in rows]
    E=l*sum(v*(s+d) for v,(_,s,d) in zip(moments,rows))/(24*A.pi())
    K=l*sum(v*c for v,c in zip(moments,[-28,64,-47,11,0]))/(24*A.pi())
    vals.extend([E,K-E,l,l*calc(U,lambda t,T,J:t*T*4/(t+2)**2),l*calc(U,lambda t,T,J:t*T)])
    return vals
def emit(label,*args):
    print(label,*[v.str(11) for v in args],flush=True)
us=list(map(A,[3,4.25,5,6,9,12,20,36,80,10,15,24,10**24]))
cs=[col(u) for u in us]
M=arb_mat([c[:12] for c in cs[:12]]).transpose()
emit('det',M.det())
assert abs(M.det())>0
x=M.solve(arb_mat([[v] for v in cs[-1][:12]]))
d=[-x[i,0] for i in range(12)]+[A(1)]
w=[A(1)/100]*12+[A(0)]
w[8]=A(89)/100
eps=A(1)/10**12
v=[a+eps*b for a,b in zip(w,d)]
emit('rival',*v)
assert all(k>0 for k in v)
def sums(p):
    return [sum(a*b for a,b in zip(p,row)) for row in zip(*cs)]
a,b=sums(w),sums(v)
assert all(i.contains(0) for i in sums(d)[:12])
assert all(i.overlaps(j) for i,j in zip(a[:12],b[:12]))
assert a[10]<1 and b[10]<1
emit('base',*a)
emit('new',*b)
r=b[12]/a[12]
sx=eps*sum(abs(i) for i in d)/2
sz=eps*sum(abs(i)*j[1] for i,j in zip(d,cs))/(2*A('316.018149876'))
emit('ratio supX supZ',r,sx,sz)
assert sx<A('1e-6') and sz<A('1e-6') and r>10**6
# finite support brackets for the new probe, Q=100U
assert r*100*99>101**2
emit('normalized BQX band',b[12]*100/101,b[12])
