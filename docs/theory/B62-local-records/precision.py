from run import source,read,write
from short import calibration
out=[]
for link in ('A','B'):
    pilot=read('pilots.csv')
    store=[r for r in pilot if r['species']=='stored' and r['link']==link]
    heat=[r for r in pilot if r['species']=='heat' and r['link']==link]
    rho=float(store[-1]['receiver_stamp'])-float(store[0]['receiver_stamp'])
    measured_d=float(heat[0]['receiver_stamp'])-float(store[0]['receiver_stamp'])
    quantum=1/32768
    extremes=[(measured_d+dq)/(rho+dr) for dq in (-quantum,quantum) for dr in (-quantum,quantum)]
    central=calibration(link,'paired')
    err=max(abs(x-central) for x in extremes)
    rows=source('')
    for k,outcome,w,events,mirror in rows:
        sw=sum(abs(v) for _,s,v in events if s=='stored')
        sh=sum(abs(v) for _,s,v in events if s=='heat')
        et=.5/4096
        wt=sw*et
        ht=sh*(et+err)
        out.append(dict(link=link,layout=k[0],world=k[1],material=k[2],launch_id=k[3],outcome=outcome,weight=w,pilot_bound_turn=err,
                        rotor_error_bound=2.7*wt+1.9*ht,spin_vector_error_bound=1.7*wt+2.3*ht,
                        atom_error_bound=2.4*(.70*wt+1.35*ht)+.8*4*.5/25000))
write('timestamp-bounds.csv',out)
