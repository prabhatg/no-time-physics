from reach import R,m,cert,D,gamma,H,s0
def check(q,hi,common):
    r=R(hi)/m;w=r*r-1
    low=(R(q)/m)**2-1
    ub=12*gamma*r*r*w*(w+R(".5"))*(-low/2).exp()*D/(4*H*s0)
    n,N=cert(q,step=100,L=m,upper=hi,spacing=600,
             scale=".81" if common else 1,seedScale=".5625" if common else 1)
    print(q,hi,n,N,ub,flush=True)
    return N is not None and N<R(".148" if common else ".107") and (q<65000 or ub<R(".620"))
if __name__=='__main__':
    for common in (False,True):
        print("common coupling stress",common)
        print("GeV_low GeV_high cells N_upper pole_upper")
        bad=[]
        for q in range(60000,90000,250):
            if not check(q,q+250,common):bad.append(q)
        print("uncovered",bad)
        assert not bad
    print("log measure hard reaches", (R(90)/60).log())
    print("log measure pole fails and hard reaches, lower bound", (R(90)/65).log())
    print("fraction of original log range with opposite outcomes, lower bound",(R(90)/65).log()/(R(90)/60).log())
