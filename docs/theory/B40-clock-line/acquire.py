"""Calibration instrument: read only three-contact replica tables, then release one energy histogram."""
import csv
import numpy as np
from bench import line_forward
from common import write_csv
def main():
    by={}
    for row in csv.DictReader(open('replica-words.csv')):
        word=tuple(1 if x=='0' else -1 for x in row['word'])
        assert len(word)==3
        E=line_forward(word)[1]
        by.setdefault(row['route'],[]).append((E,float(row['probability'])))
    out=[]
    for i,(route,vals) in enumerate(sorted(by.items())):
        distinct=sorted({round(e,13) for e,p in vals});assert len(distinct)==2
        prob=sum(p for e,p in vals if abs(e-distinct[0])<1e-12)
        m=32768
        n=np.random.Generator(np.random.PCG64(400188+i)).binomial(m,prob)
        out.append(dict(route=route,trials=m,low_count=n,high_count=m-n,low_energy=distinct[0],high_energy=distinct[1]))
    write_csv('short-electrical.csv',out)
if __name__=='__main__':main()
