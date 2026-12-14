from family import *
r,k=X[12],X[14]
t={i:s.S.Zero for i in (*X,*params)}
t.update({x:s.S.One,y:s.S.One,r:s.Integer(6),k:s.Integer(3),v:s.Integer(3),H:s.Integer(18),S:-s.Integer(6)})
def at(m):return m.xreplace(t)
A,J,K,L,D,b,c,db=map(at,(a,J,K,L,D,b,c,db))
zero(J*b-at(restrict(F)))
zero(J*c-at(residual(5,b)))
r6=at(residual(6,b,c))
g=K.T*r6
adj=-(K[:,13]*g[4]+K[:,4]*g[13])/2
c=c+adj
w=r6+db*adj
d=L*w
zero(w-J*d)
zero(D.T*r6)
for i,aa in enumerate([A,b,c,d],1):show('add '+str(i),aa)
def emit(seq):
 for i,aa in enumerate(seq,1):
    print(i,s.ilcm(*(u.q for u in aa)))
emit([A,b,c,d])
with open('jet.txt','w') as o:
 for i,aa in enumerate([A,b,c,d],1):
    vec=aa*36**i*(55 if i==4 else 1)
    assert all(u.is_Integer for u in vec)
    print(*vec,file=o)
import csv
for name,aa in [('17-1',A),('34-1',A[[6,7,8,9,10,11,0,1,2,3,4,5,18,19,20,21,23,22,12,13,14,15,17,16,25,24],:])]:
    mass=[s.zeros(14,23) for _ in range(3)]
    for row in csv.DictReader(open('couplings.csv')):
        if row['f']=='0111':
            mass[int(row['sector'])][int(row['row']),int(row['col'])]+=int(row['entry'])*aa[int(row['eta'])]
    ranks=[m.rank() for m in mass]
    print(name,'ranks',ranks,[sorted(m.todok().items()) for m in mass])
    assert ranks==[3,2,2]
print('all thirteen gradient and 26 paired bundle rows vanish through order six')
# A third-order kernel addition preserves bundle through order six
dc=5*D[:,2]
dd=L*db*dc
zero(J*dc)
zero(J*dd-db*dc)
show('dc',dc)
show('dd',dd)
with open('shift.txt','w') as o:
 for i,aa in enumerate([dc,dd],3):
    vec=aa*36**i*(55 if i==4 else 1)
    assert all(u.is_Integer for u in vec)
    print(*vec,file=o)
q=s.Symbol('q')
for n in range(3,7):
    zero(at(residual(n,b,c+q*dc,d+q*dd)))
    print('all 26 bundle rows identically zero, degree',n,'for arbitrary q')
