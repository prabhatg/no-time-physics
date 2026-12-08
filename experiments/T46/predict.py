from util import *
import sys
def survival(N,g,t):
    k=np.pi*np.arange(1,N+1)/(N+1)
    return abs(np.dot(2*np.sin(k)**2/(N+1),np.exp(2j*t*g*np.cos(k))))**2
def forecast(out):
    rows=[]
    for N in [9,17]:
      for scale in [0,1]:
        for tau in [.125,.5,1.,2.]:
          p=min(1.,survival(N,scale*hopping(),tau))
          for n in [1,2,4,8,16,32]:
            rows.append(dict(case=f'{N}:{scale}:{tau}:{n}',occupation=survival(N,scale*hopping(),tau*n),no_click=p**n,first_at_n=(1-p)*p**(n-1)))
    save(out,'forecast.csv',rows)
if __name__=='__main__':forecast(sys.argv[1])
