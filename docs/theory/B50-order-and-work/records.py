"""Primary sources are read only: compare independent work, selection, energy and field tests."""
import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from scipy.optimize import brentq
from predict import save

def read(path):
    with path.open() as f:return list(csv.DictReader(f))
def z(r):return complex(float(r['real']),float(r['imag']))
def entropy(weights):return -sum(p*math.log(p) for p in weights if p>0)

def check(root,forecast,out):
    result=[]
    def compare(exp,setting,field,pred,obs,tolerance):
        err=abs(pred-obs)
        result.append(dict(experiment=exp,setting=setting,observable=field,calculated_real=complex(pred).real,
                           calculated_imag=complex(pred).imag,archived_real=complex(obs).real,
                           archived_imag=complex(obs).imag,error=err,tolerance=tolerance,passes=int(err<tolerance)))
        assert err<tolerance,(exp,setting,field,err,tolerance)
    # B48 erase/mark mixture is exactly linear for per-port masses and unnormalized numerators.
    primary=read(root/'T146'/'observations.csv')
    vals={(r['graph'],r['world'],r['variant'],r['reading']):z(r) for r in primary}
    for graph,w,var,k in vals:
        if var!='halfmark':continue
        port=k.split('_')[0]
        ns=[vals[graph,w,v,port+'_yield'].real for v in ('coherent','fullmark')]
        pair=[vals[graph,w,v,k] for v in ('coherent','fullmark')]
        guess=sum(pair)/2 if k.endswith('yield') else sum(v*n for v,n in zip(pair,ns))/sum(ns)
        compare('T146',f'{graph}/{w}',k,guess,vals[graph,w,var,k],2e-9)

    g=defaultdict(lambda:defaultdict(float))
    for r in read(root/'G208'/'fine.csv'):
        m=float(r['absolute_mass']);j=r['port'];e=float(r['final_energy'])
        v=g[r['graph'],r['world'],r['variant']];v[j+'_yield']+=m;v[j+'_electric_energy_mass']+=m*e
        if r['variant']=='electric_meter':
            w=float(r['meter_work'])
            assert abs(e-float(r['initial_energy'])-w)<1e-10
            for tag,x in [('signed_drive_work',w),('positive_drive_work',max(0,w)),('recovered_work',max(0,-w))]:v[j+'_'+tag]+=m*x
    for r in read(root/'G208'/'observations.csv'):
        key=(r['graph'],r['world'],r['variant']);k=r['reading']
        compare('G208','/'.join(key),k,g[key][k],z(r),3e-8)

    dd=root/'G211';dev=json.loads((dd/'device.json').read_text())
    for r in read(dd/'raw.csv'):
        word=[int(i) for i in r['word']];w=r['world']
        n=len(word);hot=sum(word)
        seq=''.join(map(str,word))
        def count(k):return sum(seq[i:i+k]=='1'*k for i in range(n-k+1))
        L=n+dev['alpha']*hot+dev['beta']*count(2)+dev['gamma']*count(3)+dev['delta'][w]*count(4)
        ds=[];energy=flex=0.
        for i,v in enumerate(word):
            k=dev['spring'][v];a=dev['hard'][v]+dev['trimer_hard']*(0<i<n-1 and word[i-1]*v*word[i+1])
            d=brentq(lambda s:k*s+a*s**3-.7,0,1);ds.append(d)
            energy+=k*d*d/2+a*d**4/4;flex+=1/(k+3*a*d*d)
        for name,q in [('rod_zero',L),('rod_loaded',L+sum(ds)),('work_to_load',energy),('tangent_compliance',flex)]:
            compare('G211',f"{r['case']}/{w}/{seq}/{r['bits']}",name,q,float(r[name]),6e-8)

    dd=root/'G212';cases={c['name']:c for c in json.loads((dd/'design.json').read_text())['cases']}
    records=read(dd/'raw.csv');obs={(r['case'],r['observable']):z(r) for r in read(dd/'observations.csv')}
    for case,design in cases.items():
        ticks=[r for r in records if r['case']==case and r['kind']=='tick']
        fin=[r for r in records if r['case']==case and r['kind']=='final']
        ps=defaultdict(float);pb=defaultdict(float);pu=defaultdict(float)
        for r in fin:
            mass=float(r['mass']);ps[r['word']]+=mass;pb[r['bits']]+=mass;pu[r['bits'].count('1')]+=mass
        U=sum(k*p for k,p in pu.items());sj=entropy(float(r['mass']) for r in fin)
        gains={k:sum(float(r[k]) for r in ticks) for k in ('heat','pump_in','pump_out')}
        vals=dict(joint_entropy=sj,battery_entropy=entropy(pb.values()),material_battery_information=entropy(ps.values())+entropy(pb.values())-sj,
                  final_U=U,variance_U=sum(p*(k-U)**2 for k,p in pu.items()))
        for key,q in vals.items():compare('G212',case,key,q,obs[case,key],6e-9)
        compare('G212',case,'charge-and-heat',U,design['bits'].count('1')+gains['pump_in']-gains['pump_out']+gains['heat'],6e-9)
    tabs={}
    for r in read(forecast):
        exp=r['experiment']
        if exp not in tabs:tabs[exp]={(a['layout'],a['obs']):z(a) for a in read(root/exp/'instrument.csv')}
        setting=r['layout'];obs=r['observable']
        tol={'G213':1.1e-6,'G214':2e-7,'T150':1e-8,'T151':1e-8}[exp]
        compare(exp,setting,obs,z(r),tabs[exp][setting,obs],tol)
    save(out,result)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('experiments',type=Path);p.add_argument('shell',type=Path);p.add_argument('output',type=Path)
    arg=p.parse_args();check(arg.experiments,arg.shell,arg.output)
