import sys,os,re,glob
S,d=sys.argv[1:3]
num=re.compile(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?')
bad=0
for f in sorted(glob.glob(S+'/*.dat')+glob.glob(S+'/*.log')):
    b=os.path.basename(f)
    if b in('gates.log','Record.log'):continue
    a=open(f).read();g=open(os.path.join(d,b)).read()
    if a==g: print(b,'byte-identical');continue
    ta=num.split(a);tg=num.split(g);na=num.findall(a);ng=num.findall(g)
    if ta!=tg or len(na)!=len(ng): print(b,'STRUCTURE DIFFERS');bad+=1;continue
    mx=0;mr=0
    for x,y in zip(na,ng):
        x=float(x);y=float(y);e=abs(x-y);mx=max(mx,e)
        if e>1e-9+1e-6*abs(x): mr+=1
    print(b,'numeric max abs diff %.3g, %d entries beyond tolerance'%(mx,mr)); bad+=mr>0
print('rc=%d'%(1 if bad else 0))
