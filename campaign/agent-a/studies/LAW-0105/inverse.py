"""Infer the generator weights from energy changes only, with a reserved phase."""
from evolution import setup,states
import csv,numpy as np
def infer(data):
    return np.r_[1.,np.linalg.lstsq(data[:,1:],-data[:,0],rcond=None)[0]]
def simulate(w):
    H,b=mk(w)
    data=[]
    for re,im in states(a,H,b,np.linspace(0,5,21),0):
        row=[]
        for sign in [1,-1]:
            z=(re[:,:16]-sign*im[:,16:])+1j*(im[:,:16]+sign*re[:,16:])
            row.append([np.vdot(z,h(z)).real for h in cells])
        data.append(row)
    return np.array(data)
x=np.linspace(0,1,5)
s=11/13
templates=np.array([np.ones(5),1+.1*x,(3*s-np.cos(np.arccos(s)*x))/(3*s-1)])
rng=np.random.default_rng(5105)
a,mk,*_=setup(2,1)
cells=[mk(row)[0] for row in np.eye(5)]
with open('blind.csv','w') as raw,open('inferred.csv','w') as out:
    reader=csv.writer(raw,lineterminator='\n');score=csv.writer(out,lineterminator='\n')
    reader.writerow('history,index,sign,e0,e1,e2,e3,e4'.split(','))
    score.writerow('history,noise,median_max_error,p95_max_error,correct,negative_count'.split(','))
    for h,w in enumerate(templates):
        data=simulate(w)
        for i,pair in enumerate(data):
            for j,row in enumerate(pair):reader.writerow([h,i,1-2*j,*row])
        D=data[1:]-data[0]
        train,test=D[:,0],D[:,1]
        fit=infer(train)
        e=np.delete(train,2,axis=1);f=np.delete(test,2,axis=1)
        print('history,singular,fit,max error,heldout,missing center',h,np.linalg.svd(train[:,1:],compute_uv=False),fit,
              max(abs(w-fit)),max(abs(test@fit)),max(abs(f@infer(e))),flush=True)
        for noise in [1e-7,1e-5,1e-3]:
            fits=np.array([infer(T) for T in train+noise*rng.normal(size=(4000,20,5))])
            err=abs(fits-w).max(1)
            label=np.argmin(((fits[:,None,:]-templates[None,:,:])**2).sum(2),axis=1)
            score.writerow([h,noise,np.median(err),np.quantile(err,.95),np.sum(label==h),(fits.min(1)<0).sum()])
