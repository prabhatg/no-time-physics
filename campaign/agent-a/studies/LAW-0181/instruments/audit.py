import numpy as np,z3 as z
rng=np.random.default_rng(181405)
rec=np.loadtxt('arrival.tsv',skiprows=1)
for phase in (0,-2):
    h=rec[(rec[:,0]==1)&(rec[:,1]==1)&(rec[:,2]==1)&(rec[:,3]==phase)]
    mass=np.r_[h[:,6],h[-1,7]]
    assert abs(mass.sum()-1)<1e-9
    cnt=rng.multinomial(100000,mass/mass.sum())
    print('phase',phase,'hits',cnt[:-1].sum(),'silent',cnt[-1],'mean hits %.4f'%(mass[:-1].sum()*100000),'snapshot 13 %.8f'%h[12,5])
    print('counts by tick',*cnt[:-1])
A,B,C,D,x,y,u,v,w,theta=z.Reals('A B C D x y u v w theta')
checks=[]
def run(label,verdict,*args):
    s=z.SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==verdict
    checks.append(verdict)
    print(label,verdict)
# x+iy free detector overlap, A previous squared norm
run('unitary miss phase',z.unsat,u==-x,v==-y,u*u+v*v!=x*x+y*y)
run('survival induction',z.unsat,A+B==1,C==A-x*x-y*y,D==B+x*x+y*y,C+D!=1)
run('diagonal metric',z.sat,2*theta==1,1-theta*theta>0,A==36+32*theta,B==36-32*theta,A==52,B==20)
run('time lapse gap',z.unsat,A==x*u+v,B==x*w+v,A-B!=x*(u-w))
run('transfer denominator',z.unsat,x>0,y>=0,w>=0,A==1+x+y,A*A+1+w<=2*A)
run('shear plus isotropy',z.unsat,2*theta==1,36+32*theta==36-32*theta)
run('efficiency rival',z.sat,A>0,A<1,2*B==A,2*x==1,B==x*A,B!=A)
print('Z3',z.get_version_string(),checks.count(z.unsat),'unsat',checks.count(z.sat),'sat')
