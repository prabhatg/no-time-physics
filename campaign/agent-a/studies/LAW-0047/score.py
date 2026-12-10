"""Fit no settings. The primary reader receives only public dials and contact counts."""
import csv
from fractions import Fraction as F

def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def save(name,data):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
        w.writeheader();w.writerows(data)
def series(data,case):
    return {w:[F(q['dial']) if q['dial']!='-' else None for q in data if q['case']==case and q['way']==w]
          for w in ('H2X','X2H')}

def prompt(A,H,X,y):
    # Untrusted settings, source tags and port diagnostics are absent.
    f,g=y['H2X'],y['X2H']
    assert (len(f),len(g))==(H,X)
    k=f[0]
    if not k or k<=1 or None in f+g or (f[-1],g[-1])!=(X,H):return 0,'-'
    for a,sequence in ((A/k,f),(A,g)):
        for i,z in enumerate(sequence,1):
            if z!=k*min(i,a)+max(0,i-a)/k:return 0,'-'
    assert F(X,H)==2*k/(1+k*k)
    return 1,A*(k-1/k)/2

def main():
    d=rows('dial')
    ref=series(d,'d3m12s0g0')
    taps=rows('pulses');rails=rows('rail');energy=rows('energy')
    forecasts={q['case']:q for q in rows('forecast')}
    result=[];checks=[]
    for r in rows('routes'):
        tag=r['case']
        A,H,X=[int(r[k]) for k in ('A','H','X')]
        y=series(d,tag)
        h,x=y['H2X'],y['X2H']
        reciprocal,pred=prompt(A,H,X,y)
        alias=int(y==ref and (A,H,X)==(36,120,72))
        echo='-'
        if A in h and x[A-1]!=None:echo=(x[A-1]-1-h.index(A))/2
        # Independent port, stage and energy records enter only after the count call.
        f,b=[next(q for q in taps if q['case']==tag and q['way']==w and q['i']=='1')
                 for w in ('H2X','X2H')]
        a=F(f['physical'])/F(f['release'])
        b=F(b['physical'])/F(b['release'])
        edges=[q for q in energy if q['case']==tag]
        ratio={6/F(q['local_hit_E']) for q in edges if q['i']=='1'}
        assert len(ratio)==1
        spans=[10*(F(q['stop'])-F(q['zero']))/(F(q['ref'])-F(q['zero'])) for q in rails if q['case']==tag]
        assert len(spans)==3 and len(set(spans))==1
        out=dict(case=tag,H=H,X=X,reach=spans[0],ratio=F(X,H),echo=echo,missing_H2X=h.count(None),
            missing_X2H=x.count(None),stored=sum(F(q['stored_E']) for q in edges),reciprocal=reciprocal,
            stamp_match=alias,port_product=a*b,port_reach=A*(b-1/a)/2,source_to_hit=ratio.pop(),
            predicted_reach_if_prompt=pred,turn_impulse=int(r['delta_P']))
        result.append(out)
        targets=forecasts.pop(tag)
        assert out.keys()==targets.keys()
        for key,z in out.items():
            if key=='case':continue
            checks.append(dict(case=tag,metric=key,predicted=targets[key],actual=z,
                               status='pass' if str(z)==targets[key] else 'FAIL'))
    assert not forecasts
    save('results',result);save('scores',checks)
    failed=[q for q in checks if q['status']=='FAIL']
    print(len(checks),'exact comparisons and',len(failed),'failures.')
    for q in failed:print(q)
    print('Reference train matches:',[r['case'] for r in result if r['stamp_match']])
if __name__=='__main__':main()
