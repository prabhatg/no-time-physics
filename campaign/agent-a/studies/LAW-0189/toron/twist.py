from windows import *
def test(L,J,nt):
    T=16
    theta,v,u,W,Z,C=scan(L,T,J,nt)
    s=np.array([pi,0,0])
    # A change of integration variable, including the sea and co-moving principal branch.
    shift=principal(theta+s)
    Y,F=sea(shift,L,T,u,v)
    check=values(shift,L,T,u,Y)
    assert abs(F-Z)<1e-9 and np.max(abs(check/C-1))<1e-9
    # Relative flavor shifts: +pi/2,-pi/2. They change the total momentum label by half a unit.
    Q=s/2
    Y,F=sea(theta,L,T,u,v,Q)
    def pair(Y):
        return corr(Y,u,leg((theta+Q)/L,T,u,0),leg((theta-Q)/L,T,u,0))[1]
    return [F-Z,*energies(pair(W)),*energies(pair(Y))]
for L in [4,6,8]:
    a=np.array(test(L,8,12))
    b=np.array(test(L,12,16))
    printer('relative',L,*b,'change',max(abs(b-a)))
# Independent full Matsubara determinant check.
for L,T in [(4,16),(6,18),(8,12)]:
    z=np.arange(1,5)*.59
    N=np.array([L,L,L,T])
    p=(np.indices(tuple(N)).reshape(4,-1).T*2*pi+z)/N
    raw=np.log(m*m+K*(1-B(p))).sum()
    folded=linecost(z[None,:3],L,T,z[3:])[0,0]
    assert abs(raw-folded)<1e-9
print('common-shift partition and principal observable, mode determinant checks passed')
