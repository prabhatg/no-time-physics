import numpy as np
# label, mass of each support, widths, launch distances, central shifts, contact
rows=[('free',6,.115,.135,28,25,0.,0.,0),
      ('sign',6,.115,.135,28,25,0.,0.,1),
      ('force',6,.115,.135,28,25,0.,0.,2),
      ('light',3,.115,.135,28,25,0.,0.,1),
      ('heavy',18,.115,.135,28,25,0.,0.,1),
      ('narrow',6,.081,.094,28,25,0.,0.,1),
      ('broad',6,.195,.205,28,25,0.,0.,1),
      ('detuned',6,.115,.135,28,25,-.23,.19,2)]
for kind,d,e in [('S',21,46),('R',53,19)]:
    for m in (0,1,2):
        rows.append((kind+str(m),6,.115,.135,d,e,0.,0.,m))
def axes(n):
    return np.arange(n)-n//2,2*np.pi*np.fft.fftfreq(n)
def prepare(row,n):
    name,M,s,r,d,e,dx,dy,mode=row
    x,k=axes(n)
    def g(w,h,q):
        a=np.exp(-w*w*(x+h)**2+1j*(np.pi/2+q)*x)
        a[x>=0]=0
        return a/np.linalg.norm(a)
    return g(s,d,dx)[:,None]*g(r,e,dy)[None,:]
