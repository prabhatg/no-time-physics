"""Held inputs enter only this program. No prediction input or forecast numbers read."""
from pathlib import Path
import numpy as np
from io45 import load,table,make_row,word,decode
from microscopic import population,equilibrium_states,internal
from instruments import apparatus_rod,apparatus_clocks,apparatus_echo

def main():
    exp=Path('id.txt').read_text().strip();plan=load('design.json')
    ans=[];raw=[]
    for case in plan['cases']:
        alias=case['name'];K=case['bath_cells'];s0=decode(case['initial'])
        def record(world,tag,z):ans.append(make_row(alias,world,'observed',tag,z))
        if exp=='T138':
            from arrivals import actual_arrival
            b=actual_arrival(case)
            for k,(h,a,r,x) in enumerate(b):
                for tag,z in [('home',h),('rotor_mass',a),('spin_mass',r),('exchange_mass',x)]:
                    record('standard',f'{tag}@{k+1}',z)
                raw.append(dict(case=alias,attempt=k+1,home=h.real,rotor_x=a.real,rotor_y=a.imag,spin_x=r.real,spin_y=r.imag,exchange_x=x.real,exchange_y=x.imag))
            record('standard','timeout',1-sum(b[:,0]))
            continue
        if exp=='G201':
            pop,res=equilibrium_states(case)
            for world in plan['worlds']:
                ar=[];loaded=[];ws=[]
                for s,p in pop.items():
                    L=apparatus_rod(s,world,0.);Lf=apparatus_rod(s,world,plan['forces'][1])
                    ar.append(L);loaded.append(Lf);ws.append(p)
                    raw.append(dict(case=alias,world=world,state=word(s),probability=p,pairs=internal(s),
                                    triples=sum(a*b*c for a,b,c in zip(s,s[1:],s[2:])),left_rod_mark=0.,
                                    right_rod_mark=L,loaded_right=Lf,stationarity_residual=res))
                mu=np.average(ar,weights=ws);ml=np.average(loaded,weights=ws)
                for key,val in [('mean_span',mu),('span_variance',np.average((np.asarray(ar)-mu)**2,weights=ws)),
                                ('loaded_span',ml),('compliance',(ml-mu)/plan['forces'][1])]:record(world,key,val)
            continue
        p,blocked,occ,audit=population(case)
        if exp=='G202':
            for ct,u,bl in audit:
                row=dict(case=alias,attempt=ct,mean_bath=u,full_empty_block_mass=bl)
                for i in range(5):row['terminal_probability_U'+str(i)]=occ.get(i,0.) if ct==case['attempts'] else ''
                raw.append(row)
            mean=sum(k*v for k,v in occ.items())
            for key,v in [('bath_heat',mean-case['initial_bath']),('charged_cell_read',mean/K),
                          ('heat_variance',sum(v*(k-mean)**2 for k,v in occ.items())),('capacity_blocked',blocked)]:record('standard',key,v)
        elif exp=='T137':
            sums=np.zeros(3,complex)
            for s,w in p.items():
                a,b,z=apparatus_clocks(s);sums+=w*np.array([a,b,z])
                raw.append(dict(case=alias,word=word(s),probability=w,first_zero=np.pi/(2*a),acoustic=a,spin_gap=b,spin_x=z.real,spin_y=z.imag))
            for key,v in zip(('acoustic_omega','exchange_gap','spin_at_first_zero'),sums):record('standard',key,v)
        else:
            for world in plan['worlds']:
                vals=np.zeros(3)
                for s,prob in p.items():
                    t,a=apparatus_echo(s);L=apparatus_rod(s,world,0.);vals+=prob*np.array([t,a,L])
                    raw.append(dict(case=alias,world=world,word=word(s),probability=prob,first_remote_return=t,wall_amplitude=a,independent_rod=L))
                for key,v in zip(('wall_return','wall_amplitude','direct_span'),vals):record(world,key,v)
    table('observations.csv',ans);table('raw.csv',raw)
if __name__=='__main__':main()
