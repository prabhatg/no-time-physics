from model import *
import numpy as np,csv,sys
def rows(path):
    return [{k:v if k=='mode' else int(v) for k,v in q.items()} for q in csv.DictReader(open(path))]
def labels():
    return rows('original.csv')+rows('ladder.csv')
def sample(i,q,tag,G,window):
    rng=np.random.default_rng([207,i,tag,window])
    m=A(tag)/100
    g=G*(T if window else A('.96'))
    S,M=q['S'],q['M']
    R=q['E'] if 'E' in q else q['Aonly']+q['Bonly']+q['AB']
    E=(m*m+25).sqrt()
    def events(n,d):return int(rng.binomial(n,float(1-(-g*d).exp())))
    s=events(S,A(1));w=events(M,1/A(2).sqrt());r=events(R,m/E)
    a=int(rng.binomial(r,float(vis(5*L))))
    time=space=-1
    if 0<s<S and 0<w<M:
        z=(1-A(w)/M).log()/(1-A(s)/S).log()
        time=margin(abs(A(2).sqrt()*z-1))
    if r:
        z=A(a)/r
        assert z<vis(5*L*11/10) or z>vis(5*L*9/10) or vis(5*L*11/10)<z<vis(5*L*9/10)
        space=int(vis(5*L*11/10)<z<vis(5*L*9/10))
    energy=m*(S+M*A(2).sqrt())+R*E
    out=m*(s+w*A(2).sqrt())+r*E
    assert 0<=s<=S and 0<=w<=M and 0<=a<=r<=R
    return [i,q.get('mode','ladder'),q.get('b',0),q['r'],tag,window,S,M,R,s,w,r,a,time,space,min(time,space),tick(energy) if M+R else tag*S*10**7,tick(out) if w+r else tag*s*10**7]
if __name__=='__main__':
    c=csv.writer(sys.stdout,lineterminator='\n')
    c.writerow('key mode b r mass window S M R s w k plus time arm both prepared emitted'.split())
    for i,q in enumerate(labels()):
        for tag,G in cases:
            for win in [0,1]:c.writerow(sample(i,q,tag,G,win))
