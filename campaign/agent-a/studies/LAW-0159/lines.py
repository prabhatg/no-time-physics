"""Internal independent line audit. No shared code, equations transcribed."""
from itertools import combinations_with_replacement as comb
import sympy as s
import subprocess,os
a,b,c,d=s.symbols('a b c d')
u=s.symbols('u:3')
y=s.symbols('y:3')
h=s.symbols('h1:7')
w=(-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931)
def words(n):return list(comb(range(3),n))
def rotate(I,j):return tuple(sorted((i+j)%3 for i in I))
def translate(I,J):return sorted(set((rotate(I,j),rotate(J,j)) for j in range(3)))
def mon(V,I):return s.prod(V[i] for i in I)
def basis(k,l,flip=1):
    return [translate(I,J) for I in words(k) for J in words(l)
            if (sum(I)+flip*sum(J))%3==0 and translate(I,J)[0]==(I,J)]
def as_poly(orbit):return sum(mon(u,I)*mon(y,J) for I,J in orbit)
def determinant(which):
    # Rows of a 3x3 matrix M are the G_i coefficients of x on an x-line.
    # For a y-line the same template uses y as the variable on the line
    # and x for the point (commute the variables in D_i).
    M=s.zeros(3,3)
    for i in range(3):
        j=(i+1)%3
        k=(i+2)%3
        A,B,C=y[i],y[j],y[k]
        if which=='x':
            row=[h[0]*A*A+h[5]*B*C,h[1]*A*B+h[4]*C*C,h[2]*A*C+h[3]*B*B]
        else:
            row=[h[0]*A*A+h[3]*B*C,h[1]*A*B+h[4]*C*C,h[2]*A*C+h[5]*B*B]
        for l,p in zip((i,j,k),row):M[i,l]=p
    v=s.Matrix(y)
    det=(s.Matrix(u).T*M.adjugate()*v)[0].expand()
    assert s.expand(det.subs({h[i]:h[i]+1 for i in range(3)},simultaneous=True)-det)==0
    orbits=basis(1,5)
    base=[as_poly(o) for o in orbits]
    assert len(base)==7
    coeff=s.Poly(det,*u,*y)
    row=[coeff.coeff_monomial(mon(u,o[0][0])*mon(y,o[0][1])) for o in orbits]
    assert (sum(c*p for c,p in zip(row,base))-det).expand()==0
    M=s.Matrix([[s.Poly(c,*h).coeff_monomial(mon(h,I)) for I in comb(range(6),2)] for c in row])
    print(which,'exact span',M.rank(),'coefficient rows',row)
    print(which,'column indices',M.rref()[1])
    return base
if __name__=='__main__':
    for name in 'xy':determinant(name)

def restricted(which,prime):
    assert s.isprime(prime)
    S,T=s.symbols('S T')
    bicubic=basis(3,3,-1)
    assert len(bicubic)==len(w)
    def chart(i,j):
        coord=[S,T]
        coord.insert(i,[-a*S-b*T,-a*T,0][i])
        pt=[(1,c,d),(0,1,d),(0,0,1)][j]
        xval,yval=(coord,pt) if which=='x' else (pt,coord)
        P=sum(g*sum(mon(xval,I)*mon(yval,J) for I,J in orbit) for g,orbit in zip(w,bicubic))
        G=s.Poly(P,S,T)
        return [G.coeff_monomial(S**i*T**(3-i)) for i in range(4)]
    entries=chart(0,0)
    def code(q):
        return str(q.expand()).replace('**','^')
    system=[f'ring R={prime},(a,b,c,d),dp;',
            'ideal Q='+','.join(code(t) for t in entries)+';',
            'ideal J=std(Q);',
            'print(vdim(J));',
            'print(vdim(std(Q+ideal(det(jacob(Q))))));',
            'poly f; ideal Qb;']
    for i in range(3):
        for j in range(3):
            if not i+j: continue
            system.extend(['Qb=std(ideal('+','.join(code(t) for t in chart(i,j))+'));','print(Qb[1]);'])
    for i,j in ((1,5),(2,4),(3,9)):
        for o in basis(i,j):
            f=as_poly(o).subs(dict(zip(u+y,(1,a,b,1,c,d))))
            system.extend(['f=reduce('+code(f)+',J);','print("NEXT");',
               'while(f!=0){print(string(leadexp(f))+","+string(leadcoef(f))); f=f-lead(f);}'])
    for o1 in basis(1,5):
        for o2 in basis(2,4):
            f=(as_poly(o1)*as_poly(o2)).subs(dict(zip(u+y,(1,a,b,1,c,d))))
            system.extend(['f=reduce('+code(f)+',J);','print("NEXT");',
               'while(f!=0){print(string(leadexp(f))+","+string(leadcoef(f))); f=f-lead(f);}'])
    system.append('quit;')
    run=subprocess.run([os.environ.get('SINGULAR','Singular'),'-q'],input='\n'.join(system),capture_output=True,text=True,check=True)
    out=[l for l in run.stdout.splitlines() if l and not l.startswith("//")]
    print(which,prime,'affine length and singular length',out[:2],flush=True)
    assert out[:2]==['189','0'],(out[:10],run.stderr)
    columns=[]
    assert out[2:10]==['1']*8
    print(which,prime,'boundary charts empty',len(out[2:10]))
    for l in out[10:]:
        if l=='NEXT':columns.append({})
        else:
            *t,v=map(int,l.split(','))
            assert len(t)==4
            columns[-1][tuple(t)]=v%prime
    mons=sorted(set().union(*columns))
    from flint import nmod_mat
    ends=[0,7,17,79,len(columns)]
    assert [len(basis(i,j)) for i,j in ((1,5),(2,4),(3,9))]==[7,10,62] and len(columns)==149
    for i,j,expected in zip(ends,ends[1:],[7,10,20,20]):
        mat=nmod_mat([[row.get(k,0) for k in mons] for row in columns[i:j]],prime)
        print(which,prime,'input count',j-i,'image rank',mat.rank(),flush=True)
        assert mat.rank()==expected
if __name__=='__main__':
    for which in 'xy':
        for prime in (100003,100019): restricted(which,prime)

if __name__=='__main__':
    # Exploratory sensitivity to a relative shear, using LAW-0158 mathreview.log
    # as prior data. The determinant identity itself was checked above.
    upstream=(-167660775508,-770160537941,3*112343579863)
    assert sum(upstream)==-3*200263524620
    print("relative c shear, prior weak derivative",sum(upstream)//3,"defect derivative",1)
