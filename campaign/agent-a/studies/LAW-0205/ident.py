from cuts import *
from flint import arb_mat
# Each column is divided by its stress budget and then scaled by B.
def column(a):
 us=common(A(a));b,z=totals(us);f=B/b
 v=[A(1),z*f]
 for q in (A(1)/4,A(1),A(4),A(10)**8):
  v+=[f*calc(us,lambda t,T,J:T*q/(t+q))/B,f*calc(us,lambda t,T,J:J*q/(t*(t+q)))/z0]
 v+=[f,f*calc(us,lambda t,T,J:t*T)]
 return v
cols=[column(t) for t in [3,4.25,5,6,9,12,20,10**8]]
M=arb_mat([v[:6] for v in cols[:6]]).transpose()
assert abs(M.det())>0
x=M.solve(arb_mat([[y] for y in cols[7][:6]]))
d=[-x[j,0] for j in range(6)]+[A(0),A(1)]
def summarize(w):return [sum(a*b for a,b in zip(w,row)) for row in zip(*cols)]
w=[A(1)/6]*6+[A(0)]*2
print('initial maximum attenuation, lower ticks 1e-10',tick(summarize(w)[10]))
if summarize(w)[10]>1:
 # Preserve the stress budget while assigning enough to the seventh cutoff.
 v=summarize(w)[10];j=cols[6][10]
 r=(A('.9')-j)/(v-j)
 assert 0<r<1
 w=[r/6]*6+[1-r,A(0)]
 print('repair: fraction left in first six',tick(r))
a=summarize(w);u=summarize(d)
assert all(y.contains(0) for y in u[:6])
limits=[-w[i]/d[i] for i in range(6) if d[i]<0]
if u[10]>0:limits.append((1-a[10])/u[10])
c=min(limits)/2
v=[w[j]+c*d[j] for j in range(8)]
assert all(t>=0 for t in v)
b=summarize(v)
assert b[10]<1
assert all(a[i].overlaps(b[i]) for i in range(6))
print('base weights and rival weights in stress units')
for t in (w,v):show('weights',*t)
for name,ts in [('base',a),('changed',b)]:
 print(name,"budget-relative,J, drops X,z at .25,1,4,1e8, max f, rate",*[str(t.str(17)) for t in ts])
print('rate ratio, spacing ratio, high-wave relative QX shift',*[t.str(13) for t in [b[11]/a[11],(b[11]/a[11]).root(4),(1-b[8])/(1-a[8])-1]])
show('absolute mismatch at Q=4',abs(a[6]-b[6]),abs(a[7]-b[7]))
assert b[11]>10*a[11] and abs(a[6]-b[6])<A('.01') and abs(a[7]-b[7])<A('.01')
assert (1-b[8])>1000*(1-a[8])
