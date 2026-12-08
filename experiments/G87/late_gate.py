"""Post-primary finite-domain and later-time check."""
import numpy as np
import run

def simulate(first, last, filename):
    run.X = np.arange(first,last+1)
    run.prior.X, run.prior.N = run.X, len(run.X)
    run.CUT = run.X >= 92
    run.PORTS = {'reflected':run.X<=-25, 'unresolved':(run.X>-25)&(run.X<150),
                 'transmitted':run.X>=150}
    h,_ = run.base(8.,0.)
    full = run.joint(h,.1)
    rows = []
    gates = [216.,260.,290.]
    for packet in run.PACKETS:
        v = run.lift(run.initial(packet),False).ravel()
        for t,z in zip(gates,run.chebyshev_states(full,v,gates)):
            u = z.reshape(len(run.X),6,run.L+1,3)
            rows.extend(run.score(u,dict(packet=packet,mirror=8.,original=0.,model='finite',gate=t)))
    run.csv_write(filename,rows)

def main():
    simulate(-460,590,'late_gates_first.csv')
    simulate(-640,650,'late_gates.csv')

if __name__=='__main__':
    main()
