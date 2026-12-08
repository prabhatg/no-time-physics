import csv
from math import isclose
from pathlib import Path
import sys

def rows(p):
    with p.open(newline='') as f:return list(csv.reader(f))
def main():
    original, replay=map(Path,sys.argv[1:])
    names=['observations','joint_readouts','hidden_evaluator','schedule_checks','resources','exact_oracle',
           'angle_prediction','routed_counter','continuous_comparators','checks','calibration']
    for name in names:
        a,b=rows(original/(name+'.csv')),rows(replay/(name+'.csv'))
        assert len(a)==len(b) and a[0]==b[0],name
        for i,(old,new) in enumerate(zip(a,b)):
            assert len(old)==len(new),(name,i)
            for x,y in zip(old,new):
                if x==y:continue
                assert isclose(float(x),float(y),rel_tol=1e-11,abs_tol=1e-11),(name,i,x,y)
    print('All eleven reference tables matched.')
if __name__=='__main__':main()
