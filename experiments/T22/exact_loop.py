"""Post-score rational check, first predeclared loop at z=(3+4i)/5."""
from pathlib import Path
import argparse
import csv
from sympy import I, Rational as R, Matrix, eye, zeros, cancel, im

def run(out):
    out.mkdir(parents=True,exist_ok=True)
    z=(3+4*I)/5; e=-R(6,5); w=z-z.conjugate()
    # Finite-site order left, upper A,B, right, lower A,B,blank (right-to-left).
    sites=('.', 'A', 'B', '.', 'A', 'B', '.')
    ends=(0,3)
    n=len(sites);dim=3*n
    m=e*eye(dim)
    # All seven positions lie on a ring, with one attached lead at each end.
    for p in range(n):
        q=(p+1)%n
        for j in range(3):
            m[3*p+j,3*q+j]=m[3*q+j,3*p+j]=1
    potential={}
    for kind in ('.','A','B'):
        v=zeros(3)
        if kind!='.':
            j=1 if kind=='A' else 2
            v[j,0]=v[0,j]=R(2,3) if j==1 else 1
        potential[kind]=v
    for p,k in enumerate(sites):
        m[3*p:3*p+3,3*p:3*p+3]-=potential[k]
    for p in ends:
        m[3*p:3*p+3,3*p:3*p+3]+=z*eye(3)
    b=zeros(dim,1);b[0]=w
    psi=(m.inv(method='DM')*b).applyfunc(cancel)
    tr=psi[9:12,:];ref=psi[:3,:]-Matrix([1,0,0])
    def amp(u): return cancel((u.conjugate().T*u)[0])
    assert cancel(amp(tr)+amp(ref))==1
    # Simple-path model has one traversal of each visited vertex port and no return.
    def single(d,kind):
        return (w*((e+d*z)*eye(3)-potential[kind]).inv(method='DM')).applyfunc(cancel)
    direct=zeros(3,1)
    for word in ('AB','.BA'):
        u=single(3,'.')*Matrix([1,0,0])
        for kind in word:u=(single(2,kind)*z*u).applyfunc(cancel)
        direct+=(single(3,'.')*z*u).applyfunc(cancel)
    # Selected terms of the multiple-scattering expansion. Their squared magnitudes
    # need not add; distinct walks reaching the same output interfere.
    paths=[
        ('backtrack_B_to_A', [('J',False),('A',False),('B',True),('A',True),('B',False),('J',False)]),
        ('one_complete_circulation',[('J',False),('A',False),('B',False),('J',False),('A',False),
                                     ('B',False),('.',False),('J',False),('A',False),('B',False),('J',False)])]
    with (out/'walk_examples.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['walk','squared_amplitude_norm','decimal'])
        for title,operations in paths:
            u=Matrix([1,0,0])
            for n,(kind,reflect) in enumerate(operations):
                op=single(3,'.') if kind=='J' else single(2,kind)
                if reflect:op-=eye(3)
                u=(op*(z if n else 1)*u).applyfunc(cancel)
            norm=amp(u)
            assert norm>0
            writer.writerow([title,str(norm),format(float(norm),'.16g')])
    def obs(u):
        norm=amp(u)
        return [norm,*[cancel(-2*im(cancel(u[j]*u[0].conjugate()))/norm) for j in (1,2)]]
    actual=obs(tr); fwd=obs(direct)
    assert abs(actual[0]-fwd[0])>R(2,100) and abs(actual[2]-fwd[2])>R(2,100)
    with (out/'exact_loop.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['observable','full_lattice','forward_only','exact_gap','decimal_full','decimal_forward'])
        for name,x,y in zip(('T','Q_A','Q_B'),actual,fwd):
            writer.writerow([name,str(x),str(y),str(cancel(x-y)),format(float(x),'.16g'),format(float(y),'.16g')])
    print('Exact rational loop passes flux closure and feedback gap checks.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);run(p.parse_args().out)
