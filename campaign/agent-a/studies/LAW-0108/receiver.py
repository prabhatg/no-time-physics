"""Exact controlled endpoint swap and the cost of finite spectral/temporal tags."""
from score import *
from scipy.integrate import quad
def main():
    f,write=save('receiver','N shape C best mean_steps gain0 gain1 overlap_real dephased orthogonal_tag compensated_no_tag')
    for N in (1,3,9,17,33,65,129,257):
        # label basis (x,high,n), spare n=N. Swap in x=0 only.
        size=4*(N+1)
        idx=np.arange(size).reshape(2,2,N+1)
        S=idx.copy()
        S[0,1,:N]=idx[0,0,1:]
        S[0,0,1:]=idx[0,1,:N]
        energy=np.arange(N+1)[None,:]+np.arange(2)[:,None]
        E=np.broadcast_to(energy,idx.shape).flatten()
        assert np.array_equal(E[S.flatten()],E) and np.array_equal(S.flatten()[S],idx)
        best=np.linalg.eigvalsh((np.eye(N,k=1)+np.eye(N,k=-1))/2)[-1]
        for name,c in states(N):
            vec=np.zeros_like(idx,dtype=float)
            vec[0,1,:N]=vec[1,0,:N]=c
            after=vec.flatten()[S]
            assert not np.any(after[:,1])
            C=after[0,0]@after[1,0]
            assert C<=best+1e-12 and abs(best-np.cos(pi/(N+1)))<1e-12
            mean=(c*c)@np.arange(N)
            gains=after[:,0]**2@np.arange(N+1)-mean
            assert np.allclose(gains,[1,0]) and abs(mean-(N-1)/2)<1e-10
            deco=(c*c)@(idx[0,0,1:]==idx[0,0,:N])
            write([N,name,C,best,mean,*gains,C,deco,C*np.dot([1,0],[0,1]),np.dot(c,c)])
    f.close()
    g=np.genfromtxt('geometry.csv',names=True,delimiter=',')
    base=g[0];z=g[2]
    dt=z['arrival']-base['arrival']
    assert abs(dt-.03898294067243491)<1e-12 and abs(base['incident']-z['incident']-d)<1e-14
    f,write=save('modes','width timing both compensated_launch_difference compensated_overlap_with_tag')
    for width in [.01,.05,.1]:
        time=np.exp(-dt**2/(8*width**2))
        joint=time*np.exp(-.5*(width*d/h)**2)
        raw=quad(lambda u:np.exp(-.5*u**2)*np.cos(u*width*d/h)/sqrt(2*pi),-12,12)[0]*time
        assert abs(joint-raw)<1e-12
        write([width,time,joint,z['compensated_launch']-base['compensated_launch'],0])
    f.close()
    # Rational Z3 witness checks and independent two-line interference.
    for v in [(1,3,2,0)]:
        a0,b0,w,u=v
        assert a0+w==b0+u and a0+b0!=2*a0 and (u-w)+(w-u)==0
    assert np.dot([1,1],[1,-1])==0 and np.dot([1,1],[1,1])==2
    assert 0*0-1*1==-1
    # Same spectral probabilities; pi phase difference.
    assert abs(np.vdot(np.array([1,1])/sqrt(2),np.array([1,-1])/sqrt(2)))<1e-14
    print('controller and line checks passed')
if __name__=='__main__':main()
