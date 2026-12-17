from cuts import *
from flint import arb_mat
from fine import calc
ctx.prec=440
B=8*A(2).log()/3
def col(u):
    U=common(u)
    b,z=totals(U)
    l=B/b
    vals=[A(1),l*z]
    for q in [A(1)/4,A(1)]:
        vals.extend([l*calc(U,lambda t,T,J:T*q/(t+q))/B,l*calc(U,lambda t,T,J:J/(t+q))])
    moments=[u*(A(a)/(4*u)).expint(2) for a,_,_ in rows]
    E=l*sum(v*(s+d) for v,(_,s,d) in zip(moments,rows))/(24*A.pi())
    K=l*sum(v*c for v,c in zip(moments,[-28,64,-47,11,0]))/(24*A.pi())
    vals.extend([E,K-E,l,l*calc(U,lambda t,T,J:t*T)])
    return vals
us=list(map(A,[3,4.25,5,6,9,12,20,36,80,10**20]))
cs=[col(u) for u in us]
M=arb_mat([c[:9] for c in cs[:9]]).transpose()
assert abs(M.det())>0
x=M.solve(arb_mat([[v] for v in cs[9][:9]]))
d=[-x[i,0] for i in range(9)]+[A(1)]
w=[A(1)/100]*8+[A(92)/100,A(0)]
assert all(abs(i)>0 for i in d)
eta=A(1)/10**10
v=[a+eta*b for a,b in zip(w,d)]
assert all(k>0 for k in v)
def sums(p):return [sum(a*b for a,b in zip(p,row)) for row in zip(*cs)]
a,b=sums(w),sums(v)
assert all(abs(i)<A('1e-13') for i in sums(d)[:9])
assert all(i.overlaps(j) for i,j in zip(a[:9],b[:9]))
assert a[8]<1 and b[8]<1
def emit(key,*p):print(key,*[y.str(13) for y in p],flush=True)
emit('det,eta',M.det(),eta)
emit('rival stress shares',*v)
for label,c in [('base',a),('rival',b)]:
    emit(label+' budget z0 dX1 z1 dX2 z2 E C max_height rate',*c)
emit('rate ratio',b[9]/a[9])
supX=eta*sum(abs(q) for q in d)/2
supZ=eta*sum(abs(q)*k[1] for q,k in zip(d,cs))/(2*z0)
emit('uniform X and z/Z, detector envelope coefficient',supX,supZ,B*supX/A(1).exp())
assert supX<A('1e-6') and supZ<A('1e-6') and b[9]/a[9]>10**6
