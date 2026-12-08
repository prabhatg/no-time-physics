from math import exp, sqrt
import numpy as np
from scipy.special import gammainc
from counter import GATE, distribution, generator, plot, rates, require, save


def attempts(n,d):
    # Poisson uniformization with a rate-one attempt stream including blocked cells.
    prob=np.zeros(n+1)
    prob[0]=1.
    weight=exp(-d)
    out=weight*prob
    for j in range(1,190):
        new=np.zeros(n+1)
        new[-1]=prob[-1]
        for x in range(n):
            up,down=rates(x)
            new[x]+=prob[x]*(1-up-down)
            new[x+1]+=prob[x]*up
            if x:
                new[x-1]+=prob[x]*down
        prob=new
        weight*=d/j
        out+=weight*prob
    return out


def run():
    rows=[]
    for n in (1,4,6):
        transient=generator(n)[:n,:n]
        ones=np.ones(n)
        means=np.linalg.solve(-transient.T,ones)
        second=np.linalg.solve(-transient.T,2*means)
        mean=means[0]
        cv=sqrt(second[0]-mean**2)/mean
        for d in (0,8,16,32):
            p=distribution(n,d)
            checked=attempts(n,d)
            rows.append(dict(n=n,deadline=d,completion=p[-1],timed_out=1-p[-1],
                completion_per_launch=GATE*p[-1],mean_eventual=mean,cv_eventual=cv,
                replenished_completion=distribution(n,d,True)[-1],matched_mean_erlang_cv=1/sqrt(n),
                matched_mean_erlang_completion=gammainc(n,d*n/mean),
                uniformization_residual=max(abs(p-checked)),norm_residual=abs(sum(p)-1)))
    save(rows)
    held=[r for r in rows if r['n']==4]
    plot([r['deadline'] for r in held],{'Finite battery':[r['completion'] for r in held],
        'Replenished battery':[r['replenished_completion'] for r in held],
        'Mean-matched irreversible':[r['matched_mean_erlang_completion'] for r in held]},
        'Deadline (inverse attempt rate)','Fraction triggered per counter start','First passage of a four-step counter')
    require(max(max(r['uniformization_residual'],r['norm_residual']) for r in rows)<1e-11,'clock probabilities')
    require(all(abs(r['completion']-(1-exp(-.75*r['deadline'])))<1e-11 for r in rows if r['n']==1),'one-step calibration')
    h=held[2]
    require(abs(h['completion']-h['replenished_completion'])>.02 and abs(h['cv_eventual']-.5)>.025,'held finite resources')


if __name__=='__main__':
    run()
