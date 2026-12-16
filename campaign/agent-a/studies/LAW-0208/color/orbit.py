"""A rank certificate over a quotient of Z[zeta24,1/3]."""
import sympy as s
p=97
g=next(j for j in range(2,p) if pow(j,24,p)==1 and pow(j,8,p)!=1 and pow(j,12,p)!=1)
assert (g**8-g**4+1)%p==0
print('modulus',p,'image of zeta24',g)
def mod(x):return x.applyfunc(lambda a:int(a)%p)
def mat(A,B):return mod(A*B)
def u(j):return s.diag(1,pow(g,j,p),pow(g,-j,p))
# Fourier projector onto S eigenvectors, S e_j=e_{j+1}.
F=s.Matrix(3,3,lambda i,j:pow(g,-8*int(i*j),p))
Fi=s.Matrix(3,3,lambda i,j:pow(g,8*int(i*j),p)*pow(3,-1,p))
assert mat(F,Fi)==s.eye(3)
def v(j):return mat(mat(F,u(j)),Fi)
assert v(8)==s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
def rank(A):
    rows=A.tolist()
    k=0; pivots=[]
    for j in range(len(rows[0])):
        safe=[l for l in range(k,len(rows)) if rows[l][j]%p]
        if not safe:continue
        i=safe[0];rows[i],rows[k]=rows[k],rows[i]
        pivots.append(int(rows[k][j])%p)
        inv=pow(int(rows[k][j]),-1,p)
        rows[k]=[(inv*z)%p for z in rows[k]]
        for l in range(k+1,len(rows)):
            rows[l]=[(x-rows[l][j]*y)%p for x,y in zip(rows[l],rows[k])]
        k+=1
    return k,pivots
for j in [3,6,8]:
    z=s.symbols('z:9');B=s.Matrix(3,3,z)
    U,V=u(j),v(j)
    P=mat(mat(mat(U,V),u(-j)),v(-j))
    paths=[mod(U**4),mod(V**4),P,mat(mat(U,P),u(-j)),mat(mat(V,P),v(-j))]
    A=s.Matrix([q for D in paths for q in (D*B-B*D)]).jacobian(z)
    k,pivots=rank(A)
    print('alpha =',j,'pi/12 rank',k,'pivots',*pivots)
    assert k==8
