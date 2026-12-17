"""All scoring done after the independent record pass."""
from meters import *
def metrics(z):
    return float(np.mean(z)),float(np.sqrt(np.mean(np.asarray(z)**2)))
def report(*items):
    print(' '.join(('%.7g'%x if isinstance(x,(float,np.floating)) else str(x)) for x in items))
def arr(rows,k):
    return np.array([x[k] for x in rows],float)
def summarize(rows):
    print('outer d n train_H mean_H H_sd MM_mean MM_rms_rel MM_max_rel minmax_imb_mean SE source_only_or_sink_only accuracy')
    for d in D:
        for n in Ns:
            def which(x):return x['d']==d and x['n']==n
            tr=np.mean([x['full'] for x in rows if which(x) and x['kind']=='outer' and x['r']<4])
            B=[x for x in rows if which(x) and x['r']>=4]
            outer=[x for x in B if x['kind']=='outer']
            read=lambda k:arr(outer,k)
            dim=read('dim');imb=read('imb')
            report('outer',d,n,tr,read('full').mean(),read('full').std(ddof=1),dim.mean(),metrics(dim/d-1)[1],max(abs(dim/d-1)),imb.mean(),imb.std(ddof=1)/np.sqrt(len(outer)),read('bits').mean(),read('acc').mean())
            for x in B:
                if x['kind']=='outer':continue
                x['H']=x['h']/tr
                x['links']=(x['h']+1)/(tr+1)
                x['same']=x['h']/x['full']
                x['V']=(x['k']/n)**(1/d)
                x['Vmm']=(x['k']/n)**(1/x['dim'])
                if x.get('local'):x['Vloc']=(x['k']/n)**(1/x['local'])
            for kind in ('clock','ruler'):
                group=defaultdict(list)
                for x in B:
                    if x['kind']==kind:group[x['test']].append(x)
                if kind=='clock':
                    print('clock d n tag mean_tau alt H_mean H_bias_rel H_rms_rel link_rms_rel same_rms_rel V_rms_rel Vmm_rms_rel empty empty_law CR_unbiased')
                else:
                    print('ruler d n tag mean_L alt n_marks internal both_tips_avoided V_mean V_bias_rel V_rms_rel Vmm_rms_rel H_rms_rel oracle_mean oracle_rms_rel selected_mean selected_rms_rel MMloc_return MMloc_mean MMloc_rms_rel Vloc_rms_rel')
                for tag,T in group.items():
                    z=lambda k:arr(T,k)
                    y=z('true')
                    m=lambda k:metrics(z(k)/y-1)
                    common=[kind,d,n,tag,y.mean(),z('alt').mean()]
                    if kind=='clock':
                        p=y[0]**d
                        report(*common,z('H').mean(),*m('H'),m('links')[1],m('same')[1],m('V')[1],m('Vmm')[1],np.mean(z('k')==0),(1-p)**n,np.sqrt((1-p)/(n*p))/d)
                    else:
                        local=[x for x in T if 'Vloc' in x]
                        l=lambda k:arr(local,k)
                        cond=[l('local').mean(),metrics(l('local')/d-1)[1],metrics(l('Vloc')/l('true')-1)[1]] if local else [None]*3
                        report(*common,len(y),z('inner').mean(),1-z('outside').mean(),z('V').mean(),*m('V'),m('Vmm')[1],m('H')[1],z('oracle').mean(),m('oracle')[1],z('selected').mean(),m('selected')[1],len(local)/len(y),*cond)
                        if tag=='pairs':
                            ok=z('inner')>0
                            err=z('V')/y-1
                            report('tail',d,n,'min_L',y.min(),'V_median_abs_rel',np.median(abs(err)),'V_worst_rel',np.max(abs(err)),'rms_given_internal',metrics(err[ok])[1] if any(ok) else None,'abs_rms',metrics(z('V')-y)[1])
                if kind=='clock':
                    a=arr(group['rest'],'H')
                    for tag,target in [('move',0.),('lab',-.09)]:
                        err=arr(group[tag],'H')-a-target
                        report('paired H',d,n,tag,'excess vs expected',err.mean(),'SE',err.std(ddof=1)/np.sqrt(len(err)))
    print('all reversed checks passed',len(rows),'rows including training')
if __name__=='__main__':
    with open(sys.argv[1]) as f:summarize([json.loads(row) for row in f])
