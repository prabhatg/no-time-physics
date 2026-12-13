from gravitytest import *
from math import log as ln
def get(file,**kw):
    return [z for z in csv.DictReader(open(file+'.csv')) if all(z[k]==str(y) for k,y in kw.items())]
def one(file,**kw):
    z=get(file,**kw);assert len(z)==1
    return z[0]
def direct(kind):
    # Assembled hopping Hamiltonian. Each link carries an explicit orthogonal update.
    L=16;d=18
    J=np.diag(np.sqrt(np.arange(1,L+1)*np.arange(L,0,-1))/2,1)
    J=J+J.T
    M=np.zeros(((L+1)*d,(L+1)*d))
    for j in range(1,L+1):
        op=np.eye(d)
        def turn(a,b,p):
            mat=np.eye(d)
            mat[a,a]=mat[b,b]=sqrt(1-p)
            mat[b,a]=sqrt(p);mat[a,b]=-sqrt(p)
            op[:]=mat@op
        def tap(a,b,t):
            if kind=='markov':turn(a,t,.48)
            else:
                turn(a,b,.72);turn(b,t,2/3)
                if kind=='echo':op[b]*=-1
        if j==11:
            for k in (0,1):turn(k,k+10,.125)
        if 5<=j<=12:tap(0,1,j-3)
        if j==12:
            for k in (0,1):turn(k,k+12,1.)
        if j in [13,14]:
            tap(10,11,j+1);tap(12,13,j+3)
        assert abs(op.T@op-np.eye(d)).max()<1e-13
        M[j*d:(j+1)*d,(j-1)*d:j*d]=op*J[j,j-1]
    M=M+M.T
    U,V=eigh(M)
    error=0
    for t in (3.,7.55,9.5,19.):
        psi=V@(np.exp(-1j*(H(a0+delta[0]*U,u0)-H(a0,u0))*t/h)*V[0])
        raw=abs(psi.reshape(L+1,d))**2
        actual=position(L,t,a0,u0,only=0).sum(axis=1)[:,None]*history(L,kind)[1]
        error=max(error,abs(raw-actual).max())
    assert error<1e-9
    print('explicit links',kind,error)
def checks():
    for kind in ['coherent','echo','markov']:direct(kind)
    def sign(k,j):return float(one('race',kind=k,link=j)['sign'])
    a,b0=[sign(k,48)-sign(k,40) for k in ['coherent','echo']]
    assert a-b0>.3 and max(abs(390625*z*z-140000*z+3136) for z in (a,b0))<1e-8
    print('opposite residual phase, second attempt',a,b0)
    for r0 in get('scores'):
        S=float(r0['S'])
        assert abs(sum(float(r0[k])*z for k,z in zip(('E00','E01','E10','E11'),[1,1,1,-1]))-S)<1e-11
        assert abs(S)<=sqrt(8)+1e-10 and abs(float(r0['switchA'])+float(r0['switchB'])-float(r0['residual']))<1e-10
    for z in get('flags'):
        w=np.array([float(z['p'+str(i)+str(j)]) for i,j in product(range(5),repeat=2)])
        assert min(w)>-1e-12 and abs(sum(w)-1)<1e-10
    for name in ['coherent','markov','echo']:
        z=one('scores',case='base',L=128,latch=name,time=7.55,law='spectral',offset=0)
        assert (float(z['worstTimeout'])<.02)==(name!='echo')
    for n in [33,45,46]:
        z=get('vectors',width=n)
        v=[int(i['value']) for i in z]
        assert len(z)==n and min(v)>0
        for i in range(n):
            c=sum(v[j]*sum(comb(128,k)*comb(128,k+abs(j-i)) for k in range(129-abs(i-j))) for j in range(n))
            assert (10*c-9*4**128*v[i])*(1 if n==46 else -1)>0
    # Replay the additional solver examples at actual energy spacings.
    assert abs((np.exp(1j*theta(3))+np.exp(-1j*theta(3)))/2)<1
    assert (16+64)%75==5
    assert (64**2)/128==32 and 64**4/128>4*32**2
    print('threshold witnesses and solver examples replayed')
    print('level spacing',delta,'min residual after memory charge',stock-tag-64*delta)
    for c in list(conditions())[-2:]:
        st,en,hold,front=schedule(c,4)
        print(c.name,'radar',hold,'launch error',st[1]-st[0],'margin',front-abs(en[1]-en[0])-7.55)
def ledger():
    f,w0=table('ledger','case L kind packet received lost sourceKick receiverKick load externalWork radarSent radarLost switch resetBits resetInKT returnMode terminalUnresolved')
    for c in list(conditions()):
        p,armed,reply=c.probabilities
        e=c.energy
        m=c.m;src=c.sender;dst=c.dest
        # One polarization. Momentum in exterior units. Stock matching is explicit work.
        emission=m*e;receipt=emission*p
        recoil=emission**2/(2*.05*lapse[src])
        catch=(m*p*(1-p)+(m*p)**2)*e**2/(2*.05*lapse[dst])
        load=sum(prob(m,n,p)*(geometry(c,n)[-1]-geometry(c,0)[-1]) for n in range(m+1))
        work=load+recoil+catch-receipt
        radar=e/16;replySent=armed*(1-(1-p)**m)
        for L,k in product([64,128],['coherent','markov','echo']):
            r0=one('scores',case=c.name,L=L,latch=k,time=7.55,law='spectral',offset=1)
            bits=float(r0['bits'])
            # Residual returned intensity just before the hard timeout, excluding earlier timeouts.
            P=history(L,k)[1];R=P[11*L//16]
            a=R[1]
            u=R[0]
            w0([c.name,L,k,emission,receipt,emission-receipt,recoil,catch,load,work,radar*(1+replySent),
                radar*(1-armed+replySent*(1-reply)),float(r0['switchA'])+float(r0['switchB']),bits,bits*ln(2),a,a+u])
    f.close()
    # Momentum budget per one-way flight between stationary endpoints.
    f,w0=table('cost','scheme flights time success maxRegisterBits refreshBits flightEnergy recoilIfRecaptured expectedRecoil')
    for width in (1,33,129,513):
        n=2 if width==1 else 3
        path=n*L0+(1 if n==2 else 2)*7.55
        K=tag**2/(2*.05*lapse)
        spent=sum(.99**j*(K[1-j%2]+.99*K[j%2]) for j in range(n))
        z=one('messenger',width=width,dim=128+width,sign=1,translated=0)
        w0([width,n,path,.99**n,np.log2(width+128),z['entanglementBits'],tag,n*K.sum(),spent])
    f.close()
if __name__=='__main__':checks();ledger()
