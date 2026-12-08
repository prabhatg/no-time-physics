from collections import Counter
from math import comb,log
from counter import CFG,GATE,distribution,plot,require,save


def run():
    m,b=CFG['M'],CFG['B']
    shells=Counter(i.bit_count() for i in range(2**m))
    initial=log(comb(m,b))
    rows=[]
    for n in (1,4,8):
        for d in (0,8,16,32):
            p=distribution(n,d)
            pointer=-sum(w*log(w) for w in p if w>0)
            battery=sum(w*log(comb(m,b-x)) for x,w in enumerate(p))
            entropy=pointer+battery
            # Probability of an individual accessible 16-bit microstate with pointer x.
            check=0.
            for mask in range(2**m):
                k=mask.bit_count()
                x=b-k
                if 0<=x<=n and p[x]>0:
                    prob=p[x]/shells[k]
                    check-=prob*log(prob)
            ladder=sum(x*w for x,w in enumerate(p))
            battery_e=sum((b-x)*w for x,w in enumerate(p))
            rows.append(dict(n=n,deadline=d,completion=p[-1],mean_ladder_energy=ladder,mean_battery_energy=battery_e,
                pointer_entropy=pointer,battery_shell_entropy_change=battery-initial,
                min_reset_work_per_start=entropy-initial,min_reset_work_per_launch=GATE*(entropy-initial),
                pointer_only_prediction=pointer,completed_shell_only_work=log(comb(m,b-n)/comb(m,b)),
                microstate_sum_residual=abs(check-entropy),energy_residual=abs(ladder+battery_e-b),
                probability_residual=abs(sum(p)-1)))
    save(rows)
    held=[r for r in rows if r['n']==4]
    plot([r['deadline'] for r in held],{key:[r[col] for r in held] for key,col in
        [('Joint reset','min_reset_work_per_start'),('Pointer only','pointer_only_prediction'),('Battery contribution','battery_shell_entropy_change')]},
        'Deadline (inverse attempt rate)','Minimum reset work (gap units per start)','Restoring the battery costs work even after reading the pointer')
    require(max(max(r['microstate_sum_residual'],r['energy_residual'],r['probability_residual']) for r in rows)<1e-10,'microstate entropy')
    require(held[2]['battery_shell_entropy_change']>.5 and all(abs(r['completed_shell_only_work'])<1e-12 for r in rows if r['n']==8),'finite shell bound')


if __name__=='__main__':
    run()
