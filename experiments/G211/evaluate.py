from pathlib import Path
from tables import load,table,make_row
from ensemble import run,material
import micro
def main():
    exp=Path('id.txt').read_text().strip();d=load('design.json');obs=[];records=[]
    for case in d['cases']:
        vals,raw,p=run(exp,micro,case,d,'apparatus')
        if exp in ('T149','G211'):
            for w in d['worlds']:
                vals,raw=material(exp,micro,p,d,w,'apparatus')
                obs.extend(make_row(case['name'],w,'observed',k,v) for k,v in vals.items())
                records.extend(dict(case=case['name'],world=w,**r) for r in raw)
        else:
            obs.extend(make_row(case['name'],'common','observed',k,v) for k,v in vals.items())
            records.extend(dict(case=case['name'],world='common',**r) for r in raw)
    table('observations.csv',obs);table('raw.csv',records)
if __name__=='__main__':main()
