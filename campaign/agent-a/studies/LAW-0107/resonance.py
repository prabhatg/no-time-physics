from mechanics import *
def find(q,out,logrows):
    outer=Surface(False,.8,q).solve()
    target=outer.last[2]+2*light(a,b,m0-q)
    def slip(x):
        try:
            z=Surface(True,x,q).solve()
        except ValueError:
            logrows.writerow([q,x,'no_turn','',''])
            raise
        d=z.last[2]-target
        logrows.writerow([q,x,z.r,z.dec,d])
        return d
    hi=.95
    assert slip(hi)<0
    lo=.105
    for k in range(38):
        x=lo if k==0 else (lo+hi)/2
        try:d=slip(x)
        except ValueError:
            lo=x;continue
        if d<0:
            if k==0:break
            hi=x
        else:
            root=brentq(slip,x,hi,xtol=2e-14)
            i,o,dt,wi,wo,C,T,n,err=cycle(q,root,.8)
            C-=wi*i.factor;T-=wo*o.factor
            coarse=cycle(q,root,.8,False)[2]
            status='ok' if i.r>2 and max(i.dec,o.dec)<=1 else 'out_of_domain'
            print(q,root,dt,coarse,i.r,err,C-N0*T,status,flush=True)
            for e in [.02,.034]:
                phase=e*(C-N0*T)
                K=round(pi/abs(phase))
                out.writerow([q,status,root,i.r,o.r,i.dec,o.dec,dt,coarse,err,slip(root-.0001),slip(root+.0001),C,T,e,phase,K,abs(np.sin(K*phase/2))*.5])
            return
    print('no bracket',q)
with open('tuned.csv','w') as fp,open('brackets.csv','w') as trace:
    out=writer(fp,'q status ci a b bound_i bound_o mismatch coarse reset minus plus C T e phase repeats negativity')
    guide=writer(trace,'q ci radius bound mismatch')
    for q in [.05,.10,.15]:find(q,out,guide)
