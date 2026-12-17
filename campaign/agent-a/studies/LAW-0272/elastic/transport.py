"""Interval record bounds and independent numerical scattering witness."""
from pathlib import Path
from decimal import Decimal as D, getcontext
from flint import arb as A, ctx
ctx.prec=180
getcontext().prec=70
cuts=['.20','.25','.30','.375']

def read(tag,T,reference):
    rows=[list(map(T,row.split()[:3])) for row in
          Path(f'fine{tag}.dat').read_text().splitlines()[1:]]
    if reference:
        grid=[T(row.split()[0]) for row in Path(f'fine{reference}.dat').read_text().splitlines()[1:]]
        assert all(abs(k-g)<T('1e-6') for g,(k,a,r) in zip(grid,rows,strict=True))
        rows=[(g,a,r) for g,(k,a,r) in zip(grid,rows,strict=True)]
    z=sum(a+r for k,a,r in rows)
    assert rows[0][0]==0 and all(k>0 for k,a,r in rows[1:])
    j,y=[],[]
    for k,a,r in rows:
        e=(1+k*k).sqrt()
        j.append((e,(r if k>0 else r+a)/(z*e)))
        if k>0:
            y.append((k,a/(z*k)))
    assert all(x>0 and n>0 for x,n in j+y)
    return j,y

def energy(w):
    return sum(p*n for p,n in w)

def count(w):
    return sum(n for p,n in w)

def report(label,*vals):
    print(label,*(x.str(11) for x in vals))

def compare(i,f,T,ref):
    ji,yi=read(i,T,ref)
    jf,yf=read(f,T,ref)
    loss,gain=[],[]
    for (e,a),(g,b) in zip(ji,jf,strict=True):
        if not ref and e>1:
            assert g<e and g>prior
            loss.append((e,a))
            gain.append((g,b))
            prior=e
            continue
        prior=e
        assert a>b or b>a
        (loss if a>b else gain).append((e,abs(a-b)))
    W=2*(count(ji)-count(jf))+count(yi)-count(yf)
    if ref:
        Q=W-count(loss)
        dec=T(0)
    else:
        Q=T(0)
        dec=count(loss)-W
    incoming=Q+count(gain)
    out=Q+energy(loss)
    back=Q+energy(gain)
    assert (Q>0 or dec>0) and 2*Q<count(yi) and Q<energy(yi)
    assert out<1 and back<1
    assert abs(out-W-dec-sum((e-1)*n for e,n in loss))<T('1e-45')
    assert abs(back-out-energy(jf)+energy(ji))<T('1e-45')
    assert abs(count(yi)-2*incoming+W+2*dec-count(yf))<T('1e-45')
    if T is A:
        print(i,f,"fixed grid" if ref else "literal")
        report('Wdrop P D I Q forward reverse',W,W/2,dec,incoming,Q,out,back)
        for t in cuts:
            q=A(t)
            assert all(k<q or k>q for k,n in yi+yf)
            S=count([(k,n) for k,n in yf if k<q])-count([(k,n) for k,n in yi if k<q])
            c=q+1/(4*q)
            h=(q+1/q)/2
            assert all(e<h or e>h for e,n in loss)
            tail=sum((n for e,n in loss if e>h),A(0))
            report(t+' S noElasticForward noElasticReverse XminBothLE1 tail',
                   S,W+c*S,W+c*S+back-out,S-(1-W-back+out)/c,tail)
            if ref and i==640 and f==4800 and t in cuts[:2]:
                assert tail==0 and S>A('.65050') and W+c*S>1 and h>2
        return
    # Reversible elastic leg. Condense two spectra separately to a common
    # monoenergetic shell, then traverse the second list of collisions backwards.
    def merge(w,mu):
        lo=[(a,(mu-a)*n) for a,n in w if a<mu]
        hi=[(b,(b-mu)*n) for b,n in w if b>mu]
        steps=0
        extent=err=D(0)
        while lo and hi:
            a,n=lo.pop()
            b,m=hi.pop()
            z=min(n,m)
            if n>m: lo.append((a,n-z))
            if m>n: hi.append((b,m-z))
            u,v=mu-a,b-mu
            # A paired subpopulation has energy surplus = deficit = z.
            # Batch floor(larger gap / smaller gap) elastic events.
            while z>D('1e-61'):
                x,y=sorted((u,v))
                r=y%x
                mass=z/y
                extent+=(y//x)*mass
                steps+=1
                # For any intermediate pair p,k and p',k' in [a,b]
                # s=min(1/2,2a^2) gives strictly admissible angles.
                s=min(D('.5'),2*a*a)
                assert 0<s<4*a*a and s<1
                z=mass*r
                if u>v: u=r
                else: v=r
            err+=z
        assert err+sum(n for a,n in lo+hi)<D('1e-55')
        assert extent<=count(w)+D('1e-55')
        return extent,steps

    def move(w,v):
        assert abs(count(w)-count(v))+abs(energy(w)-energy(v))<D('1e-55')
        mu=energy(w)/count(w)
        a,n=merge(w,mu)
        b,m=merge(v,mu)
        print('elastic extent %.9f batches %d'%(a+b,n+m))
    if not ref:
        r=dec/count(loss)
        assert 0<r<1
        move(yi+[(e,(1-r)*n) for e,n in loss]+[(e/2,2*r*n) for e,n in loss],
             yf+[(e/2,2*n) for e,n in gain])
        return
    rest=count(yi)-2*Q
    left=[((energy(yi)-Q)/rest,rest)]
    move(yi,left+[(D('.5'),2*Q)])
    move(left+loss+[(D(1),Q)],yf+[(e/2,2*n) for e,n in gain])

for i,f in [(640,1600),(1600,4800),(640,4800)]:
    for ref in (None,i):
        compare(i,f,A,ref)
        compare(i,f,D,ref)
