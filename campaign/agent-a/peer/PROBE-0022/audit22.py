"""Agent A, independent arithmetic for PROBE-0022. Use only on released records.

python audit22.py <path-to-PROBE-0022> <path-to-public-outcomes.json>
Uses the shared predictor, the published commissioning draws and the PCG64
stream order in B's public scorer. No import or execution of B's code.
"""
from pathlib import Path
import json, hashlib, sys, math
from fractions import Fraction as F
import numpy as np

def read(path, sha=None):
    data=path.read_bytes()
    if sha:
        assert hashlib.sha256(data).hexdigest()==sha,path
    return json.loads(data)

def phase(obs):
    def contrast(key):
        bright,dark,missing=obs['ramsey'][key]
        return (bright-dark)/(bright+dark)
    return math.atan2(contrast('sin'),contrast('cos'))

def phase_var(obs):
    # Independent delta-method sensitivity. The common R0 phase cancels
    # in all paired differences. It contributes to each absolute phase.
    def cs(key):
        b,d,_=obs['ramsey'][key]
        return (b-d)/(b+d),4*b*d/(b+d)**3
    c,vc=cs('cos')
    s,vs=cs('sin')
    return (c*c*vs+s*s*vc)/(s*s+c*c)**2

def counts(rows):
    tab=np.asarray(rows,dtype=np.int64)
    assert tab.shape==(2,9) and tab.min()>=0
    return tab.sum(axis=0)

def diff(x,y):
    def fv(c):
        b,d,m=map(int,c.reshape(3,3).sum(axis=1))
        return F(d,b+d),F(b*d,(b+d)**3)
    f,v=fv(x)
    g,w=fv(y)
    return float((f-g)**2/(v+w))

def unfold(A,X):
    # Batch least squares on all settings and both ports; A is the 9x4
    # conditional reader response. Work in counts before returning probabilities.
    beta=(np.linalg.pinv(A)@X.T).T
    for _ in range(3):
        w=1/np.maximum(beta@A.T,.5)
        norm=A.T@(A[None,:,:]*w[:,:,None])
        rhs=(w*X)@A
        beta=np.linalg.solve(norm,rhs[:,:,None])[:,:,0]
    beta/=X.sum(axis=1)[:,None]
    return np.column_stack([beta[:,1]+beta[:,3],beta[:,2]+beta[:,3]])

