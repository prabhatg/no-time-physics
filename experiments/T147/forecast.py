from pathlib import Path
from tables import load,table,make_row
from ensemble import run,material
import macro
def main():
    exp=Path('id.txt').read_text().strip();d=load('design.json');rows=[]
    for case in d['cases']:
        for model in {'T147':['finite','uniform'],'T148':['finite','uniform','ideal'],'T149':['trimer','quartet'],'G211':['harmonic','trimer','quartet'],'G212':['finite','uniform']}[exp]:
            vals,_,p=run(exp,macro,case,d,model)
            if exp in ('T149','G211'):
                for w in d['worlds']:
                    v,_=material(exp,macro,p,d,w,model)
                    rows.extend(make_row(case['name'],w,model,k,x) for k,x in v.items())
            else:rows.extend(make_row(case['name'],'common',model,k,x) for k,x in vals.items())
    table('predictions.csv',rows)
if __name__=='__main__':main()
