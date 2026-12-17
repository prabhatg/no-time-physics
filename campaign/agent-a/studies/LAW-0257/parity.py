from windows import *
# Uniform ensemble on even/odd occupancy of a contiguous k-slot word.
# Isolated translated subsets use the same solution once. Compare
# ensemble average P normalized by ensemble average E at launch.
print('L k even odd difference')
for L in (10,20,40):
 with ThreadPoolExecutor(4) as pool:
  raw=dict(zip(patterns(),pool.map(cluster,[(s,L) for s in patterns()])))
 for k in range(2,7):
  P=np.zeros(2); E=np.zeros(2)
  for mask in range(1<<k):
   s=[i for i in range(k) if mask>>i&1]
   j=len(s)%2
   a=raw[tuple(i-s[0] for i in s)]/12 if s else np.zeros((126,4))
   P[j]+=-1+np.trapezoid((a[25:,1]-a[25:,0])/3)/100
   E[j]+=1+a[0,1]
  assert abs(E[0]-E[1])<1e-10
  p=P/E;emit(None,L,k,*p,p[0]-p[1])
