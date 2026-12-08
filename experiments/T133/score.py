"""Registered scores including each conditional bin and both instrument denominators."""
from collections import defaultdict
from shared import *
def idx(rows):return {(r['world'],r['route'],r['detector'],int(r['bin'])):r for r in rows}
def add(rows):
    return {k:sum(float(r[k]) for r in rows) for k in COL}
def main():
    actual=idx(load('raw-outputs.csv'));pred=idx(load('forecast.csv.gz'))
    audit=[];summary=[];disk=[];ledgers=[];rod=[];matched=[]
    id=Path('id.txt').read_text().strip();worlds,models=setup(id)
    for w,model,route,d in itertools.product(worlds,models,ROUTES,('encounter','independent')):
        ref=[actual[w,route,d,t] for t in range(1,N+1)]
        fore=[pred[model,route,d,t] for t in range(1,N+1)]
        ro,fo=add(ref),add(fore)
        assert abs(sum(ro[c] for c in COL[:4])-1)<2e-9
        passlist=[];alls=[]
        for t,r,s in zip(range(N+1),[ro]+ref,[fo]+fore):
            h=float(r['home']);hp=float(s['home']);use=h>=MASS_MIN
            a=opening(r,h) if use else {}
            b=opening(s,hp) if hp>0 else {}
            for key in ('a','b','e'):
                err=(abs(a[key]-b[key]) if hp>0 else 2.) if use else ''
                if use and t:passlist.append(err)
                if use:alls.append(err)
                audit.append(dict(world=w,model=model,route=route,detector=d,bin=t,observable=key,eligible=int(use),home=h,pred_home=hp,err=err))
            if use and model==models[0]:
                dev=abs(a['b']-a['a']**2) - (1-abs(a['a'])**2)
                disk.append(dict(world=w,route=route,detector=d,bin=t,home=h,disk_excess=dev,exchange_gap=abs(a['e']-a['a']),path_mismatch=2-2*a['h'].real))
        yerr=max(abs(ro[c]-fo[c]) for c in COL[:4])
        summary.append(dict(world=w,model=model,route=route,detector=d,eligible=len(passlist),failed=sum(x>=TOL for x in passlist),max_bin=max(passlist),max_pooled=max(alls[:3]),yield_error=yerr,home=ro['home'],bypass=ro['bypass'],blank=ro['blank'],timeout=ro['timeout'],missed_return=ro['missed_returns']))
        for k in ['released','absorbed','kinetic_delta','replenish','cycle_work','reset_heat','external_drive','progress','arms','missed_returns','missed_launches','strong','lifted']:
            ledgers.append(dict(world=w,model=model,route=route,detector=d,field=k,observed=ro[k],predicted=fo[k],error=abs(ro[k]-fo[k])))
        rod.append(dict(world=w,model=model,route=route,detector=d,latch_probability=ro['lifted'],mean_placements=ro['rod_mass'],predicted=fo['rod_mass'],error=abs(ro['rod_mass']-fo['rod_mass']),double_gauge=2*ro['rod_mass']))
    for w,route in itertools.product(worlds,ROUTES):
        a=[actual[w,route,'encounter',t] for t in range(1,N+1)]
        b=[actual[w,route,'independent',t] for t in range(1,N+1)]
        aa,bb=add(a),add(b)
        diff=max(abs(float(r['reads'])-float(s['reads'])) for r,s in zip(a,b))
        assert diff<2e-10
        pa,pb=opening(aa,aa['home']),opening(bb,bb['home'])
        matched.append(dict(world=w,route=route,max_trigger_marginal_difference=diff,home_contrast=aa['home']-bb['home'],bypass_contrast=aa['bypass']-bb['bypass'],blank_contrast=aa['blank']-bb['blank'],missed_contrast=aa['missed_returns']-bb['missed_returns'],**{k+'_pooled_contrast':abs(pa[k]-pb[k]) for k in ('a','b','e')}))
    dump('scores.csv',summary);dump('bin-scores.csv.gz',audit);dump('moment-tests.csv',disk)
    if id in ('T134','G196'):dump('trigger-contrasts.csv',matched)
    if id=='G196':dump('ledger.csv',ledgers)
    if id=='G197':dump('range.csv',rod)
    if id=='T132':
        plot=[(r['route']+' '+r['detector']+' / '+r['model'],r['max_bin']) for r in summary]
        unit='Worst absolute complex error'
    elif id=='T133':
        plot=[(r['world']+' '+r['route']+' '+r['detector'],max(x['disk_excess'] for x in disk if x['world']==r['world'] and x['route']==r['route'] and x['detector']==r['detector'])) for r in summary if r['model']=='finite']
        unit='Largest signed moment-disk excess'
    elif id=='T134':
        plot=[(r['world']+' '+r['route'],r['home_contrast']) for r in matched];unit='Encounter minus independent home probability'
    elif id=='G196':
        plot=[(r['world']+' '+r['route']+' '+r['detector'],r['observed']) for r in ledgers if r['model']=='finite' and r['field']=='cycle_work'];unit='Detector cycle work per launch (pointer gap)'
    else:
        plot=[(r['world']+' '+r['route']+' '+r['detector'],r['mean_placements']) for r in rod if r['model']=='plain'];unit='Mean reversible bond placements at stop'
    from xml.sax.saxutils import escape
    width,height=730,82+len(plot)*28;mx=max(.0001,max(abs(y) for _,y in plot));st=[]
    st.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" fill="white"/><g font-family="sans-serif" fill="#1a2a34"><text x="14" y="26" font-size="18">{id} · {escape(unit)}</text>')
    for j,(tag,value) in enumerate(plot):
        y=53+j*28
        st.append(f'<text x="15" y="{y}" font-size="13">{escape(tag)}</text><rect x="337" y="{y-12}" width="{abs(value)/mx*230:.4f}" height="14" fill="#287c84"/><text x="580" y="{y}" font-size="13">{value:.7f}</text>')
    st.append('</g></svg>')
    Path('figure.svg').write_text('\n'.join(st)+'\n')
if __name__=='__main__':main()
