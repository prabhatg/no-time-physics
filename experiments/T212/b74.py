from common import *
from scipy.linalg import expm
from scipy.special import gammainc
RULES=[('exclusion','independent_sites'),('exclusion','mean_phase'),('exclusion','mean_phase'),
       ('exclusion','independent_sites'),('exclusion','factorized_pair')]
def matrices(bias,disconnected=False):
    n=8;Q=np.zeros((n,n));rewards=np.zeros((3,n))
    for s in range(n):
        for site,a,b in [(0,.5+bias,.5-bias),(2,.5-bias,.5+bias)]:
            occupied=(s>>site)&1
            rate=b if occupied else a
            Q[s^(1<<site),s]+=rate
            rewards[0,s]+=rate
            if site==2:rewards[1,s]+=rate*(1 if occupied else -1)
        if not disconnected:
            for j in (0,1):
                if ((s>>j)^(s>>(j+1)))&1:
                    Q[s^(3<<j),s]+=.8;rewards[0,s]+=.8
        Q[s,s]=-Q[:,s].sum()
        rewards[2,s]=(s>>1)&1
    return Q,rewards
def propagated(A,t,obs):
    e=np.zeros(8,complex);e[1]=1.
    if not obs:return expm(A*t)@e
    return advance(lambda _,y:A@y,t,e)
def run(i,rule):
    for c,bias in product(list(schedules()),(0.,.36)):
        t=flight(c,rule=='observe')[0];Q,rew=matrices(bias,rule=='independent_sites')
        initial=np.zeros(11);initial[1]=1.
        aug=np.zeros((11,11));aug[:8,:8]=Q;aug[8:,:8]=rew
        data=advance(lambda _,y:aug@y,t,initial) if rule=='observe' else expm(aug*t)@initial
        P=data[:8];activity,heat,dwell=data[8:]
        phase=(np.exp(.94j*dwell) if rule=='mean_phase' else propagated(Q+.94j*np.diag(rew[2]),t,rule=='observe').sum())
        digs=np.arange(8);l=digs&1;m=(digs>>1)&1
        pair=np.dot(l*m,P) if rule!='factorized_pair' else np.dot(l,P)*np.dot(m,P)
        vals=[{'expected_jump_count':activity},{'clock_phase_real':phase.real,'clock_phase_imag':phase.imag},
              {'interference_visibility':abs(phase)},{'signed_right_bath_energy':heat},{'neighbor_joint_occupancy':pair}][i]
        for key,val in vals.items():yield name(*c,bias),key,val,.01
