from trials import *
spec={(int(q['tag']),q['closure'],q['p']):int(q['probability']) for q in csv.DictReader(open('spectrum.csv')) if q['w']=='.02'}
def read(i,q,tag,window):
    rng=np.random.default_rng([207,i,tag,window])
    m=A(tag)/100; n=m*m
    S,M=q['S'],q['M']
    R=q['E'] if 'E' in q else q['Aonly']+q['Bonly']+q['AB']
    def events(j,p):
        prob=spec[tag,['short','long'][window],p]
        return int(rng.binomial(j,(10**12-prob)/10**12))
    s,w,r=events(S,'0'),events(M,'m'),events(R,'5')
    a=int(rng.binomial(r,float(vis(5*L))))
    time=space=-1
    if 0<s<S and 0<w<M:
        z=(1-A(w)/M).log()/(1-A(s)/S).log()
        time=margin(abs(A(2).sqrt()*z-1))
    if r:
        z=A(a)/r
        assert z<vis(5*L*11/10) or z>vis(5*L*9/10) or vis(5*L*11/10)<z<vis(5*L*9/10)
        space=int(vis(5*L*11/10)<z<vis(5*L*9/10))
    def cost(v):
        return sum((n+v+p*p).sqrt()*k for k,p in [(S,A(0)),(M,m),(R,A(5))])
    assert 0<=s<=S and 0<=w<=M and 0<=a<=r<=R
    return [i,q.get('mode','ladder'),q.get('b',0),q['r'],tag,window,S,M,R,s,w,r,a,time,space,min(time,space),tick(cost(-A('.02'))),tick(cost(A('.02')))+1]
if __name__=='__main__':
    c=csv.writer(sys.stdout,lineterminator='\n')
    c.writerow('key mode b r mass window S M R s w k plus time arm both low high'.split())
    for i,q in enumerate(labels()):
        for tag,G in cases:
            for win in [0,1]:c.writerow(read(i,q,tag,win))
