import numpy as np
from common import CASES,TRIALS,read,write
from device import specimen
def mfpt(p,a,b):
    keep=np.arange(len(p))!=b
    return np.linalg.solve((np.eye(len(p))-p)[keep][:,keep],np.ones(sum(keep)))[list(np.where(keep)[0]).index(a)]
def evaluate(case,seed):
    b,e,p=specimen(case);n=len(p);inc=np.zeros((len(e),n))
    for k,(i,j) in enumerate(e):inc[k,i]=1;inc[k,j]=-1
    w=np.ones(len(e));stiff=w.copy()
    if case=='soft_chord':stiff[-1]=.25
    load=np.zeros(n);load[0]=1;load[b]=-1
    L=inc.T@(1.7*w[:,None]*inc)
    v=np.r_[0,np.linalg.solve(L[1:,1:],load[1:])]
    assert np.max(abs(L@v-load))<1e-12
    K=inc.T@(2.5*stiff[:,None]*inc)
    vals,vec=np.linalg.eigh(K[1:,1:]);modes=vec[b-1]*np.sqrt(.7/vals)
    variance=float(modes@modes)
    sample=np.random.default_rng(seed).standard_normal((TRIALS,n-1))@modes
    hit=mfpt(p,0,b)+mfpt(p,b,0)
    order=np.roll(np.arange(n),1)
    assert abs(hit-mfpt(p[order][:,order],int(np.where(order==0)[0][0]),int(np.where(order==b)[0][0]))-mfpt(p[order][:,order],int(np.where(order==b)[0][0]),int(np.where(order==0)[0][0])))<1e-10
    return dict(case=case,commute=float(hit),voltage=float(v[0]-v[b]),thermal=variance,sample_variance=float(sample.var(ddof=1)),sample_se=variance*np.sqrt(2/(TRIALS-1)),balance=float(np.max(abs(L@v-load))))
def main():
    obs=[evaluate(c,476200+i) for i,c in enumerate(CASES)]
    pred=read('predictions.csv');scores=[]
    for o,r in zip(obs,pred,strict=True):
        assert o['case']==r['case']
        for key,prd in [('commute','commute_pred'),('voltage','V_pred'),('thermal','var_pred'),('thermal','rod_var')]:
            value=float(r[prd]);truth=o[key];rel=abs(value/truth-1)
            scores.append(dict(case=o['case'],instrument=key,forecast=prd,predicted=value,measured=truth,relative_error=rel,passed=int(rel<.01)))
    write('observations.csv',obs);write('scores.csv',scores)
if __name__=='__main__':main()
