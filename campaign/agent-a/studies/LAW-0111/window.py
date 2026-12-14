import envelope as e
import pulse
from pulse import *
def corrected(site,setting,dt,bands,filtered):
    return e.shaped(site,setting,times[site],bands)
def one(args):
    global times
    e.steps,label=args
    times={'equal':[5.2,5.2],'baseline':[7.5*NA,7.5*NB],'swapped':[7.5*NB,7.5*NA]}[label]
    pulse.analyze=corrected
    *_,D,Nloc=sector(9)
    late=(times/Nloc).max()
    front=(7/16/D).min()
    return [[label,e.steps,*times,*r[3:-1],late,front] for r in trial((8,5.2,False))]
if __name__=='__main__':
    pulse.states=input_state()
    f,w=table('window','policy steps tauA tauB dephased E00 E01 E10 E11 S leakA0 leakA1 leakB0 leakB1 workA0 workA1 workB0 workB1 latest earliest')
    with Pool(4) as pool:
        for rows in pool.imap(one,product((128,256),('equal','baseline','swapped'))):
            for r in rows:w(r)
            print(*rows[0][:4],rows[0][9],max(rows[0][10:14]),*rows[0][-2:],flush=True)
    f.close()