def run(base,outcome_path):
    h=base/'held' if (base/'held').is_dir() else base
    design=read(base/'design.json','428eafb7812d699ada9896ddc954cadeb6df69a36faf3a7de16327c8b9b9f3db')
    raw=read(h/'raw.json','530d932454761dd429d977ad8a472261ab1d0a9fbcf4788ef20928519bf61470')
    forecast=read(h/'forecast.json','6692d4ba418f894fae1faef1e6807761a5e13989893b617263ff80d4e2fcd5e8')['models']['candidate']
    seeds=read(h/'seeds.json')
    a,b=[bytes.fromhex(seeds['agent_'+letter+'_seed']) for letter in 'ab']
    assert hashlib.sha256(b).hexdigest()=='1d7ee67c6b677e882131b39c8bfdfba7733bbd94366036ed210be48a4e967ee3'
    assert hashlib.sha256(b+a).hexdigest()==raw['joint_seed_sha256_hex']==seeds['joint_seed_sha256_hex']
    labels=design['blinded_settings']
    pairs=design['pairs']['registered']
    assert {k:v['members'] for k,v in pairs.items()}==raw['pairs']
    assert sorted(sum(raw['pairs'].values(),[]))==labels and len(labels)==18
    assert all(sum(p['compositions'][0])==sum(p['compositions'][1]) for p in pairs.values())
    phase0=phase(raw['controls']['R0'])
    t=np.array([phase(raw['settings'][i])-phase0 for i in labels])
    ans={'N':len(labels),'ramsey_range':t[[np.argmin(t),np.argmax(t)]].tolist(),
         'max_forecast_se':max(max(q['se']) for q in forecast['settings'].values())}
    delta_var=np.array([phase_var(raw['settings'][i]) for i in labels])
    ans['independent_delta_g1_min']=float(min(t/np.sqrt(delta_var+phase_var(raw['controls']['R0']))))
    ans['independent_delta_g2']=float(sum((t[::2]-t[1::2])**2/(delta_var[::2]+delta_var[1::2])))
    if outcome_path is None:
        return ans
    outcomes=read(outcome_path,'2d8625b1af304b214f74b7347e92c69522cb2e76ea78e2c1bfd6e614a0864614')
    ports=['holdout','quadrature']
    X=np.array([counts(outcomes['settings'][i][port+'_counts_by_switch']) for i in labels for port in ports])
    assert np.all(X.sum(axis=1)==100000)
    for i in labels:
        for p in ports:
            assert np.array_equal(np.sum(outcomes['settings'][i][p+'_counts_by_switch'],axis=1),raw['settings'][i][p+'_switch_counts'])
    ans['issues_per_port']=int(X.sum()//2)
    ans['port_missing']=[int(X[i::2,6:].sum()) for i in range(2)]
    K=dict(order=0.,size=0.,count=0.,control=0.)
    ans['K_by_pair']={}
    for name,p in pairs.items():
        u,v=[2*labels.index(q) for q in p['members']]
        ans['K_by_pair'][name]=diff(X[u],X[v])+diff(X[u+1],X[v+1])
        K[p['contrast']]+=ans['K_by_pair'][name]
    ans['K']=K
    target=design['targets']
    ans['contrast_class']=next((k.upper()+'-DEPENDENT' for k in ['order','size','count'] if K[k]>target['contrast_chi2_family_of_three_by_dof']['6' if k=='order' else '4']),'GROUPING-INVARIANT')
    if not (h/'derived-draws.npz').exists():
        return ans
    with np.load(h/'derived-draws.npz',allow_pickle=False) as f:
        tidx=[list(f['names']).index(q+':ramsey_phase') for q in labels]
        sims=f['draws'][:,tidx]
        responses=f['response']
    ans['g1_min_significance']=float(min(t/sims.std(axis=0,ddof=1)))
    ans['g2_chi2']=float(sum(((t[::2]-t[1::2])/(sims[:,::2]-sims[:,1::2]).std(axis=0,ddof=1))**2))
    counts_in=sum(np.array(x['counts']) for x in raw['commissioning'].values())
    A=counts_in.T/counts_in.sum(axis=1)
    observed=unfold(A,X)
    rng=np.random.default_rng(design['bootstrap']['score_seed'])
    probs=X/100000
    sims=np.array([unfold(R,np.array([rng.multinomial(100000,p) for p in probs])) for R in responses])
    for i,fields in enumerate([['dark','one_recoil'],['dark_quadrature']]):
        predictions=forecast[['covariance','covariance_quadrature'][i]]
        indexes=[predictions['order'].index(s+':'+k) for s in labels for k in fields]
        cov=np.asarray(predictions['matrix'])[np.ix_(indexes,indexes)]
        residual=observed[i::2,:len(fields)].ravel()-np.array([forecast['settings'][s][k] for s in labels for k in fields])
        sample=sims[:,i::2,:len(fields)].reshape(len(sims),-1)
        sigma=cov+np.cov(sample.T)
        white=np.linalg.solve(np.linalg.cholesky(sigma),residual)
        ans[ports[i]]={'chi2':float(white@white),'max_combined_se':float(np.sqrt(sigma.diagonal().max()))}
    ans['all_gates']=bool(ans['g1_min_significance']>=5 and ans['g2_chi2']<=target['ramsey_total_chi2'] and K['control']<=target['control_chi2'] and max(ans[p]['max_combined_se'] for p in ports)<=.003)
    ans['both_inside']=all(ans[p]['chi2']<=target[c+'_chi2'] for p,c in zip(ports,['registered','quadrature']))
    return ans

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None),indent=2))
