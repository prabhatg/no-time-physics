import numpy as np,json,math
Y=np.array(json.load(open('observed.json')))
L=np.array(json.load(open('locked.json')))
print('max error by observable',np.max(abs(Y[...,:10]-L),axis=(0,1,2,3)))
rng=np.random.default_rng(9201)
print('parity by pass 1 2 3 4 5 8 16 32, work32,min-work-step,MI32,S32')
for i,n in enumerate([0,1,3,7]):
    for j,s in enumerate([1,-1]):
        C,G,F=Y[i,j]
        print('N',n,'sign',s,'first8 max closed v logged',np.max(abs(C[:8,4]-G[:8,4])),
            'max record logged v fresh',np.max(abs(G[:,5]-F[:,5])))
        for model,A in zip(['C','G','F'],[C,G,F]):
            print(model,*np.round(A[[0,1,2,3,4,7,15,31],4],5),*[round(x,6) for x in (A[-1,9],min(np.diff(A[:,9])),A[-1,15],A[-1,10])])
        if i:
            for k in ([0] if i==1 else [0,7]):
                counts=rng.multinomial(2**18,C[k,:4]/sum(C[k,:4]))
                v=counts@[1,-1,-1,1]/2**18
                print('sample',n,s,k+1,counts.tolist(),v,'abs error',abs(v-C[k,4]))
print('99% parity radius',math.sqrt(2*math.log(2000)/2**18))
