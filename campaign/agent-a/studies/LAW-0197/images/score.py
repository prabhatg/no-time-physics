"""Arb score, preserving directed endpoints rather than fitting the residuals."""
from flint import arb as A,ctx
ctx.prec=120
data={l:a for l,*a in (map(int,s.split()) for s in open('moments.txt'))}
prior=open('prior.txt').read().splitlines()
s0,s1=[A(z)/10**9 for z in prior[-1].split()[1:]]
def pair(l,h,n=10**13):
 return int((l.lower()*n).floor().unique_fmpz()),int((h.upper()*n).ceil().unique_fmpz())
def band(l,h,m=0):
 return (A(l+h)/2+A(0,A(h-l+2*m)/2))/10**13
def target(g):return A(8).sqrt()-((2-g)**2+4).sqrt()
prev=None
for j,L in enumerate((384,512,768)):
 ell=A.pi()*L/4
 I,R,X=prior[3*j:3*j+3]
 assert list(map(int,I.split()[:3]))==[L,L,0]
 a,b=(list(map(int,r.split())) for r in (R,X))
 l,zero,d=map(int,prior[9+j].split())
 assert l==L and not zero
 losses=[]
 for i in (0,2):
    x=data[0][i]-1-data[L][i+1]
    y=data[0][i+1]+1-data[L][i]
    assert 0<x<y and y-x<10
    losses.append((x,y))
 lo,hi=losses
 G=A(a[3]-a[4])/10**8+A(d+1)/10**9-A(lo[0])/10**13
 H=A(b[2]-b[5])/10**8+A(d-1)/10**9-A(b[7])/(2*10**12)-A(hi[1])/10**13
 s=H/target(G)
 needed=H-A('1.01')*target(G)
 assert s>A('1.026') and needed>A('.00002511')
 r=band(*lo)*ell**3
 diff=(s0+s1)/(16*ell)+A(0,(s1-s0).upper())/(16*ell)-band(*hi)
 f=diff*ell**2
 assert r>A('.0157') and r<A('.0160')
 assert f>A('.00778') and f<A('.00779')
 if prev is not None: assert f>prev
 prev=f
 print(L,*lo,*hi,*pair(diff,diff),*pair(r,r,10**9),*pair(f,f,10**9),pair(s,s,10**9)[0],pair(needed,needed)[0])
