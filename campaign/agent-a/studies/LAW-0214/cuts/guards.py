import z3 as z
def test(name,*cons,want=z.unsat):
 s=z.Solver()
 s.add(*cons)
 r=s.check()
 print(name,r)
 assert r==want
px,qx,pp,pq,qq,m2=z.Reals('px qx pp pq qq m2')
shell=[pp==m2,qq==m2]
test('vector divergence',*shell,pp-qq!=0)
T=(pp+pq)*qx+(qq+pq)*px-(px+qx)*(pq+m2)
test('tensor divergence',*shell,T!=0)
test('omit contact',*shell,m2>0,T+(px+qx)*(pq+m2)!=0,want=z.sat)
x,y=z.Reals('x y')
test('boosted null projection',x>=0,y==2*x,x/(1+x)==y/(1+y),x>0)
p=z.Reals('p0 p1 p2 p3')
M=lambda n:sum(k**n*v for k,v in enumerate(p))
cal=[*[v>=0 for v in p],M(0)==1,M(1)==1,M(2)==z.Q(3,2)]
test('third coincidence cap',*cal,p[3]>z.Q(1,12))
test('cubic moment',*cal,M(3)!=z.Q(5,2)+6*p[3])
for name,nums in [('pair',(3,6,3,0)),('rival',(2,9,0,1))]:
 test(name,*cal,*[a==z.Q(b,12) for a,b in zip(p,nums)],want=z.sat)
test('if pairs guaranteed and fully observed',M(1)==2,M(2)==4,
     M(0)==1,*[v>=0 for v in p],p[2]!=1)
for n in (52,53):
 below=100*11**n<12**n
 print('probability of no triples less than one percent',n,below)
 assert below==(n==53)
