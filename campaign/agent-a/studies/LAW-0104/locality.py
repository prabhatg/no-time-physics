from gauge import *
import csv
import scipy.sparse as sp
def rank(rows,p):
    piv={}
    proof=[]
    for (a,b),r in sorted(rows.items(),key=lambda x:(len(x[1]),x[0])):
        u={i:x%p for i,x in r.items() if x%p}
        while u:
            j=min(u)
            v=u.pop(j)
            if j not in piv:
                inv=pow(v,-1,p)
                piv[j]={i:y*inv%p for i,y in u.items()}
                proof.append((a,b,j,v))
                break
            for i,y in piv[j].items():
                z=(u.get(i,0)-v*y)%p
                if z:u[i]=z
                else:u.pop(i,None)
    return proof
def gap(R,B,full):
    i,j,v=zip(*((i,j,v) for i,r in enumerate(R.values()) for j,v in r.items()))
    m=sp.csr_matrix((np.array(v)*.01,(i,j)),shape=(len(R),len(B)))
    gram=m.T@m
    if full and len(B)>900:
        e=sp.linalg.eigsh(gram,k=4,which='SM',tol=1.e-10,v0=np.random.default_rng(104).normal(size=len(B)),return_eigenvectors=False)
        e.sort()
    else:e=np.linalg.eigvalsh(gram.toarray())
    return np.sqrt(max(e[1],0))
def square(H):
    result=defaultdict(int)
    for (a,b),w in H.items():
        for (x,z),v in H.items():
            if ((a&z).bit_count()+(b&x).bit_count())%2:continue
            u,t=a^x,b^z
            result[u,t]+=w*v*(-1)**((b&x).bit_count()+((u&t).bit_count()//2))
    return {k:v for k,v in result.items() if v and k!=(0,0)}
if __name__=='__main__':
    with open('rank.csv','w') as f,open('gaps.csv','w') as h:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('L,sector,detach,cols,rows,p,rank,nullity,square_terms,forbidden_terms,weight_outside'.split(','))
        gapout=csv.writer(h,lineterminator='\n')
        gapout.writerow(['L','patch','columns','singular'])
        for L in [2,3,4,5,8,16,32,64]:
            for sector,detach in ([(0,False),(1,False)]+([(0,True)] if L==5 else []) if L<=8 else []):
                H,patches,*_=ladder(L,sector,detach)
                B=basis(patches)
                R=comm(H,B)
                sq=square(H)
                missing=set(sq)-set(B)
                frac=np.sqrt(sum(sq[m]**2 for m in missing)/sum(v*v for v in sq.values()))
                for p in [65537,1000003]:
                    piv=rank(R,p)
                    out.writerow([L,sector,int(detach),len(B),len(R),p,len(piv),len(B)-len(piv),len(sq),len(missing),frac])
                    if L==5 and p==65537 and not sector and not detach:
                        np.savetxt('minor.csv',piv,delimiter=',',fmt='%d',header='Xmask,Zmask,column,pivot',comments='')
                print('exact',L,sector,detach,len(B),len(B)-len(piv),frac,flush=True)
                if L<=5 and not sector and not detach:
                    s=gap(R,B,True)
                    gapout.writerow([L,1,len(B),s])
                    print('full patch gap',s,flush=True)
            H=ladder(L)[0]
            B=list(H)
            s=gap(comm(H,B),B,False)
            gapout.writerow([L,0,len(B),s])
            print('term gap',L,s,flush=True)
