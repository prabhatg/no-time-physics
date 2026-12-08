"""Independent B53 commutes and path-reversal entropies; B54 optical endplate and clock readings."""
import argparse
import math
import json
from collections import defaultdict
from pathlib import Path
from independent import read,write

def analyze(root,out):
    result=[]
    def record(exp,case,k,p,z,tol):
        err=abs(p-z); assert err<tol,(exp,case,k,err)
        result.append(dict(experiment=exp,case=case,reading=k,reconstruction=p,observed=z,error=err,threshold=tol))
    ex=root/'G221';bonds=defaultdict(list)
    for r in read(ex/'marker-contacts.csv'):bonds[r['world'],r['route'],r['latch']].append(r)
    for (world,route,on),es in bonds.items():
        n=5 if route=='mica' else 7;k=n//2;chord=on=='1' and world!='isolated'
        # Series/parallel resistance of the two arcs plus the optional chord.
        resistance=1/(1/k+1/(n-k)+int(chord));E=n+int(chord)+1
        # Pendant edge at target H_t0 increases by 2*R_eff; H_0t unaffected.
        # Uniform cycle-with-chord is symmetric until the target pendant is attached.
        base=(n+int(chord))*resistance
        for key,p in [('rod',1 if chord else k),('out_hits',base),('back_hits',base+2*resistance)]:
            record('G221','/'.join([world,route,on]),key,p,float(es[0][key]),1e-9)
        assert len(es)==E
    ex=root/'G222';events=defaultdict(list)
    for r in read(ex/'thermal-events.csv'):events[r['world'],r['route']].append(r)
    obs={(r['world'],r['route'],r['meter']):float(r['actual']) for r in read(ex/'reset.csv')}
    for key,rs in events.items():
        marg={j:sum(float(r['mass']) for r in rs if int(r['final'])==j) for j in [0,1]}
        sigma=sum(float(r['mass'])*math.log(float(r['mass'])/(marg[int(r['final'])]*float(r['reverse']))) for r in rs)
        record('G222','/'.join(key),'entropy_production',sigma,obs[*key,'entropy_production'],3e-10)
        for r in rs:
            assert abs(float(r['work'])-float(r['heat'])-float(r['delta']))<1e-12
            assert abs(math.log(float(r['forward'])/float(r['reverse']))-float(r['heat']))<2e-10
    ex=root/'G223';design=json.loads((ex/'design.json').read_text());cases={c['name']:c for c in design['cases']}
    values={(r['case'],r['world'],r['observable']):float(r['value']) for r in read(ex/'observations.csv')}
    for r in read(ex/'raw.csv'):
        case=r['case'];w=r['world'];mu=float(r['mu_m3_s2']);c=cases[case];d=design;x=float(r['dl_m'])
        l,h=float(r['left_m']),float(r['right_m'])
        def accel(u):return mu*(c['s']-u)/math.hypot(u-c['s'],c['b'])**3
        gain=1-.5*(0 if w=='universal' else .35)
        dl=gain*(accel(h)-accel(l))/d['rod_omega']**2
        # Unexpanded weak redshift and first-order potential differ beyond binary64 precision here.
        prim=-mu*(math.asinh((h-c['s'])/c['b'])-math.asinh((l-c['s'])/c['b']))
        ref=-mu/math.hypot(l-c['s'],c['b']);res=2*(ref*(h-l)-prim)/d['c']**3
        for name,p,tol in [('extension_nm',dl*1e9,1e-7),('roundtrip_as',(2*dl/d['c']+res)*1e18,1e-4),('light_residual_1e33',res*1e33,1e-8)]:
            record('G223',case+'/'+w,name,p,values[case,w,name],tol)
    ex=root/'T161';rows=read(ex/'raw.csv')
    vals={(r['case'],r['world'],r['observable']):float(r['value']) for r in read(ex/'observations.csv')}
    for k in sorted(set((r['case'],r['world']) for r in rows)):
        source={r['source']:r for r in rows if (r['case'],r['world'])==k}
        def diff(col):return float(source['on'][col])-float(source['off'][col])
        for tag,p in [('mech_x',diff('displacement_m')/design['readout_scale']),('mech_y',-diff('v_m_s')/(design['proof_omega']*design['readout_scale'])),('optical_nrad',diff('gravity_nrad')+diff('kinematic_nrad'))]:
            record('T161','/'.join(k),tag,p,vals[*k,tag],1e-9)
    write(out,result)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();analyze(a.experiments,a.output)
