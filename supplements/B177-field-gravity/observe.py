"""Import the actual G507 meter outputs, solve the unsquared junction, and evolve the shell."""
import csv
import hashlib
import json
import math
from pathlib import Path
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def save(name,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with Path(name).open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(rows)

def shell(m,r,v,gate,D,coarse=False):
    # Solve the signed junction directly (flat interior and ordinary exterior).
    speed=-v
    def jump(M):
        return math.hypot(1,speed)-math.sqrt(1+speed**2-2*M/r)-m/r
    M=brentq(jump,0.,.499999*r,xtol=1e-14)
    def rhs(t,y):
        radius,w,tau,ts=y
        gamma=math.hypot(1,w)
        f=1-2*M/radius
        return w/gamma,-m/(2*radius**2),1/gamma,math.sqrt(w*w+f)/(gamma*f)
    sol=solve_ivp(rhs,(0.,gate),[r,speed,0.,0.],method='RK45' if coarse else 'DOP853',rtol=(2e-7 if coarse else 3e-13),atol=(1e-9 if coarse else 1e-14),max_step=gate/(5 if coarse else 18))
    if not sol.success:raise RuntimeError(sol.message)
    end,w,tau,ts=sol.y[:,-1]
    assert 2*M<end and D>r
    # Integrate ingoing difference of outgoing null flights; independent of analytic log expression.
    light=solve_ivp(lambda q,s:[1/(1-2*M/q)],(end,r),[0.],rtol=(2e-7 if coarse else 3e-13),atol=(1e-9 if coarse else 1e-14),max_step=(r-end)/12)
    if not light.success:raise RuntimeError(light.message)
    receiver=(ts+light.y[0,-1])*math.sqrt(1-2*M/D)
    last=math.hypot(1,w)-math.sqrt(w*w+1-2*M/end)-m/end
    return dict(mass=M,shell_clock=tau,receiver_clock=receiver,circumference=2*math.pi*end),max(abs(jump(M)),abs(last))

def main():
    for h in json.loads(Path('upstream.json').read_text()):
        assert hashlib.sha256(Path(h['local']).read_bytes()).hexdigest()==h['sha256']
    with Path('upstream/G507/scores.csv').open() as f: status={r['label']:r['status'] for r in csv.DictReader(f)}
    meter={r['label']:r['apparatus'] for r in json.loads(Path('upstream/G507/instrument.json').read_text())}
    conf=json.loads(Path('cases.json').read_text())
    with Path('forecasts.csv').open() as f: forecasts={(s['case'],s['sensor']):s for s in csv.DictReader(f)}
    out=[];branches=[];curve=[]
    for fixture in conf['cases']:
        c={**conf['common'],**fixture};name=c['label'];source=c['source'];st=status[source]
        if st!='returned':
            out.extend(dict(case=name,source=source,status=st,sensor=k) for k in conf['tolerances'])
            branches.append(dict(case=name,source=source,status=st,branch='unobserved',weight=1.,issued_configuration=1))
            continue
        p=meter[source]['right_charge'];meanE=meter[source]['electric_energy_change']
        g=c['added_rest_mass_standard']/c['calorimeter_standard']*c.get('duty',1.);m0=c['base_rest_mass']
        # The left field energy change is exactly zero by the registered link basis.
        # A probability-zero right branch has no observed conditional energy.
        Eb=meanE/p if p else None
        fine={k:0. for k in conf['tolerances']};coarse=dict(fine)
        var=0.; weights=[]
        for label,weight,E in [('left',1-p,0.),('right',p,Eb)]:
            weights.append(weight)
            row=dict(case=name,source=source,status=st,branch=label,weight=weight,issued_configuration=int(label=='left'))
            if weight:
                m=m0+g*E
                args=(m,c['radius'],c['inward_proper_speed'],c['interior_clock_gate'],c['detector_radius'])
                reads,res=shell(*args);lo,_=shell(*args,coarse=True)
                for k in fine:fine[k]+=weight*reads[k];coarse[k]+=weight*lo[k]
                var+=weight*(g*(E-meanE))**2
                row.update(link_energy_change=E,shell_rest_mass=m,shell_rest_increment=g*E,
                           kinetic_plus_rest_increment=math.hypot(1,c['inward_proper_speed'])*g*E,
                           binding_increment=-(m*m-m0*m0)/(2*c['radius']),max_junction_residual=res,**reads)
            branches.append(row)
        assert abs(sum(weights)-1)<1e-14
        for k in fine:
            fr=forecasts[(name,k)];obs=fine[k];diff=float(fr['candidate'])-obs
            out.append(dict(case=name,source=source,status=st,sensor=k,observed=obs,candidate=float(fr['candidate']),candidate_residual=diff,mean_rival=float(fr['mean_rival']),mean_rival_residual=float(fr['mean_rival'])-obs,reference_scale_rival=float(fr['reference_scale_rival']),reference_scale_residual=float(fr['reference_scale_rival'])-obs,coarse_minus_fine=coarse[k]-obs,branch_minus_mean_identity=(-var/(2*c['radius']) if k=='mass' else '')))
        curve.append((name,fine['mass']-float(forecasts[(name,'mass')]['mean_rival']),fine['receiver_clock']-float(forecasts[(name,'receiver_clock')]['mean_rival'])))
    save('scores.csv',out);save('branch-ledger.csv',branches)
    summary={}
    for k,tol in conf['tolerances'].items():
        rr=[z for z in out if z['status']=='returned' and z['sensor']==k]
        summary[k]=dict(number=len(rr),candidate_max_abs=max(abs(u['candidate_residual']) for u in rr),mean_rival_max_abs=max(abs(u['mean_rival_residual']) for u in rr),clock_scale_rival_max_abs=max(abs(u['reference_scale_residual']) for u in rr),
                        mean_rival_failures=int(sum(abs(u['mean_rival_residual'])>tol for u in rr)),candidate_failures=int(sum(abs(u['candidate_residual'])>tol for u in rr)),max_refinement=max(abs(u['coarse_minus_fine']) for u in rr))
    Path('summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    # Independent panels use distinct units and scales; preserve signed table values.
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="355" viewBox="0 0 800 355"><title>Nonlinear shell response after two-outcome energy preparation</title><rect width="800" height="355" fill="white"/><g font-family="sans-serif" font-size="12">']
    for j,(idx,title) in enumerate([(1,'Exterior mass difference (geometric mass)'),(2,'Receiver-clock interval difference (proper time)')]):
        x0=198+j*297
        parts.append(f'<text x="{x0-48}" y="26">{title}</text>')
        peak=max(abs(row[idx]) for row in curve)
        for i,row in enumerate(curve):
            y=55+i*31;v=row[idx];w=104*v/peak
            if j==0:parts.append(f'<text x="8" y="{y+4}">{row[0]}</text>')
            parts.append(f'<line x1="{x0}" y1="{y}" x2="{x0+w:.2f}" y2="{y}" stroke="#276e9d" stroke-width="4"/><text x="{x0+110}" y="{y+4}">{v:+.5g}</text>')
        parts.append(f'<line x1="{x0}" y1="40" x2="{x0}" y2="284" stroke="#555"/>')
    parts.append('<text x="8" y="322">Branch-averaged reading minus reading of the single shell prepared at the average rest mass.</text></g></svg>')
    Path('figure.svg').write_text('\n'.join(parts)+'\n')
if __name__=='__main__':main()
