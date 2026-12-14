from five import *
xi=w[1]
T=h[10]
delta=h[13]-3*h[14]
fixed={xi:0,h[13]:3*h[14],h[4]:-h[5]}
bf=b.xreplace(fixed)
cf=(L*f.xreplace(fixed)).applyfunc(s.expand)
assert not any((J*cf-f.xreplace(fixed)).applyfunc(s.expand))
if __name__=='__main__':
 dump(bf,u,'second.txt');dump(cf,u,'third.txt')
 nz('third',cf)
 print('denominators',sorted(set(int(l.split()[-27]) for l in open('third.txt').read().splitlines()[1:])))
