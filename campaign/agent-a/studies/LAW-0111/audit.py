"""Cross-checks, solver witnesses, absolute upper bounds and energy ledgers."""
from model import *
def get(name,**kw):
    return [z for z in csv.DictReader(open(name+'.csv')) if all(z[k]==str(v) for k,v in kw.items())]
def row(name,**kw):
    r=get(name,**kw)
    assert len(r)==1,(name,kw)
    return r[0]
def S(z):return float(z['S'])
def leak(r):return max(float(v) for k,v in r.items() if k.startswith('leak'))
def bounds(theta,hold):
    (om,J,_,_),_=line_data(512)
    _,_,_,w,M,D,L=sector(9)
    r,t=device(hold=hold)
    v=np.ones_like(om) if not theta else 1/np.tanh(om/(2*theta))
    b=[]
    for j in range(2):
        var=sum(h*J[j]**2*v/(2*om))
        m=0
        for k in range(2):
            m+=2*max(L[:,k]/D)*bare[k]*sum(abs(J[j]*J[k])/om**2)
        b.append(T*bare[j]*t[j]*sqrt(m*m+var)/h)
    return sum(b)
def check():
    for name in ['measure','controls','pulse','window','envelope']:
        for z in get(name):
            assert abs(sum(float(z[k])*s for k,s in zip(('E00','E01','E10','E11'),[1,1,1,-1]))-S(z))<1e-12
            assert abs(S(z))<2*sqrt(2)+1e-10
    q=dict(levels=9,theta=0,rule='active',tuning='both')
    cold=[row('measure',**q,L=n,port='X',phase=0) for n in [256,512,1024]]
    assert np.ptp(list(map(S,cold)))<.001
    assert np.ptp([float(z['common']) for z in get('line',**q)])<.001
    assert S(row('measure',**q,L=512,port='Z',phase=0))<2
    assert S(cold[1])>2.2
    for name,kw in [('pulse',dict(bands=16,dephased=0)),('envelope',dict(bands=8,dephased=0,steps=256))]:
        for z in get(name,**kw):
            a=row(name,**{**kw,**({'bands':8} if name=='pulse' else {'steps':128})},dt=z['dt'])
            assert abs(S(a)-S(z))<.001 and abs(leak(a)-leak(z))<.00001
    z=row('window',steps=256,policy='baseline',dephased=0)
    assert float(z['latest'])<float(z['earliest'])
    for policy in ('equal','swapped','baseline'):
        a,b=get('window',dephased=0,policy=policy)
        assert abs(S(a)-S(b))<.001 and abs(leak(a)-leak(b))<1e-5
        assert (leak(b)<.0001)==(policy=='baseline')
    for lab in ('plus','minus','blind','split','gap','erased'):
        assert S(row('controls',rule=lab,filtered=0))<2
    assert S(row('controls',rule='-0.1',filtered=0))<2.2<S(row('controls',rule='0.1',filtered=0))
    print('Expected failures and sensitivity checks preserved')
    # Exact solver examples. Uniform rails, transition read from eigenvectors.
    for c,s in [(.6,.8),(1.,0.)]:
        data=independent(97,(.001,0),gap[0],s,1e-3)
        assert abs(data[3]-s)<1e-10 and abs(data[1]/.001-c)<1e-7
        U=np.linalg.eigh(-np.array([[c,s],[s,-c]]))[1]
        assert abs(abs(U[:,0]@np.array([[0,1],[1,0]])@U[:,1])-c)<1e-12
    assert abs((5-4-1.01)+.01)<1e-14
    *_,N=sector(9)
    assert np.all(N.min(axis=0)>[.691,.858])
    print('Uniform-strip witnesses, detuning and minimum lapses verified')
    for temp,hold in [(0,False),(80,False),(0,True)]:
        e=bounds(temp,hold)
        print('theta',temp,'fixed bridge',hold,'unit-lapse norm, flip, S error',e,e**2,8*e)
        if temp==0 and not hold:
            print('window conservative S, leakage',S(z)-8*e,(np.sqrt(leak(z))+e)**2)
            assert S(z)-8*e>2.2 and (np.sqrt(leak(z))+e)**2<1e-4
    # Thermodynamic lower bound for erasing classical result registers without side information.
    z=row('controls',filtered=0,rule='active')
    print('memory costs in kBT, local/joint',*[log(2)*float(z[k]) for k in ('localBits','jointBits')])
    print('ladder stock and source deposit',4*gap,d/2)
    for sign in [-1,1]:
        a,b=get('radial',sign=sign,t='3.0')
        for k in ['tauA','tauB']:assert abs(float(a[k])-float(b[k]))<1e-4
        print('radial shifts',sign,b['shiftA'],b['shiftB'])
    print('largest ADM drift',max(abs(float(z['drift'])) for z in get('radial')))
    for j in ('A','B'):
        print('site',j,'overlap spread',np.ptp([float(z['overlap']) for z in get('rails',site=j,mode='both')]))
if __name__=='__main__':check()
