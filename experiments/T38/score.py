"""One time-independent joint step on a clock and a circulating four-cell finite tape."""
from scipy.linalg import expm
from util import *
def main():
    a=args(); ref=load(a.forecast/'forecast.csv'); checks=[]; rows=[]
    bath_ref=load(a.forecast/'bath_calibration.csv')
    # Factor order is clock then four tape cells, with cell 0 the contacted site.
    h=np.zeros((4,4));h[1,2]=h[2,1]=1
    exchange=expm(-1j*np.arctan2(3,4)*h)
    free=np.diag([1,np.exp(-1j*np.arctan2(4,3))])
    perm=np.zeros((32,32))
    for i in range(32):
        bits=f'{i:05b}'
        perm[int(bits[0]+bits[2:]+bits[1],2),i]=1.
    step=perm@np.kron(exchange,np.eye(8))@np.kron(free,np.eye(16))
    bath_exc=np.array([(i%16).bit_count() for i in range(32)])
    for name,p in (('cold',.2),('warm',.4),('inverted',.8)):
        inferred=next(r for r in bath_ref if r['bath']==name)
        bath=np.array([1.])
        for _ in range(4):bath=np.kron(bath,np.array([1-p,p]))
        one=[]
        for prep,ket in [('ground',[1.,0.]),('excited',[0.,1.]),('plus',np.ones(2)/np.sqrt(2))]:
            rho=np.kron(np.outer(ket,ket),np.diag(bath)).astype(complex)
            e0=(ket[1])**2+4*p
            for n in range(9):
                f=next(r for r in ref if (r['bath'],r['prep'],int(r['n']))==(name,prep,n))
                clock=np.trace(rho.reshape(2,16,2,16),axis1=1,axis2=3)
                pc=clock[1,1].real; z=clock[1,0]
                E=bath_exc@np.diag(rho).real
                row=dict(bath=name,prep=prep,n=n,p_clock=pc,X=2*z.real,Q=-2*z.imag,contrast=2*abs(z),
                         S_clock=entropy(np.linalg.eigvalsh(clock)),bath_E=E,total_E=E+pc)
                rows.append(row);sc=f'{name}/{prep}/{n}'
                check(checks,sc,'thermal_ensemble_forecast',max(abs(row[k]-float(f[k])) for k in
                      ('p_clock','X','Q','contrast','S_clock','bath_E','total_E')),'<',1e-10)
                check(checks,sc,'conserved_bare_energy',abs(E+pc-e0),'<',1e-10)
                check(checks,sc,'density_trace',abs(rho.trace()-1),'<',1e-10)
                if n<=4:
                    check(checks,sc,'fresh_cell_rule',max(abs(row[k]-float(f['fresh_'+suffix])) for k,suffix in
                          (('X','X'),('Q','Q'),('p_clock','p'))),'<',1e-10)
                if n==1 and prep in ('ground','excited'):one.append(pc if prep=='ground' else 1-pc)
                rho=step@rho@step.conj().T
        check(checks,name,'detailed_balance',abs(one[0]/one[1]-p/(1-p)),'<',1e-10)
        check(checks,name,'thermometer_recovery',abs(one[0]/sum(one)-float(inferred['p'])),'<',1e-10)
    def pop(bath):return next(r['p_clock'] for r in rows if (r['bath'],r['prep'],r['n'])==(bath,'ground',4))
    check(checks,'ground/4','temperature_transfer',pop('warm')-pop('cold'),'>',.1)
    check(checks,'warm/ground/4','dephasing_miss',pop('warm'),'>',.1)
    err=[max(abs(r[k]-float(f['fresh_'+t])) for k,t in (('p_clock','p'),('X','X'),('Q','Q')))
         for r,f in zip(rows,ref) if r['n']>4]
    check(checks,'revisit','eternal_refresh_fails',max(err),'>',.02)
    save(a.out/'observed.csv',rows);done(a.out,checks)
    plt=plot();fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.4),layout='constrained')
    for name in ('cold','warm','inverted'):
        w=[r for r in rows if r['bath']==name and r['prep']=='ground']
        ax.plot([r['n'] for r in w],[r['p_clock'] for r in w],'o-',label=name)
    w=[r for r in rows if r['bath']=='warm' and r['prep']=='plus']
    f=[r for r in ref if r['bath']=='warm' and r['prep']=='plus']
    bx.plot(range(9),[r['Q'] for r in w],'o-',label='circulating bath')
    bx.plot(range(9),[float(r['fresh_Q']) for r in f],'--',label='fresh cells')
    for axis,y in [(ax,'Clock excited probability'),(bx,'Signed clock reading')]:
        axis.set(xlabel='Contacts',ylabel=y);axis.legend(frameon=False,fontsize=8)
    figure(fig,a.out)
if __name__=='__main__':main()
