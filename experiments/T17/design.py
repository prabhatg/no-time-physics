"""Frozen route bank, fit rule and table I/O."""
from itertools import combinations
from pathlib import Path
import csv
import hashlib
import numpy as np
from marker import FEATURES

ROOT=Path(__file__).resolve().parent
WORDS=('AB.','A.B','.AB','BA.','B.A','.BA')
TEST=((0,3),(0,5),(1,4),(2,3),(2,5),(3,5))
TRAIN_CONTROLS=((.58,1.36,.82),(.74,.91,1.48),(.93,1.57,1.13),(1.15,.66,1.32),(1.37,1.16,.61),(1.62,.83,.98))
TEST_CONTROLS=((.68,1.44,.94),(.88,1.03,1.37),(1.24,.75,1.18),(1.49,1.25,.72))
METHODS=dict(active_joint=(True,FEATURES),active_unread=(True,FEATURES[:4]),disabled_local=(False,FEATURES[:4]))


def routes(train):
    for i,j in combinations(range(6),2):
        if ((i,j) in TEST)==train:
            continue
        for k,(a,b,c) in enumerate(TRAIN_CONTROLS if train else TEST_CONTROLS,1):
            yield dict(case=f'{i}{j}-{k}',family=f'{i}{j}',setting=k,upper=WORDS[i],lower=WORDS[j],a=a,b=b,c=c)


def write(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,'.17g') if isinstance(v,(float,np.floating)) else v for k,v in row.items()})


def read(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fit(rows,columns):
    x=np.array([[r[k] for k in columns] for r in rows])
    y=np.array([r['Q_B_training'] for r in rows])
    mean=x.mean(axis=0); std=x.std(axis=0); std[std<1e-12]=1.
    z=(x-mean)/std
    coef=np.linalg.solve(z.T@z/len(z)+.01*np.eye(z.shape[1]),z.T@(y-y.mean())/len(y))
    return dict(mean=mean,std=std,coef=coef,intercept=y.mean())


def predict(row,cols,model):
    x=np.array([row[k] for k in cols])
    return float(np.clip(model['intercept']+((x-model['mean'])/model['std'])@model['coef'],-1,1))
