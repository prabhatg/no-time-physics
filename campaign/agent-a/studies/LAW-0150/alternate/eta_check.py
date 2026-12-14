from fractions import Fraction
L=open('eta.log').read().splitlines()
assert len([k for k in L if k.startswith('MC ') and 'verified' in k])==6
res={}
for line in L:
 if not line.startswith('Y1 '):continue
 v=line.split()
 n,r=int(v[2]),int(v[4])
 a,b,c=map(int,v[6:9])
 assert b==c==0
 assert list(map(int,v[10:13]))==[-a,0,0] and list(map(int,v[14:17]))==[0]*3
 res[n,r]=Fraction(a,12**(n+1))
assert len(res)==12
for i in (0,1):
 assert all(not res[j,i] for j in range(1,6))
 assert res[6,i]
 print('order',i,'bare at six',res[6,i],'corrected 0, Y1 gradient at seven 0')
