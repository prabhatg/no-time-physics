"""Transport coherent path and mixed internal state through individual locally framed links."""
from common import read,load,write,paired_plot,check
import sys,numpy as np
from scipy.linalg import expm
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]); I=np.eye(2,dtype=complex)
def run(out):
    h=next(r for r in read('T28_calibration.csv') if r['material']=='H');theta=float(h['theta_fit'])
    rows=[]; tests=[]; calibration=[]
    for mirror in load()['fixtures']:
        for word in load()['words']:
            for gauge in load()['gauges']:
                frames=[I]*7 if gauge=='reference' else [expm(-1j*(i+1)*.17*[Y,Z,X][i%3])@expm(1j*.23*X) for i in range(7)]
                links={}; scalar={}
                for i,c in enumerate('ABC'):
                    a,b=1+2*i,2+2*i
                    seq=[(0,a,I),(a,b,expm(-1j*theta*[X,Y,mirror*Z][i])),(b,0,I)]
                    links[c]=[frames[dst]@gate@frames[src].conj().T for src,dst,gate in seq]
                    scalar[c]=[I,expm(-1j*theta*Z),I]
                def traverse(network):
                    u=I.copy()
                    for letter in word:
                        gates=network[letter.upper()]
                        if letter.islower(): gates=[g.conj().T for g in reversed(gates)]
                        for gate in gates:u=gate@u
                    return u
                def ports(u):
                    return [np.linalg.norm((I+sign*u)/2,'fro')**2/2 for sign in [1,-1]]
                u=traverse(links); plus,minus=ports(u); abelian=ports(traverse(scalar))[0]
                rows.append(dict(mirror=str(mirror),word=word or 'empty',gauge=gauge,trace_half=(plus-minus),bright=plus,dark=minus,commuting_bright=abelian))
                if mirror==1 and word in ['A','B','C'] and gauge=='reference':
                    calibration.append(dict(loop=word,base_trace_half=np.trace(u).real/2,qx=(-np.trace(X@u).imag/2),qy=(-np.trace(Y@u).imag/2),qz=(-np.trace(Z@u).imag/2)))
                tests.append((f'port sum {mirror} {word} {gauge}',abs(plus+minus-1),'<=',1e-10))
    ix={(int(r['mirror']),r['word'],r['gauge']):r for r in rows}
    def p(w,m=1,g='reference'):return ix[m,w,g]['bright']
    tests.extend([('order contrast',abs(p('ABC')-p('ACB')),'>=',.3),('cyclic',abs(p('ABC')-p('BCA')),'<=',1e-10),
                  ('frame invariance',max(abs(p(w,m)-p(w,m,'local')) for m,w,g in ix),'<=',1e-10),
                  ('inverse returns',abs(1-p('ABba')),'<=',1e-10),('blank',abs(1-p('empty')),'<=',1e-10)])
    write(out,'observations.csv',rows); write(out,'loop_calibration.csv',calibration)
    check(out,rows,read('forecast.csv'),['trace_half','bright','dark','commuting_bright'],tests)
    paired_plot(out,'Closed paths on conjugate-oriented three-petal fixtures','Bright-port probability',[(w,p(w),p(w,-1)) for w in ('A','AB','ABC','ACB','ABba')],['Positive handedness','Mirrored Z loop'])
if __name__=='__main__':run(sys.argv[1])
