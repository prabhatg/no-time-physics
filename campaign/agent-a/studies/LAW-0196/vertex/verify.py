"""Independent closed-form Arb check, with no imports from probe or SMT code."""
from flint import arb,ctx
import csv
from itertools import product
ctx.prec=224
assert __debug__
one=arb(1)
s=arb(2).sqrt()
h=2-s
z_by_tag=dict(original=arb(0),rival=24*one/25,reflected=-24*one/25,below=-one,above=one)
keys=set()
mA,mP=1+h*h/16,1+5*h*h/4

def check(t,x):assert abs(x*10**16-int(t))<one/2

def norms(z,mode):
    # Closed expressions after eliminating both signs inside each block.
    C,D=1+h/2,1-h/2
    swap=arb(0)
    raa=1+(h/(2*mA))**2
    pp0=(C**4+D**4)/2+3*h*h*(C*C+D*D)+h**4
    pp=pp0+z*h**3*(6+h*z)
    ap=mA*mP+h*h*(1+h*z)/2
    if mode=='redraw':return swap,one,one,one
    if mode=='mix':
        swap=z*h*(6+h*z)/(4*C*C*(1+z))
        assert 0<swap<1
        pp=pp0
    return swap,raa,pp/mP**2,ap/(mA*mP)

def singles(W,n,m):
    # Analytic reduction of path enumeration and external pole residues.
    ca=s/2 if W==8 else (2+s).sqrt()/2
    sa=(1-ca**2).sqrt()
    B=(2+ca)/3*((2+s/2)/3)**n
    a=2*arb.pi()/W
    c=(2+a.cosh())/B-2
    assert c>1
    E=c.acosh()
    for sig in (1,-1):
        assert ((a/2).sinh()**2+3*(1-B*(2+(sig*E).cosh())/3)/2).contains(0)
    # Forward/backward transfer shape at E_probe = E, S=2E.
    x=(-E).exp()
    y=(-3*E).exp()
    shape=(2*E).sinh()/((2*E).cosh()-E.cosh())
    assert 0<y<x<1 and (1/(1-x)+y/(1-y)-shape).contains(0)
    assert 1/(1-x)<shape and 1/(1-y)<shape
    J=sa*(2+c)/((2+ca)*(c*c-1).sqrt())
    assert 0<J<2 and (J*3/100)**2<1
    return m*(J/100)**2

with open('results.csv') as f:
    rows=list(csv.reader(f))
assert rows.pop(0)=='W,L,model,reset,swap,A,P,AA,PP,AP,PA,RAA,RPP,RAP,RPA'.split(',')
for row in rows:
    W,L=map(int,row[:2])
    label,mode=row[2:4]
    key=W,L,label,mode
    assert key not in keys and L%8==L%W==0
    keys.add(key)
    A=singles(W,1,mA)
    P=singles(W,2,mP)
    swap,raa,rpp,rap=norms(z_by_tag[label],mode)
    vals=swap,A,P,A*A*raa,P*P*rpp,A*P*rap,A*P*rap,raa,rpp,rap,rap
    for col,v in zip(row[4:],vals,strict=True):check(col,v)
assert keys=={(W,L,k,m) for W,L,k,m in product((8,16),(16,32,48,64),z_by_tag,('keep','redraw','mix'))
             if m!='mix' or k=='rival'}
old=norms(arb(0),'keep')
new=norms(24*one/25,'keep')
mix=norms(24*one/25,'mix')
assert all((x-y).contains(0) for x,y in zip(old[1:3],mix[1:3]))
assert (new[3]-mix[3]).contains(0) and mix[3]-old[3]>6*one/100
assert new[2]/old[2]>132*one/100
print('88 rows, 968 Arb intervals including singles, repeats and normalized coefficients')
for k,m in [('original','keep'),('rival','keep'),('rival','mix')]:
    print(k,m,'swap,AA,PP,AP',*(f.str(12,radius=False) for f in norms(z_by_tag[k],m)))
