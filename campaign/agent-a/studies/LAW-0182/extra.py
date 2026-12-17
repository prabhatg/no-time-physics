from pathlib import Path
s=Path('exact.py').read_text()
print(s.replace('    return [v.mean()', '''    U=np.exp(1j*A[:,3].reshape(4,4,4,4).sum(0))
    from itertools import product
    for r in [1,4,2,3]:
        out.append(np.mean([(U*np.roll(U,d,(0,1,2)).conj()).real.mean() for d in product(range(-1,3),repeat=3) if sum(i*i for i in d)==r]))
    for i in range(3):
        F=P[[pairs.index(tuple(sorted((i,j)))) for j in range(3) if i!=j]]
        a=np.sum((np.stack([np.sin(F),np.sin(2*F)/2])*np.exp(.5j*np.pi*coords[i])).reshape(2,2,4,64),3)/8
        for t0 in range(3):
            B=(a.reshape(2,8)@np.roll(a,t0,2).reshape(2,8).conj().T).real/8
            out.extend([B[0,0],(B[0,1]+B[1,0])/2,B[1,1]])
    return [v.mean()'''))
