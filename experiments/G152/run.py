"""Track a herald tag through a finite cyclic sequence of reversible resets."""
from collections import defaultdict
from itertools import product
from math import exp
from readout import CFG, mutual_information, plot, probability, require, save


def simulate(n,beta):
    q = 1/(1+exp(beta))
    p = CFG["p_return"]
    # Keys carry first herald (fixed at first write), memory and all tape cells.
    states = {}
    for bits in product(range(2),repeat=n+1):
        w = 1.
        for bit in bits:
            w *= probability(bit,q)
        states[-1,bits[0],bits[1:]] = w
    rows=[]
    for absolute in range(n+2):
        address=absolute % n
        new, joint = defaultdict(float), defaultdict(float)
        work = heat = memory_increment = 0.
        for (tag,m,cells),w in states.items():
            for herald in (0,1):
                weight = w*probability(herald,p)
                first = herald if absolute==0 else tag
                written = m ^ herald
                blank = cells[address]
                tape = cells[:address]+(written,)+cells[address+1:]
                new[first,blank,tape] += weight
                joint[first,blank] += weight
                work += weight*(written-m)
                heat += weight*(written-blank)
                memory_increment += weight*(blank-m)
        states=new
        b0=joint[0,1]/(1-p)
        b1=joint[1,1]/p
        predicted=(1-2*q) if absolute==n else 0.
        rows.append(dict(tape_cells=n,beta_gap=beta,cycle=absolute+1,zero_based_address=address,
            p_return=p,blank_given_first_miss=b0,blank_given_first_return=b1,
            blank_marginal=joint[1,1]+joint[0,1],tagged_difference=b1-b0,
            predicted_difference=predicted,fresh_cell_prediction=0.,tag_memory_information_nats=mutual_information(joint),
            write_work=work,heat_into_address=heat,memory_energy_change=memory_increment,
            energy_residual=abs(work-heat-memory_increment),probability_residual=abs(sum(states.values())-1)))
    return rows


def run():
    rows=[r for beta in (2.,0.) for n in (1,2,4) for r in simulate(n,beta)]
    save(rows)
    n=4
    held=[r for r in rows if r["tape_cells"]==n and r["beta_gap"]==2.]
    plot([r["cycle"] for r in held],{"Four-cell tape":[r["tagged_difference"] for r in held],
        "Always fresh":[0.]*len(held)}, "Write / reset cycle","Conditional difference in blank excitation",
        "A finite memory returns its old herald to the reader")
    require(all(max(r["energy_residual"],r["probability_residual"],
        abs(r["predicted_difference"]-r["tagged_difference"]))<1e-12 for r in rows),"recurrence and ledgers")
    require(held[4]["tagged_difference"]>.5,"held fourth-address revisit")


if __name__=="__main__":
    run()
