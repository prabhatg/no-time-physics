from rank import *
def certificate(R):
 h=levels(R)
 choices=[]
 for a in [wide(R),wide(R[::-1,::-1])[::-1],h==np.argmax(np.bincount(h))]:
    b=neighbors(R,a)
    x=(R|R.T)[np.ix_(a,b)]
    i,j=peel(x,True)
    choices.append((np.where(a)[0][i],np.where(b)[0][j]))
    j,i=peel(x.T,True)
    choices.append((np.where(a)[0][i[::-1]],np.where(b)[0][j[::-1]]))
 return max(choices,key=lambda p:len(p[0]))
if __name__=="__main__":
 for d in D:
  for n in Ns:
     for r in reps:
         _,R=get(d,n,r)
         a,b=certificate(R)
         print(d,n,r,len(a),*a,*b)