print('Both transfer directions nonzero in all 16 spectral controls')
# Additional control. Explicitly sum a choice-dependent reset over four tags.
v=[7*one/5,-7*one/5,-one/5,one/5]
u=[1,1,-1,-1]
Ya=[(1+h*p/4)**2 for p in u]
Yp=[(1+h*(p/2+r))**2 for p,r in zip(u,v)]
keep=1/(1+h*24/25)
for x,y in ((Ya,Yp),(Yp,Ya)):
    pair=sum(x[i]*y[j]*(keep*int(i==j)+(1-keep)/4) for i,j in product(range(4),repeat=2))/4
    assert (pair/(mA*mP)-old[3]).contains(0)
print('A future-aware reset matches both mixed observations too')

# Independent four-site check. Read only the inverse as a witness.
from fractions import Fraction as F
with open('orders.log') as f:
    lines=[line.split() for line in f]
assert [line[0] for line in lines]==['X,Y','Y,X','contact','expected','G']
assert len(lines[-1])==17
D=range(4)
def tab(f):return [[f(i,j) for j in D] for i in D]
def mul(A,B):return tab(lambda i,j:sum(A[i][k]*B[k][j] for k in D))
def sq(A):return sum(v*v for row in A for v in row)
G=tab(lambda i,j:F(lines[-1][1+4*i+j]))
H=tab(lambda i,j:F(3,2) if i==j else -F(1,4) if (i-j)%2 else F(0))
J=tab(lambda i,j:F((i-j+2)%4-2,4) if (i-j)%2 else F(0))
assert mul(G,H)==mul(H,G)==tab(lambda i,j:int(i==j))
def site(A):return tab(lambda i,j:A[i][j]*(int(j==0)-int(i==0)))
U=mul(mul(G,J),G)
L=mul(U,mul(site(H),G))
R=mul(mul(G,site(H)),U)
C=mul(G,mul(site(J),G))
assert all(L[i][j]+R[i][j]-C[i][j]+site(U)[i][j]==0 for i,j in product(D,repeat=2))
for X,row in zip((L,R,C,site(U)),lines):assert sq(X)==F(row[1])>0
print('Exact rational ring witness verified, three deletion controls fail')

# Closed-walk addendum: one-step trace, by moments of the shortest paths.
from itertools import permutations,combinations
def frac(text):
    x=F(text)
    return arb(x.numerator)/x.denominator
with open('walks.log') as f:
    lines=[line.split() for line in f]
assert len(lines)==5 and lines[-1][0]=='total'
total=arb(0)
waves=[(i*arb.pi()/4).sin() for i in range(8)]
for k in range(1,5):
    subtotal=arb(0)
    for face in combinations(range(4),k):
        if 2 not in face:continue
        for signs in product((-1,1),repeat=k):
            for phase in range(0,8,2):
                path_values=[]
                for path in permutations(list(zip(face,signs))):
                    at=phase
                    for axis,step in path:
                        if axis==2:
                            path_values.append(step*waves[at%8])
                            break
                        if axis<2:at+=step
                m1,m2,m3,m4=[sum(v**p for v in path_values)/len(path_values)
                              for p in range(1,5)]
                subtotal+=(2*m4-8*m1*m3+6*m2*m2)/(216*2**k)
    tag,n,left,right=lines[k-1]
    assert tag=='axes' and int(n)==k
    assert abs(subtotal-frac(left)-s*frac(right))<arb('1e-40')
    total+=subtotal
assert abs(total-frac(lines[-1][1])-s*frac(lines[-1][2]))<arb('1e-40')
assert total>13*one/1000
for W in (8,16):
    d=3*one/2+(arb.pi()/W).sinh()**2
    assert d<2
    sep=4*(new[2]-old[2])*mP*mP*total/d
    assert sep>3*one/100
    print('W',W,'n=1 fourth separation floor x 1e9',int((sep*10**9).floor().unique_fmpz()))
