from trials import *
raw=rows('panel.csv')
def trial(q):
    rng=np.random.default_rng([209,q['key'],q['mass'],q['window']])
    closed=int(rng.integers(32)==0)
    def receiver(counts,links):
        return [int(rng.binomial(n,0. if closed else (.875)**links)) for n in counts]
    s,y=receiver([q['s'],q['S']-q['s']],2)
    w,z=receiver([q['w'],q['M']-q['w']],2)
    a,b,c=receiver([q['plus'],q['k']-q['plus'],q['R']-q['k']],3)
    S=s+y;M=w+z;R=a+b+c;k=a+b
    time=arm=-1
    if min(s,w,y,z)>0:
        ratio=(A(z)/M).log()/(A(y)/S).log()
        time=margin(abs(A(2).sqrt()*ratio-1))
        assert time==int((A(y)/S)**(A('1.1')/A(2).sqrt())<A(z)/M<(A(y)/S)**(A('.9')/A(2).sqrt()))
    if k:
        angle=(2*A(a)/k-1).acos()
        arm=margin(abs(angle/(5*L)-1))
        assert arm==int(vis(5*L*11/10)<A(a)/k<vis(5*L*9/10))
    N=q['S']+q['M']+q['R']
    pulse=2*N+q['R']
    assert S<=q['S'] and M<=q['M'] and R<=q['R']
    return [q['key'],q['mode'],q['b'],q['r'],q['mass'],q['window'],closed,S,M,R,s,w,k,a,time,arm,min(time,arm),N,S+M+R,pulse,2*N,q['high']]
if __name__=='__main__':
    c=csv.writer(sys.stdout,lineterminator='\n')
    c.writerow('key mode b r mass window closed S M R s w k plus time arm both resets accepted packets bits sourceUpper'.split())
    for q in raw:c.writerow(trial(q))
