"""Exact noncommuting boundary test and Haar-averaged phase control."""
from junction import bits,ratio,odd,lg,port,Q,I,W,V,permutations,fmpz_mat,isqrt,np
from math import prod
def determinant(g,s,X):
    # Matrix of the boundary form of the full 3-component complex field over Q(omega).
    # Use an integer representation of the cyclotomic ring.
    from math import lcm
    scale=lcm(*(x.denominator for x in [*g,s]))
    A=fmpz_mat(12,12)
    for k in range(12):A[k,k]=int(scale*(sum(g)+(s if k<6 else 0)))
    for a in range(3):
        for row in range(3):
            col=(row-1)%3 if a==2 and X else row
            power=0 if a==0 or a==2 and X else a*row%3
            for i,j in product2:
                t=int(g[a]*scale)
                A[2*row+i,6+2*col+j]-=t*[I,W,V][power][i][j]
                A[6+2*col+i,2*row+j]-=t*[I,W,V][-power][i][j]
    u=int(A.det());v=isqrt(u);assert u==v*v
    return Q(v,scale**6)
product2=[(i,j) for i in [0,1] for j in [0,1]]
for L in [0,1,2,4]:
    for s in [Q(1,16),Q(1)]:
        results=[]
        for X in (False,True):
            D=[]
            for B in bits:
                g=[port(L,j,Q(0))[2] for j in B]
                d=determinant(g,s,X)
                assert all(d==determinant(p,s,X) for p in permutations(g))
                x,y,z=g
                # Compare determinant change with the independent cubic determinant of the path sum.
                S=x**3+y**3+z**3
                if X: assert d-determinant(g,s,False)==(S-3*x*y*z)**2-S**2+6*x*y*z*sum(g)**2*(sum(g)+s)
                D.append(d)
            results.append(ratio(D))
        print('L s commuting noncommuting log contrast',L,s,*results,'%.10g'%(lg(results[1])-lg(results[0])))
        assert results[0]!=results[1]
for L in [0,1,2]:
    def haar(N):
        angles=np.exp(2j*np.pi*np.arange(N)/N)
        def cell(B):
            x,y,z=[float(port(L,b,Q(0))[2]) for b in B];total=x+y+z
            v=x+y*angles[:,None]+z*angles[None,:]
            return np.mean(1/(total*(total+1)-abs(v)**2))
        return np.log(odd(list(map(cell,bits))))
    a=haar(96);b=haar(192)
    assert abs(b-a)<1e-8
    flat=lg(ratio([sum(port(L,j,Q(0))[2] for j in B) for B in bits]))
    print('U1 L flat Haar96 Haar192',L,'%.12g %.12g %.12g'%(flat,a,b))
