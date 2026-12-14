from transfer import *
def rows(file,**kw):
    return [r for r in csv.DictReader(open(file+'.csv')) if all(r[k]==str(v) for k,v in kw.items())]
def one(file,**kw):
    x=rows(file,**kw);assert len(x)==1
    return x[0]
def num(file,field='S',**kw):return float(one(file,**kw)[field])
def main():
    q=dict(scheme='local',phase=0)
    for c in cases():
        assert abs(sum(float(r['prob']) for r in rows('events',case=c.name))-1)<1e-10
        for s in (0,c.steps):
            z=rows('scores',case=c.name,steps=s)
            assert abs(float(z[2]['S'])+float(z[3]['S'])-2*float(z[4]['S']))<1e-9
    for name in ['scores','stock','capture','band','check']:
        for r in rows(name):
            assert abs(sum(float(r[k])*v for k,v in zip(('E00','E01','E10','E11'),[1,1,1,-1]))-float(r['S']))<1e-10
    for title in ('base','reverse','gapB','hot','long'):
        assert num('scores',**q,case=title,steps=128)>2.2
    assert num('scores','timingFailure',case='detour',steps=128,**q)>.95
    assert num('capture',L=128,nominal=6.3,slices=128)<2.2
    assert num('band',width=1,slices=256)<2
    v=one('check',rule='local')
    assert float(v['S'])>2.2 and float(v['leakActive'])<.0001 and float(v['missActive'])<.02
    assert abs(float(v['S'])-num('band',width=4,slices=256))<.001
    assert abs(num('mass',L=0)-num('scores',case='base',steps=128,**q))<1e-12
    assert num('mass','marginMin',L=128)>0>num('mass','marginMin',L=512)
    for r in rows('conditional'):
        rho=np.array([float(r['r'+str(i)+a]) for i in range(16) for a in ('re','im')]).view(complex).reshape(4,4)
        assert abs(np.trace(rho)-1)<1e-10 and np.linalg.eigvalsh(rho).min()>-1e-10
    for k in ['S','leakB1']:
        print('mesh and slice change',k,num('scores',k,case='fine',steps=256,**q)-num('scores',k,case='base',steps=128,**q))
    print('maximum exponential errors',*[max(float(r[k]) for r in rows('matrix')) for k in ['unitarity','balance']])
    print('four-site gate, 4 vs 8 bands S difference',abs(float(v['S'])-num('band',width=4,slices=256)))
    print('loss channel max error',max(float(z['krausError']) for z in rows('ledger')))
    print('detector memory erasure in kBT',log(2)*float(v['bits']))
    print('base timing min margin',min(float(z['margin']) for z in rows('events',case='base',ack=1)))
    f,w=table('routes','out back radarProper requiredHold actualHold late margin')
    for c in [Setup(extra=.8),Setup(length=(L0+.8)/L0,extra=-.8)]:
        start,end,finish,front,hold=clock(c,4)
        w([c.delay,c.ret,hold,c.ret*NB,start[1]*NB,start[1]-start[0],front+end.min()-finish.max()])
    f.close()
    assert len({v['radarProper'] for v in rows('routes')})==1
    # Simultaneous exact oscillator formulas check the composed intervals.
    c=Setup(simultaneous=True)
    G,_,phase,z=channel(c,4,True)
    for i in range(4):
        raw,ph,stats=branch_pinned_check(i)
        assert abs(raw-z[i]).max()<1e-11 and abs(ph-phase[i])<1e-10
    print('four simultaneous oscillator states and timing ambiguity checked')
def branch_pinned_check(i):
    om,J,*_=line_data(512)[0]
    B=((1-2*np.array(divmod(i,2)))*np.array([fA,fB])*lapse)@J/D0/np.sqrt(2*h*om**3)
    r=om*D0*T
    return B*(1-np.exp(-1j*r)),np.sum(B**2*(r-np.sin(r))),None
if __name__=='__main__':main()
